# Diagnostic playbook

## Where to look

Ask which settings are active and whether the problem affects one workspace or all of them. Common entry points are the project .mcp.json in Claude Code, mcp_servers in Codex TOML, the mcpServers map in Claude Desktop and Cursor exports, and servers in VS Code JSON. Check the current client UI for profile overrides and disabled entries. These are leads, not an exhaustive search order. Do not enumerate unrelated files. For JSONC, use a sanitized JSON export. Removing comments with a regular expression can invalidate URLs.

| Earliest evidence | Competing explanations | Least invasive discriminating check |
| --- | --- | --- |
| spawn ENOENT | Executable absent or GUI environment different | Compare the configured command with the executable visible to the client. A successful shell lookup does not prove GUI visibility. |
| Starts then closes | Process exits, stdout noise, incompatible transport | Locate the first redacted stderr event. Check whether the documented server expects stdio or HTTP. |
| Initialization times out | Cold start, wrong URL, network access | Check whether the client ever received initialization. Compare timestamps with a known good launch. |
| No tools after initialization | Empty result, disabled entries, deferred loading, pagination | Inspect advertised capabilities and whether a further page was available. |
| HTTP 401 or 403 | Account, permission scope, service routing | Identify the responding service. Check the intended identity without requesting a secret. |
| HTTP 429 or 5xx | Quota, upstream availability | Review retry guidance and timing. Stop repeated tests while throttled. |
| HTTP 400 with tool path | Incompatible schema, invalid name, adapter translation | Follow the pointer in original order and inspect the translated definition. Check the provider's stated constraints. |
| HTTP 400 without tool path | Payload growth, count, schema, non-tool fields | Run the isolation plan below. Compare the entire sanitized request structure, not just tools. |
| Discovery succeeds but call fails | Tool arguments, account, resource, runtime | Compare supplied arguments with the schema. A successful list does not prove execution access. |

## Isolation notebook

Record a case ID, outcome, error class, set of changed definitions, list bytes, client and model versions. Keep statuses of repeated runs. Use the same non-sensitive task and fresh equivalent sessions. No automated traffic is necessary.

| Run | Definitions | What changes next |
| --- | --- | --- |
| 0 | Last known good | If it fails, investigate common infrastructure first. |
| 1 | Current full set | If unstable, repeat the control before bisecting. |
| 2 and 3 | Baseline plus A, then baseline plus B | If one fails consistently, split it again. If both fail, allow multiple causes. |
| 4 | Both groups | If only this fails, vary description length at fixed count, then count at comparable size. |
| 5 | Restore original working set | Verify original task and one unrelated tool. Document remaining uncertainty. |

For an added tool and an edited tool, apply edits by replacement. Treat removals as their own group. Names need to be unique after client prefixing. Keep the original ordering separately for error pointers. Replace suspect descriptions with inert text of comparable length to distinguish content from size. Provider-specific constraints require evidence. Arbitrary thresholds are poor evidence.

## Privacy

The anonymous flag replaces tool and server labels, not unique byte counts or status patterns. Keep the alias mapping private. Static warnings on referenced schemas can be false positives. If the only input is an error, no client modification is justified.

## Input contract and calculation notes

Input may be a JSON array, tools, result.tools, or a configuration with mcpServers or servers. Accept name or function.name, optional server, and inputSchema, input_schema or parameters. For merged lists ensure names are fully qualified. The mcp__server__tool convention is inferred.  JSONC needs conversion.



- Separate observed responses from hypotheses. A server listed in a config may have advertised zero tools or been deferred by the client. Missing list size is unknown.
- Check transport, status and any explicit error pointer first. For 401 or 403 check the intended account and endpoint. For 429 inspect quota and retry guidance. For an indexed schema error localize it using the original order. A generic 400 alone does not prove a limit.
- Compare definitions only when both lists have unique names. Changes ignore object key order. Array bytes use compact UTF-8 JSON, including separators, with no headers, history or prompt. Per-server totals sum individual definitions. Never label either as token count or actual network size.
- Use groups_to_test as a **proposed** experiment. Keep model, client, prompt, other tools and account fixed. Restore the baseline between runs. Test both halves separately, then together. A single failure may indicate a bad definition. Both halves passing suggests a combination effect. Multiple failures may have separate causes. If results vary, repeat baseline first.
- To distinguish volume and count, test shorter descriptions with count fixed, then similar byte sizes at different counts. Record residual differences. Validate local schema warnings against the provider's error path, particularly with references or composed schemas.
