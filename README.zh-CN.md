# MCP Doctor

[English](README.md) · [Agent 工作流](SKILL.md) · [分析口径](references/playbook.md) · [模拟样例](examples/)

## 启用工具后，为什么连一句话都发不出去？

从最早出现的错误入手，区分启动、连接、工具发现和请求校验。给出可以复测的下一步，并保留恢复原状的办法。

![模拟清单新增 4 个、移除 1 个、修改 1 个定义，紧凑序列化后的体积增加了 442 字节。更新工具同时存在必填字段疑点。优先核对错误指向的字段，再隔离大小和数量的影响。](docs/preview.svg)

模拟清单新增 4 个、移除 1 个、修改 1 个定义，紧凑序列化后的体积增加了 442 字节。更新工具同时存在必填字段疑点。优先核对错误指向的字段，再隔离大小和数量的影响。

## 无需 Python 即可体验

**浏览器使用** · [下载项目](https://github.com/penghuihou8-afk/mcp-doctor/archive/refs/heads/main.zip) 解压后用浏览器打开 `lab.html`。粘贴工具数组或包含 before 和 after 的对象，按名称或异常筛选，查看服务占用和建议测试分组。所有示例均为模拟数据。可用 Print report 另存为 PDF。

**用 Agent 调用** · 可选用 [Skills CLI](https://github.com/vercel-labs/skills) 或下方手动方式。

```sh
npx skills add penghuihou8-afk/mcp-doctor
```

在 Codex 中试试下面的提示词。Claude Code 可用 `/mcp-doctor` 加上相同的请求。

> $mcp-doctor 启用一个服务后出现 400。请比较这两份脱敏工具清单和错误信息，给出最小对照实验，先不要改配置。

<details><summary>手动安装、更新与移除</summary>

将包含 SKILL.md 的解压目录整体复制到下列项目路径之一，按下表命名，保留脚本和参考资料。

| Client | Project folder |
| --- | --- |
| Codex | `.agents/skills/mcp-doctor/` |
| Claude Code | `.claude/skills/mcp-doctor/` |

开启新会话，查看技能列表并试用。更新前比对本地修改，卸载时将该目录移出技能路径。其他客户端请按其官方目录结构操作。

</details>

## 选择场景

| 任务 | 交付内容 |
| --- | --- |
| 服务起不来 | 检查命令可见性、参数类型与空环境变量。 |
| 模型请求报错 | 对脱敏日志分类，比较工具增删和定义变化。 |
| 多项同时变化 | 分组复测并准备回滚，不会执行配置中的命令。 |

## 复现分析

如需精确计算，在项目根目录用 Python 3.9 以上运行。输出路径需为新文件。

```sh
python3 scripts/analyze.py --demo --html report.html --json report.json
python3 scripts/analyze.py examples/after.json --before examples/before.json --error-log examples/failure.txt --status 400 --before-status 200 --anonymous --html diff.html
python3 scripts/analyze.py examples/launch.json --check-path
python3 -B -m unittest -v
```

浏览器和脚本都在本地处理数据。简单场景可交给 Agent 直接在对话中分析。脚本单文件上限为 32 MB，交互页支持 2 MB 以内的文本，可重置示例。

## 适用范围与隐私

配置和实际发送的工具可能不同。支持 JSON，解析 TOML 需 Python 3.11 以上。脚本不连接服务、不抓取流量、不自动修复配置。匿名模式保留统计量。

请使用脱敏输入。托管 Agent 可能按自身策略处理上下文。分享前检查报告。客户端安装路径提供给使用者自行验证。

[Evaluation cases](docs/evaluation.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)
