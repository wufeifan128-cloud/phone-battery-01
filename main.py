"""Phone Battery 参赛入口：3% 电量第一人称，25 词内。"""
from pathlib import Path

LINE = (
    "Three percent left, and you spent me on 400 flashlight checks and one "
    "video of a raccoon washing grapes."
)


# 修订：浣熊洗葡萄的具体细节代替泛泛抱怨。
def main() -> None:
    assert len(LINE.split()) <= 25 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
