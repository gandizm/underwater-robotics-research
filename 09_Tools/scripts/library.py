"""在本机归档或打开项目指定论文。仅使用 Python 标准库。"""

import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


INVENTORY = Path(__file__).resolve().parents[2] / "08_References" / "paper_inventory.csv"
DEFAULT_ROOT = Path.home() / "Research" / "UnderwaterRobotics"
DIRECTORIES = (
    "papers/navigation", "papers/control", "papers/perception", "papers/cross_domain",
    "reference_presentations", "notes", "reports/navigation", "reports/visual_recognition",
    "reports/source_packages", "metadata", "experiments/raw", "experiments/processed",
)


def paper_path(root, paper_id):
    with INVENTORY.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        matches = [row for row in reader if row["paper_id"] == paper_id]
    if len(matches) != 1:
        raise ValueError(f"题录中 {paper_id} 有 {len(matches)} 条记录，需要唯一匹配。")
    relative = Path(matches[0]["local_pdf"])
    if relative.is_absolute() or ".." in relative.parts or relative.suffix.lower() != ".pdf":
        raise ValueError(f"题录中的 local_pdf 应为库内 PDF 相对路径：{relative}")
    target = (root / relative).resolve()
    target.relative_to(root)  # 也限制通过符号链接指向库外的路径
    return target


def import_pdf(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise FileExistsError(f"目标已存在，保留原件：{target}")
    with source.open("rb") as original:
        if b"%PDF-" not in original.read(1024):
            raise ValueError(f"未识别到 PDF 文件头：{source}")
        original.seek(0)
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
            staging = Path(tmp.name)
        try:
            with staging.open("wb") as output:
                shutil.copyfileobj(original, output)
            # 同目录硬链接保证两个导入争用同一文件名时也不会覆盖。
            os.link(staging, target)
        finally:
            staging.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="本地私有文献库根目录")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="建立归档目录，可重复运行")
    for name, help_text in [("path", "打印归档路径"), ("open", "用 Ubuntu 默认阅读器打开"), ("add", "复制 PDF 到归档路径")]:
        command = commands.add_parser(name, help=help_text)
        command.add_argument("paper_id", help="题录中的项目编号，如 A01")
        if name == "add":
            command.add_argument("source", type=Path, help="来源 PDF 路径")
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    if args.command == "init":
        for folder in DIRECTORIES:
            (root / folder).mkdir(parents=True, exist_ok=True)
        print(root)
        return
    target = paper_path(root, args.paper_id)
    if args.command == "add":
        import_pdf(args.source.expanduser(), target)
    elif args.command == "open":
        if not target.is_file():
            raise FileNotFoundError(f"尚未归档 {args.paper_id}：{target}")
        subprocess.run(["xdg-open", str(target)], check=True)
        return
    print(target)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
