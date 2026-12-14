#!/usr/bin/env python3
"""가상자산 국내외 가격·프리미엄 보드 — 심볼 목록의 국내 거래소 가격·24시간 변동·해외 가격·프리미엄(%)을 보드로 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
