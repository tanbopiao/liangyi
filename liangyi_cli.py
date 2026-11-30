"""两仪 CLI：self 自检 / demo 演示。纯标准库，零依赖。

用法：
    python liangyi_cli.py self
    python liangyi_cli.py demo
"""

import argparse
import sys

from liangyi import YIN, YANG, LiangyiError, LiangyiPartition, split


def _self() -> int:
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))

    # 1) 二分不重不漏
    yin, yang = split([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
    check("二分不重不漏（奇偶各归其仪）",
          yin == [1, 3, 5] and yang == [2, 4])
    # 2) 既判非阴即阳
    p = LiangyiPartition()
    p.judge("乾", True)
    p.judge("坤", False)
    check("既判非阴即阳", p.side_of("乾") == YANG and p.side_of("坤") == YIN)
    # 3) 重判拒绝（只增不覆盖）
    try:
        p.judge("乾", False)
        rejudge = False
    except LiangyiError:
        rejudge = True
    check("重判拒绝（只增不覆盖）", rejudge and p.side_of("乾") == YANG)
    # 4) 翻转生生之谓易
    side = p.toggle("坤")
    check("翻转（阴生阳）", side == YANG and p.side_of("坤") == YANG)
    # 5) 未判不可翻转
    try:
        p.toggle("未判")
        unjudged = False
    except LiangyiError:
        unjudged = True
    check("未判不可翻转", unjudged)
    # 6) 守衡复核
    ok, detail = p.verify()
    check("两仪守衡复核", ok and p.counts() == (0, 2) and "无含糊" in detail)

    width = max(len(n) for n, _ in checks)
    all_pass = True
    for name, passed in checks:
        all_pass = all_pass and passed
        print(f"  [{'PASS' if passed else 'FAIL'}] {name.ljust(width)}")
    print("自检: 全绿" if all_pass else "自检: 存在失败")
    return 0 if all_pass else 1


def _demo() -> int:
    print("== 二分不重不漏 ==")
    items = ["动", "静", "刚", "柔", "明", "暗"]
    yin, yang = split(items, lambda s: s in ("动", "刚", "明"))
    print(f"  阳：{yang}")
    print(f"  阴：{yin}")

    print("\n== 既判入账 ==")
    p = LiangyiPartition()
    for name, flag in zip(items, [s in ("动", "刚", "明") for s in items]):
        p.judge(name, flag)
    ok, detail = p.verify()
    print(f"  校验：{detail}")

    print("\n== 生生之谓易（翻转）==")
    print(f"  静 判属 {p.side_of('静')}，翻转 → {p.toggle('静')}")

    print("\n== 重判拒绝 ==")
    try:
        p.judge("动", False)
    except LiangyiError as e:
        print(f"  拒绝：{e}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="两仪 · 阴阳既判（二分判定器）")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("self", help="自检断言")
    sub.add_parser("demo", help="演示：二分→判定→翻转→重判拒绝")
    args = parser.parse_args()
    if args.cmd == "self":
        return _self()
    return _demo()


if __name__ == "__main__":
    sys.exit(main())
