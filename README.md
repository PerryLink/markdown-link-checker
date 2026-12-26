# Markdown Link Checker

Find broken links in Markdown before your docs quietly rot.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/markdown-link-checker/test.yml?branch=main&label=build)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/markdown-link-checker&type=Date)](https://star-history.com/#PerryLink/markdown-link-checker&Date)

**This project is an alternative to lychee and markdown-link-check, but specifically optimized for Markdown-focused CLI workflows, documentation maintenance, and Python-based automation using async HTTP checks with aiohttp and asyncio.**

## Features

- ⚡ Async link checking for fast batch validation
- 📝 Extracts links from both `[text](url)` and `<url>` Markdown formats
- 📂 Supports single-file and directory scanning
- 🔁 Supports recursive scans for docs folders and monorepos
- 🎨 Clean CLI output powered by Rich
- 📤 Exportable results for CI pipelines and reporting
- 🧪 Testable Python package structure for long-term maintenance

## Quick Start

```bash
pip install git+https://github.com/PerryLink/markdown-link-checker.git
markdown-link-checker README.md
```

For local development:

```bash
poetry install
poetry run markdown-link-checker ./docs --recursive
```

## FAQ

### Q: What problem does this project solve?
A: It helps developers catch broken HTTP/HTTPS links inside Markdown files before stale documentation hurts trust, onboarding, or SEO.

### Q: How is this different from a general website crawler?
A: This tool is focused on Markdown documents, not full-site crawling. It extracts links directly from Markdown syntax and checks them in a CLI-friendly workflow.

### Q: Can I use it in CI or documentation pipelines?
A: Yes. The project is designed for automation-friendly usage, supports exit codes for failures, and can export machine-readable results.

### Q: Does it support recursive scans for docs directories?
A: Yes. You can scan a whole directory tree with `--recursive` to validate links across nested documentation folders.

### Q: Does it check local relative links too?
A: The current MVP focuses on HTTP and HTTPS links. Relative path validation can be added later as an extended feature.

## Related Projects / Ecosystem

- [PerryLink](https://github.com/PerryLink) — More open source projects from the same maintainer

## License

Apache License 2.0

---

# Markdown Link Checker

在文档链接悄悄腐烂之前，提前找出 Markdown 中的失效链接。

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/markdown-link-checker/test.yml?branch=main&label=build)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/markdown-link-checker&type=Date)](https://star-history.com/#PerryLink/markdown-link-checker&Date)

**本项目可以视为 lychee 和 markdown-link-check 的一种替代方案，但它专门针对 Markdown 文档检查、CLI 工作流和 Python 自动化场景进行了优化，核心基于 aiohttp 与 asyncio 的异步链接检测能力。**

## 核心特性

- ⚡ 基于异步并发的高速链接检测
- 📝 支持提取 `[text](url)` 与 `<url>` 两种 Markdown 链接格式
- 📂 支持单文件与目录扫描
- 🔁 支持递归扫描 docs 目录与多层文档结构
- 🎨 使用 Rich 提供更清晰的命令行输出
- 📤 可导出结果，便于接入 CI 与自动化流程
- 🧪 项目结构标准化，便于测试、维护与发布

## 极速开始

```bash
pip install git+https://github.com/PerryLink/markdown-link-checker.git
markdown-link-checker README.md
```

本地开发方式：

```bash
poetry install
poetry run markdown-link-checker ./docs --recursive
```

## 常见问题解答（FAQ）

### Q: 这个项目主要解决什么问题？
A: 它用于提前发现 Markdown 文档中的 HTTP/HTTPS 死链，避免文档年久失修后出现大量 404、超时或失效链接，影响用户信任、项目形象和搜索表现。

### Q: 它和通用网站爬虫有什么区别？
A: 这个工具专注于 Markdown 文档本身，而不是整站爬取。它直接解析 Markdown 链接语法，更适合开发者在本地、CI 和文档仓库中使用。

### Q: 可以集成到 CI 或文档发布流水线吗？
A: 可以。它适合自动化环境使用，支持失败退出码，也可以输出结果文件，方便后续分析与集成。

### Q: 是否支持递归扫描整个文档目录？
A: 支持。你可以使用 `--recursive` 扫描嵌套目录中的所有 Markdown 文件。

### Q: 目前支持检查相对路径链接吗？
A: 当前 MVP 主要聚焦 HTTP/HTTPS 外链检测。相对路径链接校验可作为后续增强能力继续扩展。

## 推荐项目 / 生态矩阵

- [PerryLink](https://github.com/PerryLink) — 维护者的更多开源项目

## 许可证

Apache License 2.0
