# Skill: paper-summary

Read the specified paper(s) in `papers/` and produce a structured summary file named `<paper_filename>_summary.md` saved alongside the original PDF in `papers/`.

## Output format

The summary file must begin with the full paper title as a top-level heading, followed by authors, venue/journal, and DOI or arXiv ID. Then answer each of the eight questions below in order.

```
# <Full Paper Title>

**Authors:** ...
**Venue:** ...
**DOI / arXiv:** ...

---

## 1. Research Question
What is the paper asking and why does it matter?

## 2. Audience
Which sub-community of researchers cares about this?

## 3. Method
How do they answer the question? What is the identification strategy?

## 4. Data
What data do they use? Where precisely did they find it?
What is the unit of observation? Sample size? Time period?

## 5. Statistical Methods
What econometric or statistical techniques do they use?
What are the key specifications?

## 6. Findings
What are the main results?
Key coefficient estimates and standard errors or performance metrics?

## 7. Contributions
What is learned from this exercise that we did not know before?

## 8. Replication Feasibility
Is the data publicly available? Is there a replication archive?
A data appendix? URLs for the underlying data?
```

## Instructions

1. Read the full PDF before writing anything.
2. Fill in every section — do not leave any section blank or write "N/A" without explanation.
3. For **Findings**, include specific numbers (AUROCs, p-values, coefficients, effect sizes, etc.) directly from the paper.
4. For **Replication Feasibility**, state clearly whether data/code are public and provide any URLs mentioned in the paper.
5. Save the output to `papers/<original_filename>_summary.md`.
6. Update the session log in `Claude Logs/<today's date>.md` to record that the summary was completed.
7. Update `CLAUDE.md` → Directory Structure if the summary file is a new file type.
