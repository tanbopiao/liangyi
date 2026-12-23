# liangyi · 两仪

[中文](README.md) | English

> 太玄数理谱 · 第四批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
两仪·阴阳既判（生生之谓易）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义与工程映射

两仪讲「阴阳既判，生生之谓易」——判定不容第三态，翻转即是生生。落成工程语义即二分判定器（binary partition）：

| 两仪语义 | 工程语义 | 算子 |
|---|---|---|
| 阴阳既判（非阴即阳，不容第三态） | 二分判定，谓词归仪 | `LiangyiPartition.judge()` |
| 只增不覆盖（已判之仪不改判） | 重判拒绝 | `LiangyiPartition.judge()` |
| 生生之谓易（阴生阳、阳生阴） | 翻转有据，未判不可翻 | `LiangyiPartition.toggle()` |
| 不重不漏（每元恰属一仪） | 划分完备，含糊现形 | `split()` / `verify()` |
| 两仪守衡 | 阴阳计数复核 | `LiangyiPartition.verify()` |

## 快速开始

纯标准库，零依赖，Python 3.9+。

```bash
# 自检（六项断言全绿）
python liangyi_cli.py self

# 演示：二分 → 判定 → 翻转 → 重判拒绝
python liangyi_cli.py demo

# 单元测试
python -m unittest discover -s . -p "test_*.py"

# 示例脚本
python examples/demo.py
```

```python
from liangyi import LiangyiPartition, split

yin, yang = split([1, 2, 3, 4], lambda x: x % 2 == 0)  # 不重不漏

p = LiangyiPartition()
p.judge("乾", True)      # 既判：非阴即阳
p.toggle("乾")           # 生生之谓易：翻转
ok, detail = p.verify()  # 两仪守衡复核
```

## 六件套

- `liangyi.py` — 核心算子：二分判定/翻转/守衡复核
- `test_liangyi.py` — 单元测试（14 用例）
- `liangyi_cli.py` — CLI：`self` 自检 / `demo` 演示
- `examples/demo.py` — 示例脚本
- `tests/regression.md` — 回归沉淀（R1–R3）
- `README.md` — 本文件

## 保存价值与利用方案

- **保存价值**：两仪是最小的「完备二分」可验证样本——判定、翻转、守衡三条法度全部可断言；划分不重不漏是分类、路由、A/B 类系统的不变量原型。
- **利用方案**：与同谱仓互补——taiji（太极·守衡序列） upstream，hetu（河图·图谱）下游可复用二分判定做节点分类；guinie（圭臬·质量门禁）可把「不重不漏」作门禁断言接入。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is liangyi?**
liangyi · 两仪 (liangyi) — 两仪·阴阳既判（生生之谓易）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python liangyi_cli.py self
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
