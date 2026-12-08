# liangyi · Liangyi (The Two Powers)

[中文](README.md) | English

> Taixuan numerical spectrum · Batch 4 ｜ Genesis seed v1

Liangyi — "yin and yang are thus distinguished; endless generation is called change."

**Positioning**: a minimal, fully verifiable sample of *complete binary partitioning* in the lineage of spectrum repositories (taixuan → taichu → … → taiji → liangyi → hetu → luoshu → xiantian).
**Growth discipline**: follows the lineage rule "append-only, never overwrite"; the operator named by this repository is in the automated evolution loop.
**Wording**: "eternal autonomy" is stated faithfully as *sustainable and pausable*.

## Name semantics and engineering mapping

Liangyi says "yin and yang are thus distinguished — endless generation is called change": a verdict admits no third state, and flipping is itself generation. As engineering semantics, this is a binary partitioner:

| Liangyi semantics | Engineering semantics | Operator |
|---|---|---|
| Yin/yang distinguished (either-or, no third state) | Binary verdict; a predicate assigns the pole | `LiangyiPartition.judge()` |
| Append-only (a settled verdict is never re-judged) | Re-judging rejected | `LiangyiPartition.judge()` |
| Endless generation (yin bears yang, yang bears yin) | Toggles must be justified; unsettled items cannot flip | `LiangyiPartition.toggle()` |
| No overlap, no omission (each item belongs to exactly one pole) | Partition completeness; ambiguity surfaces | `split()` / `verify()` |
| The two powers stay balanced | Yin/yang count reconciliation | `LiangyiPartition.verify()` |

## Quick start

Pure standard library, zero dependencies, Python 3.9+.

```bash
# Self-check (all six assertions green)
python liangyi_cli.py self

# Demo: split → judge → toggle → re-judge rejected
python liangyi_cli.py demo

# Unit tests
python -m unittest discover -s . -p "test_*.py"

# Example script
python examples/demo.py
```

```python
from liangyi import LiangyiPartition, split

yin, yang = split([1, 2, 3, 4], lambda x: x % 2 == 0)  # no overlap, no omission

p = LiangyiPartition()
p.judge("乾", True)      # settled: either yin or yang
p.toggle("乾")           # endless generation: flip
ok, detail = p.verify()  # balance reconciliation
```

(Example parameter values such as `"乾"` are kept as-is from the Chinese docs.)

## The six pieces

- `liangyi.py` — core operator: binary verdict / toggle / balance reconciliation
- `test_liangyi.py` — unit tests (14 cases)
- `liangyi_cli.py` — CLI: `self` check / `demo`
- `examples/demo.py` — example script
- `tests/regression.md` — regression notes (R1–R3)
- `README.md` — this file

## Why keep it, and how to use it

- **Value**: Liangyi is the smallest verifiable sample of *complete binary partitioning* — all three disciplines (verdict, toggle, balance) are assertable. "No overlap, no omission" is the invariant prototype for classification, routing and A/B-type systems.
- **How to use**: complementary within the spectrum — taiji (balance sequences) sits upstream; hetu (graph mapping) sits downstream and can reuse the binary verdict for node classification; guinie (quality gates) can adopt "no overlap, no omission" as a gate assertion.

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Official site</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
