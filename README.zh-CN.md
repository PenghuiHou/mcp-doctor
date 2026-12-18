# MCP Doctor

[English](README.md) · [技能说明](SKILL.md) · [示例文件](examples/)

MCP Doctor 对比两次请求里的工具定义，根据日志提示你优先检查哪个工具、哪个字段。它只读本地文件，不启动 MCP 服务，也不修改配置。

接入一个新服务后，连一句简单的问候都发不出去。[日志](examples/failure.txt)里留下了这条报错。

```text
HTTP 400 · tools[3].input_schema · review required properties
```

![按请求中的顺序，tools[3] 对应 library 的 update 工具。它要求传 item，但只定义了 id。](docs/preview.zh-CN.svg)

`tools[3]` 指向[请求列表](examples/after.json)里的第 **4** 个工具。它把 `item` 列为必填字段，`properties` 里却只定义了 `id`。先核对接口到底需要哪个字段，再用同一条请求复测。

这次工具数也从 2 个涨到了 5 个。仅凭 400 报错，判断不了是不是数量超限。排查索引时要保留实际发送顺序，客户端可能会重排工具。

## 对比工具清单

[下载项目](https://github.com/penghuihou8-afk/mcp-doctor/archive/refs/heads/main.zip)，解压后打开 `lab.html`。在 **Filter tools** 输入 `update`，查看示例里的字段警告。换成自己的数据时，可以粘贴工具数组，或带有 `before` 和 `after` 两个数组的 JSON 对象。

## 让 Agent 排查

```sh
npx skills add penghuihou8-afk/mcp-doctor
```

先删掉密钥、环境变量值和私人内容，再把报错片段和两份清单交给 Codex。

> $mcp-doctor 加了一个 MCP 服务后，连发一句话都会报 400。帮我看一下 failure.txt 和前后两份工具清单，先检查哪一处？请保留原配置。

## 生成诊断报告

在仓库根目录用 Python 3.9+ 运行，打开生成的 `diff.html`。

```sh
python3 scripts/analyze.py examples/after.json --before examples/before.json --error-log examples/failure.txt --status 400 --before-status 200 --html diff.html
```

如果服务根本没启动，可以单独检查[启动配置](examples/launch.json)。`--check-path` 只检查当前终端能否找到命令。TOML 配置需要 Python 3.11+。

```sh
python3 scripts/analyze.py examples/launch.json --check-path
```

[手动安装](docs/install.md#手动安装) · [分析方法](references/playbook.md) · [测试用例](docs/evaluation.md) · [贡献指南](CONTRIBUTING.md)
