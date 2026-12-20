#!/usr/bin/env python3
"""Static checks for the JXDL thesis template.

The checks intentionally use only the Python standard library so they can run in
CI without installing a TeX distribution. They do not replace a XeLaTeX build.
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_SUFFIXES = {".tex", ".cls", ".def"}
GRAPHICS_SUFFIXES = (".pdf", ".png", ".jpg", ".jpeg", ".eps", ".svg")
REQUIRED_FILES = (
    "thesis-main.tex",
    "jxdlthesis.cls",
    "references/references.bib",
    "figures/jxdl-logo.png",
    "scripts/chinese-gb7714-2015-numeric.csl",
)

COMMENT_RE = re.compile(r"(?m)(?<!\\)%.*$")
LABEL_RE = re.compile(r"\\label\s*\{([^{}]+)\}")
REF_RE = re.compile(
    r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\*?\s*\{([^{}]+)\}"
)
CITE_RE = re.compile(
    r"\\(?:cite|citep|citet|citeauthor|citeyear|parencite|textcite|"
    r"autocite|footcite|smartcite|supercite|fullcite)\*?"
    r"(?:\s*\[[^\]]*\]){0,2}\s*\{([^{}]+)\}"
)
INPUT_RE = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")
BIB_RESOURCE_RE = re.compile(
    r"\\addbibresource(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}"
)
BIBLIOGRAPHY_RE = re.compile(
    r"\\bibliography(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}"
)
GRAPHICS_RE = re.compile(
    r"\\includegraphics(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}"
)
BIB_KEY_RE = re.compile(r"@\w+\s*[{(]\s*([^,\s)]+)", re.IGNORECASE)


def source_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in SOURCE_SUFFIXES:
            continue
        if ".git" in path.parts or any(part.startswith(".") for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def strip_comments(text: str) -> str:
    return COMMENT_RE.sub("", text)


def read_source_text(path: Path) -> str:
    """Read UTF-8 sources and the class's intentional GBK compatibility file."""
    data = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("unknown", data, 0, 1, "unsupported source encoding")


def display(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def resolve_file(raw_path: str, suffixes: tuple[str, ...]) -> Path | None:
    """Resolve a repository-relative dependency, allowing omitted extensions."""
    value = raw_path.strip()
    if not value or "\\" in value or "#" in value:
        return None

    candidate = ROOT / value
    if candidate.is_file():
        return candidate

    if not candidate.suffix:
        for suffix in suffixes:
            with_suffix = candidate.with_suffix(suffix)
            if with_suffix.is_file():
                return with_suffix
    return None


def collect_bib_keys() -> set[str]:
    keys: set[str] = set()
    for path in sorted(ROOT.rglob("*.bib")):
        if ".git" in path.parts:
            continue
        # Percent signs are valid inside BibTeX values (for example in URLs),
        # so BibTeX data must not be processed as LaTeX source comments.
        text = read_source_text(path)
        keys.update(match.group(1) for match in BIB_KEY_RE.finditer(text))
    return keys


def main() -> int:
    errors: list[str] = []
    files = source_files()

    if not files:
        print("错误：未找到 LaTeX 源文件。", file=sys.stderr)
        return 1

    for relative_path in REQUIRED_FILES:
        if not (ROOT / relative_path).is_file():
            errors.append(f"缺少必需文件：{relative_path}")

    labels: dict[str, list[Path]] = defaultdict(list)
    references: list[tuple[str, Path]] = []
    citations: list[tuple[str, Path]] = []
    dependencies: list[tuple[str, Path, tuple[str, ...]]] = []

    for path in files:
        text = strip_comments(read_source_text(path))

        for match in LABEL_RE.finditer(text):
            labels[match.group(1)].append(path)

        references.extend((key, path) for key in REF_RE.findall(text))
        citations.extend((key, path) for key in CITE_RE.findall(text))

        for match in INPUT_RE.finditer(text):
            dependencies.append((match.group(1), path, (".tex",)))
        for regex in (BIB_RESOURCE_RE, BIBLIOGRAPHY_RE):
            for match in regex.finditer(text):
                for item in match.group(1).split(","):
                    dependencies.append((item.strip(), path, (".bib",)))
        for match in GRAPHICS_RE.finditer(text):
            dependencies.append((match.group(1), path, GRAPHICS_SUFFIXES))

    for label, paths in sorted(labels.items()):
        if len(paths) > 1:
            locations = ", ".join(display(path) for path in paths)
            errors.append(f"重复标签 '{label}'：{locations}")

    for key, path in references:
        for item in key.split(","):
            item = item.strip()
            if item and item not in labels:
                errors.append(f"未定义引用 '{item}'：{display(path)}")

    bib_keys = collect_bib_keys()
    for key, path in citations:
        for item in key.split(","):
            item = item.strip()
            if item and item not in bib_keys:
                errors.append(f"未找到文献条目 '{item}'：{display(path)}")

    for raw_path, path, suffixes in dependencies:
        # Macro-generated paths cannot be resolved statically.
        if "\\" in raw_path or "#" in raw_path:
            continue
        if resolve_file(raw_path, suffixes) is None:
            errors.append(f"缺失文件依赖 '{raw_path}'：{display(path)}")

    chapter_files = sorted((ROOT / "chapters").rglob("*.tex"))
    if not chapter_files:
        errors.append("未找到 chapters/ 下的章节文件")

    print(f"扫描源文件：{len(files)} 个")
    print(f"标签：{len(labels)} 个；文献条目：{len(bib_keys)} 个")
    print(f"章节：{len(chapter_files)} 个；文件依赖：{len(dependencies)} 项")

    if errors:
        print(f"\n检查失败，共 {len(errors)} 个问题：", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print("\n检查通过：未发现重复标签、未定义引用或缺失文件依赖。")
    print("提示：静态检查不能替代 XeLaTeX 实际编译。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
