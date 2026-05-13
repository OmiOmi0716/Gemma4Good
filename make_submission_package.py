from __future__ import annotations

import os
import shutil
import stat
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "submission_package" / "MemoryGuard-FSP"
ZIP_PATH = ROOT / "submission_package" / "MemoryGuard-FSP-Gemma4Good"

INCLUDE = [
    ".gitignore",
    "README.md",
    "requirements.txt",
    "app",
    "data",
    "docs",
    "kaggle",
    "media",
    "scripts",
    "src",
    "tests",
    "outputs/demo_results.json",
    "outputs/cli_gemma_showcase.json",
    "outputs/kaggle_demo_summary.json",
    "outputs/kaggle_gemma_showcase.json",
    "outputs/notebook_summary.json",
    "outputs/medium_benchmark_summary.json",
    "outputs/large_benchmark_cases.json",
    "outputs/large_benchmark_summary.json",
]


def _remove_readonly(func, path: str, _exc_info) -> None:
    os.chmod(path, stat.S_IREAD | stat.S_IWRITE | stat.S_IEXEC)
    func(path)


def remove_tree(path: Path) -> None:
    if not path.exists():
        return
    try:
        shutil.rmtree(path, onexc=_remove_readonly)
    except TypeError:
        shutil.rmtree(path, onerror=_remove_readonly)


def copy_item(rel: str) -> None:
    src = ROOT / rel
    dst = PACKAGE_ROOT / rel
    if not src.exists():
        return
    if src.is_dir():
        if dst.exists():
            remove_tree(dst)
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def main() -> None:
    if PACKAGE_ROOT.exists():
        remove_tree(PACKAGE_ROOT)
    PACKAGE_ROOT.mkdir(parents=True, exist_ok=True)
    for rel in INCLUDE:
        copy_item(rel)
    archive = shutil.make_archive(str(ZIP_PATH), "zip", PACKAGE_ROOT)
    print(archive)


if __name__ == "__main__":
    main()
