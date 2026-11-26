# 有限字母表的相邻窗口同和计数

Chain.Ren · 独立研究 · 2026-11-27

对任意有限整数字母表和任意规定的相邻四格之和，给出整块矩形的精确计数公式。应用于平方数组时，证明 [A159225](https://oeis.org/A159225)、[A159226](https://oeis.org/A159226)、[A159227](https://oeis.org/A159227)、[A159228](https://oeis.org/A159228)、[A159229](https://oeis.org/A159229) 的五个经验生成函数。

[完整证明、定义与系数表](PROOF.md) · [复核脚本](verify.py) · [公开版本](https://github.com/Asakitan/square-window-support-enumeration/releases/tag/proof-v1.0.1) · [引用](CITATION.cff) · [来源](SOURCES.md)

运行 `python -B verify.py`（Python 3.8+ 标准库），遍历有限支撑集合并核对五个多项式恒等式。
