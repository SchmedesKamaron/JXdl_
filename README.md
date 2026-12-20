# 江西电力职业技术学院毕业论文 LaTeX 模板

[![License: LPPL](https://img.shields.io/badge/License-LPPL--1.3c-blue.svg)](https://www.latex-project.org/lppl/)
[![Layout](https://img.shields.io/badge/Layout-PKU%20thesis-blue.svg)](https://github.com/SchmedesKamaron/pku-doctoral-thesis)
[![Engine](https://img.shields.io/badge/Engine-XeLaTeX-green.svg)]()

本仓库是**江西电力职业技术学院毕业论文** LaTeX 模板，格式完整沿用北京大学博士学位论文模板 [pku-doctoral-thesis](https://github.com/SchmedesKamaron/pku-doctoral-thesis)：页边距、字体字号、标题间距、页眉页脚、摘要环境、目录与参考文献样式均保持一致。仓库替换学校名称、论文类型与示例文案，移除北京大学校徽与校名图片，并加入江西电力职业技术学院图标。

封面使用仓库内 `figures/jxdl-logo.png`。图标包含中文校名、英文校名与“1958”字样。

---

## 改写范围

| 项目 | 处理方式 |
|---|---|
| 页面布局 | 沿用北大模板：A4，上 3.0 cm、下 2.5 cm、左右各 2.6 cm |
| 字体字号 | 沿用北大模板：正文宋体小四、英文 Times New Roman、标题黑体 |
| 章/节标题间距 | 沿用北大模板的 `ctexset` 与 `\geometry` 设置 |
| 页眉页脚 | 北大模板结构；文字为“江西电力职业技术学院毕业论文”及章标题 |
| 摘要与目录 | 中文摘要、英文 `ABSTRACT`、关键词与目录样式与北大模板一致 |
| 参考文献 | `biblatex` + `gb7714-2015` + Biber，与北大模板一致 |
| 文档类 | `pkuthss.cls` 派生为 `jxdlthesis.cls`，保留上游结构并按本校要求调整 |
| 标识图片 | 删除 `pkulogo.eps`、`pkuword.eps`；新增 `figures/jxdl-logo.png` 作为封面校徽/校名图标 |
| 文案 | 学校名称、论文类型、版权声明、原创性声明与示例条目已改为本校文本 |

---

## 系统要求

- TeX 发行版：TeX Live 2023+ 或 MiKTeX 25+
- 编译引擎：XeLaTeX（必须）
- 参考文献：Biber（`biblatex` 后端）
- 静态检查：Python 3.9+（仅运行 `scripts/check.py` 时需要）
- 可选导出：Pandoc 2.11+（转换为 Word 时需要）
- 操作系统：Windows / macOS / Linux

### 字体

| 字体 | 用途 |
|---|---|
| Times New Roman | 英文正文与数字 |
| Arial | 英文摘要标题 |
| 宋体（SimSun） | 中文正文 |
| 黑体（SimHei） | 各级标题 |
| 仿宋（FangSong） | 封面填写项 |

---

## 快速开始

```bash
git clone https://github.com/SchmedesKamaron/JXdl_.git
cd JXdl_
```

编辑 `thesis-main.tex` 中的 `\jxdlthesisinfo{...}`，填写题目、作者、学号、学院、专业、指导教师、关键词和日期等信息。

```bash
# 完整编译（推荐）
bash scripts/build.sh

# 快速编译单次 XeLaTeX
bash scripts/build.sh quick

# 清理编译产物
bash scripts/build.sh clean

# 静态检查重复标签、引用与文件依赖（无需安装 TeX）
bash scripts/build.sh check

# 转换为 Word（需要 Pandoc）
bash scripts/word-export.sh
```

---

## 目录结构

```text
.
├── thesis-main.tex              # 主文件（编译入口）
├── jxdlthesis.cls               # 文档类，派生自 pkuthss v1.9.4
├── jxdlthesis.def               # 标签定义
├── jxdlthesis-utf8.def          # UTF-8 中文标签
├── jxdlthesis-gbk.def           # GBK 中文标签
├── ctex-fontset-jxdlthesis.def  # 中文字体集配置
├── chapters/                    # 正文各章
├── figures/jxdl-logo.png        # 封面校徽/校名图标
├── references/references.bib    # 参考文献
├── scripts/build.sh             # 编译与检查入口
├── scripts/check.py             # LaTeX 静态检查
├── scripts/word-export.sh       # Pandoc 转 Word
├── scripts/chinese-gb7714-2015-numeric.csl
├── .github/workflows/check.yml  # CI 静态检查
└── .gitignore
```

---

## 格式参数摘要

基础结构来自北大源模板，当前主文件采用以下参数：

| 元素 | 参数 |
|---|---|
| 纸张 | A4 |
| 页边距 | 上 3.0 cm、下 2.5 cm、左 2.6 cm、右 2.6 cm |
| 正文字体 | 宋体小四（12 pt）+ Times New Roman |
| 正文行距 | 固定值 20 pt，首行缩进 2 字符 |
| 章标题 | 黑体三号（16 pt），居中，段前 24 pt、段后 18 pt |
| 一级节标题 | 黑体四号（14 pt），居左，段前 24 pt、段后 6 pt |
| 二级节标题 | 黑体 13 pt，居左，段前 12 pt、段后 6 pt |
| 参考文献 | GB/T 7714-2015，顺序编码制 |
| 页码 | 前置部分大写罗马数字，正文阿拉伯数字 |

---

## 仓库检查

`scripts/check.py` 使用 Python 标准库执行以下检查：

- 必需文件是否存在；
- LaTeX 标签是否重复；
- `\ref` 等交叉引用是否具有对应标签；
- `\cite` 等引用是否具有对应 BibTeX 条目；
- `\input`、`\include`、图片与参考文献路径是否有效。

该检查不替代 XeLaTeX 编译，但可在未安装 TeX 的环境中运行，并已接入 GitHub Actions。

## Word 导出

```bash
bash scripts/word-export.sh
```

脚本将 `thesis-main.tex` 转换为 `thesis-main.docx`，使用仓库内的 GB/T 7714-2015 中文数字顺序 CSL 样式。复杂公式、图表位置、分页和样式仍需在 Word 中人工校对。

## 使用说明

- 本模板包含江西电力职业技术学院毕业论文正文的 LaTeX 排版结构。
- 格式以北京大学博士学位论文模板为准。
- 封面使用 `figures/jxdl-logo.png` 作为校徽/校名图标。

---

## 来源与许可

- 源仓库：[SchmedesKamaron/pku-doctoral-thesis](https://github.com/SchmedesKamaron/pku-doctoral-thesis)，基线提交 `51180a2`。
- `jxdlthesis.cls` 及其 `.def` 文件派生自 [pkuthss v1.9.4](https://github.com/CasperVector/pkuthss)，遵循 [LPPL 1.3c](https://www.latex-project.org/lppl/)；上游版权归 Casper Ti. Vector 等所有。
- 本仓库新增/改写的主文件、说明文档与脚本按公共领域（Public Domain）提供。
- 北京大学校徽、校名图形已从本仓库移除；本仓库不分发相关图片。
- `figures/jxdl-logo.png` 由用户提供，版权归江西电力职业技术学院所有。
- `scripts/chinese-gb7714-2015-numeric.csl` 来源于 [CSL Project Styles（固定提交 `23835fd`）](https://github.com/citation-style-language/styles/blob/23835fd8cdf5c89f43acfbd9116d588dbd230091/china-national-standard-gb-t-7714-2015-numeric.csl)，作者为牛耕田，贡献者为 Zeping Lee，遵循 [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)；详见 `scripts/chinese-gb7714-2015-numeric.LICENSE.txt`。
