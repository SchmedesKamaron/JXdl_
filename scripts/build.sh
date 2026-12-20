#!/usr/bin/env bash
# ============================================================
# 江西电力职业技术学院毕业论文 — 编译脚本
#
# 用法：
#   bash scripts/build.sh          # 完整编译（XeLaTeX + Biber）
#   bash scripts/build.sh quick    # 快速单次编译
#   bash scripts/build.sh watch    # 监视模式（自动重编译）
#   bash scripts/build.sh check    # 静态检查标签、引用与文件依赖
#   bash scripts/build.sh clean    # 清理编译产物
#   bash scripts/build.sh help     # 显示帮助
# ============================================================

set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

MAIN="thesis-main"

print_help() {
  cat <<'EOF'
用法：bash scripts/build.sh [模式]

模式：
  full       完整编译：latexmk -xelatex（含参考文献，推荐首次或有引用变更时使用）
  quick      快速编译：单次 xelatex（仅修改正文文字，无新引用时使用）
  watch      监视模式：文件变更后自动重新编译（需 latexmk 支持）
  check      静态检查：重复标签、未定义引用、缺失文献与本地文件依赖
  clean      清理编译产物（保留 .tex 源文件和 .pdf）
  help       显示本帮助信息

示例：
  bash scripts/build.sh           # 完整编译
  bash scripts/build.sh quick     # 快速查看排版效果
  bash scripts/build.sh check     # 提交前检查
  bash scripts/build.sh watch     # 写作时保持后台编译
  bash scripts/build.sh clean     # 清理临时文件
EOF
}

require_command() {
  local name="$1"
  if ! command -v "$name" >/dev/null 2>&1; then
    echo "错误：未找到命令 '$name'，请先安装并确保其已加入 PATH。" >&2
    exit 1
  fi
}

run_full() {
  require_command latexmk
  require_command xelatex
  require_command biber
  echo "==> 完整编译（XeLaTeX + Biber）..."
  latexmk -xelatex -interaction=nonstopmode -file-line-error "$MAIN.tex"
  echo
  echo "==> 编译完成：$MAIN.pdf"
}

run_quick() {
  require_command xelatex
  echo "==> 快速编译（单次 XeLaTeX）..."
  xelatex -interaction=nonstopmode -file-line-error "$MAIN.tex"
  echo
  echo "==> 完成：$MAIN.pdf（参考文献未更新）"
}

run_watch() {
  require_command latexmk
  require_command xelatex
  require_command biber
  echo "==> 监视模式启动（Ctrl+C 退出）..."
  latexmk -xelatex -pvc -interaction=nonstopmode -file-line-error "$MAIN.tex"
}

run_check() {
  local python_cmd=""
  if command -v python3 >/dev/null 2>&1; then
    python_cmd="python3"
  elif command -v python >/dev/null 2>&1; then
    python_cmd="python"
  else
    echo "错误：未找到 Python 3，请先安装并确保其已加入 PATH。" >&2
    exit 1
  fi
  "$python_cmd" scripts/check.py
}

run_clean() {
  echo "==> 清理编译产物..."
  if command -v latexmk >/dev/null 2>&1; then
    latexmk -xelatex -c "$MAIN.tex"
  fi
  # 额外清理 biblatex/biber 与编辑器产物。
  rm -f -- \
    "$MAIN.aux" "$MAIN.bbl" "$MAIN.bcf" "$MAIN.blg" \
    "$MAIN.fdb_latexmk" "$MAIN.fls" "$MAIN.lof" "$MAIN.log" \
    "$MAIN.lot" "$MAIN.out" "$MAIN.run.xml" "$MAIN.synctex.gz" \
    "$MAIN.toc" "$MAIN.xdv" "$MAIN.nav" "$MAIN.snm" "$MAIN.vrb"
  echo "==> 清理完成（.tex 源文件和 .pdf 已保留）"
}

if [[ $# -gt 1 ]]; then
  echo "错误：最多只能指定一个模式。" >&2
  echo >&2
  print_help >&2
  exit 1
fi

MODE="${1:-full}"
case "$MODE" in
  full)  run_full ;;
  quick) run_quick ;;
  watch) run_watch ;;
  check) run_check ;;
  clean) run_clean ;;
  help|-h|--help) print_help ;;
  *)
    echo "错误：未知模式 '$MODE'。" >&2
    echo >&2
    print_help >&2
    exit 1
    ;;
esac
