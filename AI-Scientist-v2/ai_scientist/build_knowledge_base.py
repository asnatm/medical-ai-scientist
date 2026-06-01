from __future__ import annotations

import argparse
import json
import os
import os.path as osp
import sys
import time

sys.path.append(osp.join(osp.dirname(__file__), ".."))
from ai_scientist.llm import AVAILABLE_LLMS, create_client, get_response_from_llm
from ai_scientist.tools.semantic_scholar import SemanticScholarSearchTool

QUERY_GENERATION_PROMPT = """You are a research assistant building a structured knowledge base for a machine learning research project.

Given the following topic description, generate {num_queries} diverse Semantic Scholar search queries that together will cover:
1. The core problem domain and benchmark datasets
2. Current state-of-the-art methods and their performance
3. Key challenges and known limitations (missing data, small samples, feature interactions)
4. Adjacent techniques that could be relevant but haven't been applied to this problem

Topic description:
{topic_description}

Respond with a JSON array of search query strings only. Example:
["query one", "query two", "query three"]
"""

SYNTHESIS_PROMPT = """You are a research analyst building a structured knowledge base from a collection of academic papers.

Topic description:
{topic_description}

Papers retrieved from literature search:
{papers_text}

Based on these papers, produce a structured knowledge base as a JSON object with exactly these fields:

{{
  "existing_methods": [
    {{"name": "...", "description": "...", "best_result": "...", "limitation": "..."}}
  ],
  "key_benchmarks": [
    {{"dataset": "...", "best_accuracy": "...", "method": "...", "year": "..."}}
  ],
  "identified_gaps": [
    "gap description 1",
    "gap description 2"
  ],
  "problem_constraints": {{
    "sample_size": "...",
    "feature_types": "...",
    "missing_data": "...",
    "class_imbalance": "...",
    "interaction_structure": "..."
  }},
  "unexplored_directions": [
    "direction 1",
    "direction 2"
  ]
}}

Be specific and factual. Only include information supported by the retrieved papers.
Respond with the JSON object only — no markdown, no explanation.
"""


def generate_search_queries(
    topic_description: str,
    client,
    model: str,
    num_queries: int = 5,
) -> list[str]:
    prompt = QUERY_GENERATION_PROMPT.format(
        topic_description=topic_description,
        num_queries=num_queries,
    )
    response, _ = get_response_from_llm(
        prompt=prompt,
        client=client,
        model=model,
        system_message="You are a research assistant. Respond with valid JSON only.",
        msg_history=[],
    )
    # Extract JSON array from response
    response = response.strip()
    if response.startswith("```"):
        response = response.split("```")[1]
        if response.startswith("json"):
            response = response[4:]
    queries = json.loads(response.strip())
    return queries


def search_papers(queries: list[str], s2_tool: SemanticScholarSearchTool) -> list[dict]:
    all_papers = []
    seen_titles = set()

    for query in queries:
        print(f"  Searching: {query}")
        try:
            papers = s2_tool.search_for_papers(query)
            if papers:
                for paper in papers:
                    title = paper.get("title", "").lower().strip()
                    if title and title not in seen_titles:
                        seen_titles.add(title)
                        all_papers.append(paper)
                print(f"  Found {len(papers)} papers ({len(all_papers)} unique so far)")
            else:
                print("  No results.")
        except Exception as e:
            print(f"  Search failed: {e}")
        time.sleep(1.1)  # respect 1 req/sec limit

    return all_papers


def format_papers_for_synthesis(papers: list[dict]) -> str:
    lines = []
    for i, p in enumerate(papers[:40]):  # cap at 40 to stay within context
        authors = ", ".join(a.get("name", "") for a in p.get("authors", [])[:3])
        lines.append(
            f"{i+1}. {p.get('title', 'N/A')} — {authors} "
            f"({p.get('venue', 'N/A')}, {p.get('year', 'N/A')}) "
            f"[{p.get('citationCount', 0)} citations]\n"
            f"   {(p.get('abstract') or 'No abstract.')[:300]}"
        )
    return "\n\n".join(lines)


def synthesize_knowledge_base(
    topic_description: str,
    papers: list[dict],
    client,
    model: str,
) -> dict:
    papers_text = format_papers_for_synthesis(papers)
    prompt = SYNTHESIS_PROMPT.format(
        topic_description=topic_description,
        papers_text=papers_text,
    )
    response, _ = get_response_from_llm(
        prompt=prompt,
        client=client,
        model=model,
        system_message="You are a research analyst. Respond with valid JSON only.",
        msg_history=[],
    )
    response = response.strip()
    if response.startswith("```"):
        response = response.split("```")[1]
        if response.startswith("json"):
            response = response[4:]
    return json.loads(response.strip())


def build_knowledge_base(
    topic_file: str,
    client,
    model: str,
    num_queries: int = 5,
    output_dir: str = "knowledge_base",
) -> dict:
    with open(topic_file, "r") as f:
        topic_description = f.read()

    topic_name = osp.splitext(osp.basename(topic_file))[0]
    os.makedirs(output_dir, exist_ok=True)
    output_path = osp.join(output_dir, f"{topic_name}.json")

    # Step 1: generate search queries
    print(f"\n[1/3] Generating {num_queries} search queries...")
    queries = generate_search_queries(topic_description, client, model, num_queries)
    print(f"Queries: {queries}")

    # Step 2: search Semantic Scholar
    print(f"\n[2/3] Searching Semantic Scholar...")
    s2_tool = SemanticScholarSearchTool()
    papers = search_papers(queries, s2_tool)
    print(f"Total unique papers retrieved: {len(papers)}")

    # Step 3: synthesize knowledge base
    print(f"\n[3/3] Synthesizing knowledge base with LLM...")
    kb = synthesize_knowledge_base(topic_description, papers, client, model)

    # attach metadata
    output = {
        "topic": topic_name,
        "topic_file": topic_file,
        "model": model,
        "num_papers_retrieved": len(papers),
        "search_queries": queries,
        "papers": [
            {
                "title": p.get("title"),
                "authors": [a.get("name") for a in p.get("authors", [])[:3]],
                "venue": p.get("venue"),
                "year": p.get("year"),
                "citationCount": p.get("citationCount"),
                "abstract": (p.get("abstract") or "")[:500],
            }
            for p in papers
        ],
        "knowledge_base": kb,
    }

    with open(output_path, "w") as f:
        json.dump(output, f, indent=4)

    print(f"\nKnowledge base saved to {output_path}")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build a structured knowledge base from literature for a given topic.")
    parser.add_argument("--topic-file", type=str, required=True, help="Path to the topic description .md file.")
    parser.add_argument("--model", type=str, default="gpt-4o", choices=AVAILABLE_LLMS)
    parser.add_argument("--num-queries", type=int, default=5, help="Number of S2 search queries to generate.")
    parser.add_argument("--output-dir", type=str, default="knowledge_base", help="Directory to save the knowledge base JSON.")
    args = parser.parse_args()

    client, model = create_client(args.model)
    result = build_knowledge_base(
        topic_file=args.topic_file,
        client=client,
        model=model,
        num_queries=args.num_queries,
        output_dir=args.output_dir,
    )

    print("\n=== Knowledge Base Summary ===")
    kb = result["knowledge_base"]
    print(f"Existing methods: {len(kb.get('existing_methods', []))}")
    print(f"Identified gaps:  {len(kb.get('identified_gaps', []))}")
    print(f"Unexplored directions: {len(kb.get('unexplored_directions', []))}")
