#!/usr/bin/env bash
# 将 LaTeX 论文源文件转换为 Word（需要 Pandoc 2.11+）。
# 用法：bash scripts/word-export.sh

set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

MAIN="thesis-main.tex"
BIBLIOGRAPHY="references/references.bib"
CSL="scripts/chinese-gb7714-2015-numeric.csl"
OUTPUT="thesis-main.docx"

if ! command -v pandoc >/dev/null 2>&1; then
  echo "错误：未找到命令 'pandoc'，请先安装 Pandoc 并确保其已加入 PATH。" >&2
  exit 1
fi

for required_file in "$MAIN" "$BIBLIOGRAPHY" "$CSL"; do
  if [[ ! -f "$required_file" ]]; then
    echo "错误：缺少必需文件 '$required_file'。" >&2
    exit 1
  fi
done

echo "==> 转换 LaTeX → Word（通过 Pandoc）..."
echo "==> 注意：复杂公式、图表位置与分页仍需在 Word 中人工校对。"

pandoc "$MAIN" \
  --from=latex \
  --to=docx \
  --citeproc \
  --bibliography="$BIBLIOGRAPHY" \
  --csl="$CSL" \
  --output="$OUTPUT"

if [[ ! -s "$OUTPUT" ]]; then
  echo "错误：转换完成但未生成有效输出文件 '$OUTPUT'。" >&2
  exit 1
fi

echo "==> 输出：$OUTPUT"
