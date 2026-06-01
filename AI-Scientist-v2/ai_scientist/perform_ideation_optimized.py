from __future__ import annotations

import argparse
import json
import os.path as osp
import re
import sys
import traceback
from typing import Any, Dict, List

sys.path.append(osp.join(osp.dirname(__file__), ".."))
from ai_scientist.llm import AVAILABLE_LLMS, create_client, get_response_from_llm

SYSTEM_PROMPT = """You are a machine learning researcher specializing in designing novel algorithms optimized for specific problem structures.

Your task is to design NEW machine learning methods — not transfer existing ones. You must reason from the problem's inherent constraints and data characteristics to invent a method that fits this problem uniquely.

Rules:
1. Do NOT propose applying an existing named method (TabTransformer, XGBoost, MICE, etc.) as the core contribution.
2. DO analyze the problem constraints first: sample size, feature types, interaction structure, missing data pattern.
3. Design a method whose architecture or training procedure is directly motivated by those constraints.
4. Be specific about the algorithmic mechanism — pseudo-code level detail if needed.
5. The proposed method should be implementable by a small academic lab without GPUs.

Respond in the following format:

ACTION:
<exactly one of "FinalizeIdea">

ARGUMENTS:
<the idea details as {"idea": { ... }} with the IDEA JSON below>

IDEA JSON:
```json
{
  "idea": {
    "Name": "...",
    "Title": "...",
    "Short Hypothesis": "...",
    "Problem Analysis": "...",
    "Novel Mechanism": "...",
    "Related Work": "...",
    "Abstract": "...",
    "Experiments": "...",
    "Risk Factors and Limitations": "..."
  }
}
```

Ensure the JSON is properly formatted for automatic parsing."""

IDEA_GENERATION_PROMPT = """You are designing a novel ML method optimized specifically for this problem.

## Problem Description
{topic_description}

## Knowledge Base (from literature review)
### Existing Methods and Their Limitations
{existing_methods}

### Confirmed Gaps in the Literature
{gaps}

### Problem Constraints
{problem_constraints}

### Unexplored Directions
{unexplored_directions}

## Previously Generated Ideas
{prev_ideas_string}

---

Now design a NEW method that:
1. Is directly motivated by one or more of the confirmed gaps or problem constraints above
2. Introduces a novel algorithmic mechanism (not just applying an existing method)
3. Differs substantially from the previously generated ideas
4. Includes a "Problem Analysis" field explaining which constraints drove the design
5. Includes a "Novel Mechanism" field with specific algorithmic detail

Be creative and think from first principles. What would you build if you had to design the optimal algorithm for THIS specific problem from scratch?
"""

REFLECTION_PROMPT = """Round {current_round}/{num_reflections}.

Critically evaluate the idea you just proposed:
- Is the mechanism truly novel, or is it a renamed existing method?
- Is it directly motivated by the specific problem constraints, or could it apply to any tabular dataset?
- Is the algorithmic description specific enough to implement?
- Does it differ sufficiently from the previously generated ideas?

Refine the idea to make it more specific, more novel, and more tightly motivated by the problem constraints.

Previous idea:
{last_idea}
"""


def format_existing_methods(kb: dict) -> str:
    methods = kb.get("existing_methods", [])
    return "\n".join(
        f"- {m['name']}: {m['description']} | Best result: {m['best_result']} | Limitation: {m['limitation']}"
        for m in methods
    )


def format_gaps(kb: dict) -> str:
    return "\n".join(f"- {g}" for g in kb.get("identified_gaps", []))


def format_constraints(kb: dict) -> str:
    c = kb.get("problem_constraints", {})
    return "\n".join(f"- {k}: {v}" for k, v in c.items())


def format_unexplored(kb: dict) -> str:
    return "\n".join(f"- {d}" for d in kb.get("unexplored_directions", []))


