---
license: cdla-permissive-2.0
pretty_name: "Agent security data: MCP servers and agent skills, month by month"
language:
- en
tags:
- security
- mcp
- model-context-protocol
- ai-agents
- agent-skills
- measurement
size_categories:
- n<1K
configs:
- config_name: default
  data_files: agent-security-monthly.csv
---

# Agent security data: MCP servers and agent skills, month by month

This is a copy of [spellwarden-ai/agent-security-data](https://github.com/spellwarden-ai/agent-security-data) on GitHub, updated with each monthly release. Changes and issues go to the GitHub repository.

One row per month of public, aggregate measurements of the security of MCP servers and agent skills, from Spellwarden's monthly research report. Licensed under the [Community Data License Agreement, Permissive, Version 2.0](https://huggingface.co/datasets/spellwarden-ai/agent-security-data/blob/main/LICENSE) (CDLA-Permissive-2.0).

How the data is measured, what each column means and how to cite it: [the research data guide](https://spellwarden.ai/docs/research-data?utm_source=huggingface&utm_medium=referral&utm_campaign=agent-security-data) on spellwarden.ai.

## Files

| File | What it holds |
|---|---|
| `agent-security-monthly.csv` | One row per issue, in issue order. |
| `agent-security-monthly.json` | The same rows, with each column's type, unit and definition. |
| `schema.json` | Every column: name, type, unit, definition, the first issue that has it and the method version. |
| `issues/<YYYY-MM>.json` | The public figures of one issue, as published on spellwarden.ai, under this licence. |
| `CITATION.cff` | How to cite the dataset. |

Every row carries `issue`, `probe_date`, `scanner_version` and `method_version`.

## What is measured

- **MCP servers.** Every remote server in the official MCP Registry is probed once a month without credentials: at most nine requests per host, no tool is ever called. The figures say how many answer, how many list their tools without sign-in, what the tool descriptions contain (rule matches of the open-source [Spellwarden scanner](https://github.com/spellwarden-ai/spellwarden-oss), with a model-labelled precision sample beside them) and which protocol versions they speak.
- **Agent skills** (from January 2027). A random sample of `SKILL.md` files found by GitHub code search, fetched and scanned with the scanner's default rules. Shares come with a 95% interval, or an upper bound when the positives are too few for one. The sample frame is what code search can list; the figures describe that frame, not all of GitHub.

A single report beside the monthly one: [What MCP servers tell your agent, December 2026](https://spellwarden.ai/research/what-mcp-servers-tell-your-agent-2026-12?utm_source=huggingface&utm_medium=referral&utm_campaign=mcp-instructions-2026-12) counts the public MCP servers whose tool descriptions instruct the model that reads them. Its figures have a method of their own and are not a row of this dataset.

## Limits

- A rule match is not a confirmed problem. The precision sample is always published beside the share.
- The scanner version changes from month to month and is a column. When a rule changes, figures that depend on it are not comparable across that change; the report says so.
- Columns are only ever added. A column never changes meaning: a change of method gets new columns, and the old ones stay empty from then on. Nothing is back-filled.
- No column, row or file names a server, a skill, a repository or a person.

## Disclosure

Serious findings about a named server or skill are sent privately to its maintainers, or for malicious content to the platform, at least 14 days before an issue is published. Only their counts appear here.

## Opting out

Write to research@spellwarden.ai to have a host, a GitHub account or a repository left out of the probe and the census. Opt-outs apply from the next month; their count is published, never the entries.

## Citing

Cite the dataset through `CITATION.cff`, or through its Zenodo DOI once the first archived release is out.

The November and December 2026 rows come from the single reports [MCP server security, November 2026](https://spellwarden.ai/research/mcp-server-security-2026-11?utm_source=huggingface&utm_medium=referral&utm_campaign=agent-security-data) and its December successor. The report texts stay under CC BY 4.0; their data is released here under CDLA-Permissive-2.0.
