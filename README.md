# MCP Doctor

[简体中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [Field guide](references/playbook.md) · [Examples](examples/)

## Which change broke your MCP setup?

Your client starts, a server connects, then a one-line prompt gets HTTP 400. Find the first failing stage before disabling the wrong integration.

![The current list has four additions, one removal and one edit. Its compact size grew by 442 bytes. A required field in the update tool has no matching local property. Check the error pointer before testing a size limit.](docs/preview.svg)

The current list has four additions, one removal and one edit. Its compact size grew by 442 bytes. A required field in the update tool has no matching local property. Check the error pointer before testing a size limit.

## Try it without Python

**In your browser** · [Download ZIP](https://github.com/penghuihou8-afk/mcp-doctor/archive/refs/heads/main.zip) and open `lab.html`. Paste a named tool array or an object containing before and after arrays. Filter by name, see size by server and inspect candidate groups. All examples are synthetic. Use Print report to save a PDF.

**With an agent** · Install the skill with the optional [Skills CLI](https://github.com/vercel-labs/skills) or use the manual path below.

```sh
npx skills add penghuihou8-afk/mcp-doctor
```

Try this prompt in Codex. In Claude Code, use `/mcp-doctor` with the same request.

> $mcp-doctor My client works until I enable one server. Compare these snapshots and the redacted error. What should I test first? Do not change my configuration.

<details><summary>Manual installation, updates and removal</summary>

Copy the extracted folder containing SKILL.md to one of these project paths. Rename the folder exactly as shown. Keep scripts and references together.

| Client | Project folder |
| --- | --- |
| Codex | `.agents/skills/mcp-doctor/` |
| Claude Code | `.claude/skills/mcp-doctor/` |

Start a fresh session. Check the skill appears and try the sample question. For updates compare your edits before replacing this one folder. To uninstall move that folder out of the discovery path. Other clients may require different paths.

</details>

## Choose a workflow

| Task | What you get |
| --- | --- |
| Client cannot start a server | Inspect command visibility, argument types and empty environment fields. |
| A request fails | Classify a redacted excerpt and compare added, removed and edited definitions. |
| Several tools changed | Plan split tests and rollback checks. No configured command is executed. |

## Reproduce the analysis

For exact calculations use Python 3.9+ from the project root. Choose fresh output paths.

```sh
python3 scripts/analyze.py --demo --html report.html --json report.json
python3 scripts/analyze.py examples/after.json --before examples/before.json --error-log examples/failure.txt --status 400 --before-status 200 --anonymous --html diff.html
python3 scripts/analyze.py examples/launch.json --check-path
python3 -B -m unittest -v
```

The browser and the script work locally. The agent can explain a small case directly in chat. The local CLI accepts files up to 32 MB each. The browser accepts text up to 2 MB and includes a resettable sample.

## Limitations and privacy

JSON and TOML server maps describe configuration. Only a tool list measures definitions. TOML requires Python 3.11+. The CLI does not connect to servers, capture traffic, edit settings or prove provider limits. An alias does not hide byte counts.

Use redacted inputs. Your agent may transmit context under its own data policy. Review local outputs before sharing. Client installation paths are documented for manual verification.

[Evaluation cases](docs/evaluation.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)
