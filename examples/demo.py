"""两仪演示：二分 → 判定 → 翻转 → 重判拒绝。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from liangyi import LiangyiError, LiangyiPartition, split


def main() -> None:
    print("== 二分不重不漏 ==")
    items = ["动", "静", "刚", "柔", "明", "暗"]
    yin, yang = split(items, lambda s: s in ("动", "刚", "明"))
    print(f"  阳：{yang}")
    print(f"  阴：{yin}")

    print("\n== 既判入账 ==")
    p = LiangyiPartition()
    for name in items:
        p.judge(name, name in ("动", "刚", "明"))
    ok, detail = p.verify()
    print(f"  校验：{detail}")

    print("\n== 生生之谓易（翻转）==")
    print(f"  静 判属 {p.side_of('静')}，翻转 → {p.toggle('静')}")

    print("\n== 重判拒绝 ==")
    try:
        p.judge("动", False)
    except LiangyiError as e:
        print(f"  拒绝：{e}")


if __name__ == "__main__":
    main()
