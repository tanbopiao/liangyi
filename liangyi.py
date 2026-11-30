"""两仪 · 阴阳既判（liangyi）

道统出处：易有太极，是生两仪——阴阳既判，生生之谓易。
工程映射：二分判定器（binary partition）——
  1) 判定（既判）：每个元素判属一仪，非阴即阳，不容第三态；
  2) 只增不覆盖：已判之仪不改判，重判即拒绝；
  3) 翻转（生生之谓易）：阴生阳、阳生阴，翻转有据；
  4) 不重不漏：划分完备，每元恰属一仪，含糊在校验时现形。

纯标准库，零依赖。
"""

from __future__ import annotations

__version__ = "0.1.0"

YIN = "阴"
YANG = "阳"


class LiangyiError(ValueError):
    """两仪算子入参或不变量违规。"""


def split(items, predicate) -> tuple[list, list]:
    """二分不重不漏：谓词真归阳，假归阴，每元恰现一侧。"""
    yin: list = []
    yang: list = []
    for item in items:
        if predicate(item):
            yang.append(item)
        else:
            yin.append(item)
    return yin, yang


class LiangyiPartition:
    """二分判定账：判定、翻转、守衡复核。"""

    def __init__(self) -> None:
        self._judged: dict[str, str] = {}

    # ---- 判（既判）
    def judge(self, item_id: str, is_yang: bool) -> None:
        if not item_id:
            raise LiangyiError("元素标识不可为空")
        if item_id in self._judged:
            raise LiangyiError(
                f"元素 {item_id} 已判属{self._judged[item_id]}，重判拒绝（只增不覆盖）"
            )
        self._judged[item_id] = YANG if is_yang else YIN

    # ---- 翻（生生之谓易）
    def toggle(self, item_id: str) -> str:
        if item_id not in self._judged:
            raise LiangyiError(f"元素 {item_id} 未判，未判不可翻转")
        self._judged[item_id] = YANG if self._judged[item_id] == YIN else YIN
        return self._judged[item_id]

    # ---- 校验
    def verify(self) -> tuple[bool, str]:
        """守衡复核：每元恰属一仪，无第三态，含糊现形即 FAIL。"""
        for item_id, side in self._judged.items():
            if side not in (YIN, YANG):
                return False, f"含糊现形：{item_id} 判属 {side}，不在两仪之列"
        return True, f"两仪守衡：阴 {self.counts()[0]} 阳 {self.counts()[1]}，无含糊无漏判"

    # ---- 只读视图
    def yin(self) -> list[str]:
        return sorted(i for i, s in self._judged.items() if s == YIN)

    def yang(self) -> list[str]:
        return sorted(i for i, s in self._judged.items() if s == YANG)

    def counts(self) -> tuple[int, int]:
        return (len(self.yin()), len(self.yang()))

    def side_of(self, item_id: str) -> str:
        if item_id not in self._judged:
            raise LiangyiError(f"元素 {item_id} 未判")
        return self._judged[item_id]