def generate_optimized_idea(
    idea_fname: str,
    kb_fname: str,
    client: Any,
    model: str,
    topic_description: str,
    max_num_generations: int = 5,
    num_reflections: int = 3,
    reload_ideas: bool = True,
) -> List[Dict]:
    # Load knowledge base
    with open(kb_fname, "r") as f:
        kb_data = json.load(f)
    kb = kb_data.get("knowledge_base", kb_data)

    existing_methods_str = format_existing_methods(kb)
    gaps_str = format_gaps(kb)
    constraints_str = format_constraints(kb)
    unexplored_str = format_unexplored(kb)

    # Load existing ideas
    idea_str_archive = []
    if reload_ideas and osp.exists(idea_fname):
        with open(idea_fname, "r") as f:
            existing = json.load(f)
            for idea in existing:
                idea_str_archive.append(json.dumps(idea))
        print(f"Loaded {len(idea_str_archive)} existing ideas from {idea_fname}")
    else:
        print(f"Starting from scratch: {idea_fname}")

    for gen_idx in range(max_num_generations):
        print(f"\nGenerating optimized proposal {gen_idx + 1}/{max_num_generations}")
        try:
            prev_ideas_string = "\n\n".join(idea_str_archive) if idea_str_archive else "None yet."
            last_idea = ""
            idea_finalized = False
            msg_history = []

            for reflection_round in range(num_reflections):
                if reflection_round == 0:
                    prompt_text = IDEA_GENERATION_PROMPT.format(
                        topic_description=topic_description,
                        existing_methods=existing_methods_str,
                        gaps=gaps_str,
                        problem_constraints=constraints_str,
                        unexplored_directions=unexplored_str,
                        prev_ideas_string=prev_ideas_string,
                    )
                else:
                    prompt_text = REFLECTION_PROMPT.format(
                        current_round=reflection_round + 1,
                        num_reflections=num_reflections,
                        last_idea=last_idea,
                    )

                response_text, msg_history = get_response_from_llm(
                    prompt=prompt_text,
                    client=client,
                    model=model,
                    system_message=SYSTEM_PROMPT,
                    msg_history=msg_history,
                )

                # Parse response
                try:
                    action_match = re.search(r"ACTION:\s*(.*?)\s*ARGUMENTS:", response_text, re.DOTALL | re.IGNORECASE)
                    arguments_match = re.search(r"ARGUMENTS:\s*(.*?)(?:$|\nTHOUGHT:|\n$)", response_text, re.DOTALL | re.IGNORECASE)

                    if not all([action_match, arguments_match]):
                        raise ValueError("Failed to parse LLM response.")

                    action = action_match.group(1).strip()
                    arguments_text = arguments_match.group(1).strip()

                    if arguments_text.startswith("```json"):
                        arguments_text = re.search(r"```json\s*(.*?)\s*```", arguments_text, re.DOTALL).group(1)

                    print(f"Action: {action}")

                    if action == "FinalizeIdea":
                        arguments_json = json.loads(arguments_text)
                        idea = arguments_json.get("idea")
                        if not idea:
                            raise ValueError("Missing 'idea' in arguments.")
                        idea["_source"] = "problem_optimized"
                        idea_str_archive.append(json.dumps(idea))
                        last_idea = json.dumps(idea, indent=2)
                        print(f"Proposal finalized: {idea.get('Name')}")
                        idea_finalized = True
                        break
                    else:
                        print(f"Unexpected action: {action}")

                except Exception as e:
                    print(f"Failed to parse response:\n{response_text[:500]}")
                    traceback.print_exc()
                    break

            if not idea_finalized:
                print(f"Proposal {gen_idx + 1} was not finalized — skipping.")

        except Exception:
            print("Failed to generate proposal:")
            traceback.print_exc()
            continue

    # Save all ideas
    ideas = [json.loads(s) for s in idea_str_archive]
    with open(idea_fname, "w") as f:
        json.dump(ideas, f, indent=4)
    print(f"\nStored {len(ideas)} ideas in {idea_fname}")
    return ideas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate problem-optimized ML ideas using a knowledge base.")
    parser.add_argument("--topic-file", type=str, required=True, help="Path to topic description .md file.")
    parser.add_argument("--kb-file", type=str, required=True, help="Path to knowledge base .json file.")
    parser.add_argument("--model", type=str, default="gpt-4o", choices=AVAILABLE_LLMS)
    parser.add_argument("--max-num-generations", type=int, default=5)
    parser.add_argument("--num-reflections", type=int, default=3)
    parser.add_argument("--output-file", type=str, default=None, help="Output JSON file. Defaults to topic_optimized.json.")
    args = parser.parse_args()

    client, model = create_client(args.model)

    with open(args.topic_file, "r") as f:
        topic_description = f.read()

    if args.output_file:
        output_file = args.output_file
    else:
        base = osp.splitext(args.topic_file)[0]
        output_file = f"{base}_optimized.json"

    print(f"Topic: {args.topic_file}")
    print(f"Knowledge base: {args.kb_file}")
    print(f"Output: {output_file}")

    ideas = generate_optimized_idea(
        idea_fname=output_file,
        kb_fname=args.kb_file,
        client=client,
        model=model,
        topic_description=topic_description,
        max_num_generations=args.max_num_generations,
        num_reflections=args.num_reflections,
    )
    print(f"\nGenerated {len(ideas)} problem-optimized ideas.")
