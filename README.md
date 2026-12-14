# 规划酱开放文档（ghchan-guide）

规划酱（GIS 规划工具箱）的公开使用指南与口径文档主仓。这里是文档的**权威源**：Markdown 源文件 + 截图 + 构建脚本；面向读者的网页版在国内镜像 **[ghchan.cn/guide/](https://ghchan.cn/guide/)** 提供。

## 本仓内容

| 路径 | 内容 | 状态 |
|------|------|------|
| `cad_convert.md` + `cad_convert/img/` | CAD导入GIS（dwg/dxf 转 GDB）使用指南 | 试点首发 |
| `notes/` | 工程与产品经验笔记（开发与协作过程中的做法复盘） | 新增 |
| `build_guide.py` + `tool-guide-template.html` | 指南 Markdown → HTML 构建脚本与模板 | 随仓公开，可自行构建 |
| 误差口径 / 术语口径 | 后置批次补充 | 计划中 |

## 目录约定

- 每个工具一份 `{tool_id}.md`（frontmatter 元数据 + `##` 分节正文），截图占位写作 `[截图：文件名.png]`，实际图片放 `{tool_id}/img/`。
- 目录与文件名统一使用工具英文/拼音 id，与工具能力 ID 一致。
- 运行 `python build_guide.py` 可在本地生成对应网页。
- `notes/` 下的经验笔记为纯 Markdown，不走 `build_guide.py` 构建（该脚本按工具 id 定向生成，不扫描目录）。

## 许可

本仓文字与图片内容采用 **CC BY-NC 4.0**（署名-非商业性使用）许可：允许传播、署名引用与改作，**禁止商用转售**。完整法律文本见 [`LICENSE`](LICENSE)。

对外引用口径：

> 规划酱开放文档主仓：github.com/ghchan-nj/ghchan-guide（国内镜像：ghchan.cn/guide/）。本指南及口径文档采用 CC BY-NC 4.0，允许传播与改作、禁止商用转售。

## 参与共创

发现错漏、想补充口径或投稿指南，请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。异步审核制：fork → 修改 → Pull Request，或直接提 Issue 反馈问题。

## 免责声明

文档描述的是工具在特定版本下的行为（见各指南 frontmatter 中的版本适用信息）。工具持续更新，若发现与当前版本不符，欢迎提 Issue 指正。
