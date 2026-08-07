#!/usr/bin/env python3
"""JSON／YAML 格式檢查 CLI"""
from __future__ import annotations
import argparse, json
from pathlib import Path

def check_json(path: Path) -> None:
    json.loads(path.read_text(encoding="utf-8"))
    print(f"OK json: {path}")

def check_yaml_lite(path: Path) -> None:
    # 標準庫輕量檢查：鍵值冒號行＋縮排不崩潰即可
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("empty yaml")
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line and not line.strip().startswith("-"):
            raise ValueError(f"line {i}: expected key: value or list item")
    print(f"OK yaml-lite: {path}")

def main() -> None:
    p = argparse.ArgumentParser(description='JSON／YAML 格式檢查 CLI')
    p.add_argument("file", type=Path)
    args = p.parse_args()
    suf = args.file.suffix.lower()
    if suf == ".json":
        check_json(args.file)
    elif suf in (".yml", ".yaml"):
        check_yaml_lite(args.file)
    else:
        raise SystemExit("supported: .json .yml .yaml")

if __name__ == "__main__":
    main()
