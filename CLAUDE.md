# CLAUDE.md — Project Context & Ground Rules

Read this file first at the start of every session.

## Ground Rules

1. **Never delete data or code.** No `rm`, `del`, file overwrites of existing data, or any destructive operation on project files.
2. **Never go outside this directory.** All work is confined to `C:/asi/research/medical_ai_scientist/`. Do not read, write, or execute anything outside this path.

## Project Overview

Our goal is to build a medical ai research scientist that focus on building machine learning models for predicting diseases based on a rich database provided by the medical institute. We would like to publish both the framework and different problems where we could provide better results than the SOTA.  Relevant reference for the framework: `papers/medical_ai.pdf` and for a problem 'papers/zwag124.pdf'.

## Directory Structure

```
medical_ai_scientist/
├── papers/
│   ├── medical_ai.pdf              # framework reference
│   ├── zwag124.pdf                 # problem / SOTA candidate
│   └── <name>_summary.md          # one summary per paper (skill output)
├── skills/
│   └── paper-summary.md           # skill: structured 8-section paper summary
└── Claude Logs/
    └── YYYY-MM-DD.md              # one log per session
```

## Skills

| Skill | File | Description |
|---|---|---|
| `paper-summary` | `skills/paper-summary.md` | Read a paper and produce a structured summary (research question, audience, method, data, statistical methods, findings, contributions, replication feasibility) saved as `papers/<name>_summary.md` |

## Running Notes

<!-- Add project-specific context, decisions, and notes here as the project grows -->
