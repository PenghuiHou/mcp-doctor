# MCP Doctor

[简体中文](README.zh-CN.md) · [Skill](SKILL.md) · [Examples](examples/)

MCP Doctor compares two sets of MCP tool definitions and helps you trace a request error to a specific tool or field. It reads local files and leaves your servers and configuration alone.

A request that worked yesterday now returns [HTTP 400](examples/failure.txt) after you add a server.

```text
HTTP 400 · tools[3].input_schema · review required properties
```

![The fourth tool in the request requires item but defines only id in its properties.](docs/preview.svg)

`tools[3]` points to the **fourth** tool in the [outgoing list](examples/after.json). Its schema requires `item` but defines only `id` in `properties`. Check which field the tool expects before retrying the same request.

The tool count also grew from two to five. A 400 alone tells you little about a size limit. When looking up a tool by index, use the order the client actually sent. It may differ from discovery order.

## Compare tool lists

[Download the project](https://github.com/penghuihou8-afk/mcp-doctor/archive/refs/heads/main.zip), unzip it and open `lab.html`. Type `update` in **Filter tools** to find the warning. To inspect your own data, paste a tool array or a JSON object containing `before` and `after` arrays.

## Ask an agent

```sh
npx skills add penghuihou8-afk/mcp-doctor
```

Remove credentials, environment values and private content before attaching the log excerpt and both lists. Try this in Codex.

> $mcp-doctor Even a one-line prompt returns 400 since I added a server. Compare failure.txt with the two tool lists. What should I check first? Leave the configuration untouched.

## Generate a report

Run this from the repository root with Python 3.9+ and open `diff.html`.

```sh
python3 scripts/analyze.py examples/after.json --before examples/before.json --error-log examples/failure.txt --status 400 --before-status 200 --html diff.html
```

If the server never starts, check the [launch config](examples/launch.json) separately. `--check-path` checks whether the command is visible in your current shell. TOML input requires Python 3.11+.

```sh
python3 scripts/analyze.py examples/launch.json --check-path
```

[Manual install](docs/install.md) · [Method](references/playbook.md) · [Evaluation](docs/evaluation.md) · [Contributing](CONTRIBUTING.md)
