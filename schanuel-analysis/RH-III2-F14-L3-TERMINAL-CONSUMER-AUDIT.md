# III2 / F14：`CovolumeBoundOfX` 到实际 L3 终端消费者审计

## 结论

F14 当前应记为 **NO-GO / TERMINAL OMISSION**，而不是“已经闭合”或“发现了塔长乘子”。固定 12 文件的直接源码链表明：

```text
CovolumeBoundOfX
  -> eventual_L3_of_covolume_alt
  -> linked_bundles_l3_of_open_alt
  -> CovolumeBoundThirdPlaceSeries
  -> row_rRows_stage0_alt
  -> row_rRows_of_parts_alt
  -> IndefiniteRealisationConstantBounds
  -> ShapeOf / HefunFunTop
```

这条链只把逐行 `L3` 事实送入逐行记录。实际装配句是：

```text
covol  := hL3 ... i
miStar := hM  ... i
```

`covol` 与 `miStar` 是两个独立字段。消费者用最大值统一 eventual 阈值，但没有构造跨 cover 的 determinant line，没有把行重数与 L3 组成 joint energy，也没有在终端代入 `m(X)`。因此，“源码中没有显式 row multiplier”只能证明这个局部链没有显式求和，不能证明全塔无损合成。

## 源码精确事实

1. `CovolumeBoundOfX` 在 family 外选一次 `C0`，随后给出每个点、每个足够大的 `C` 的 `L3`。
2. `covolX_of_lift_bounds_and_coreLe` 选择 `C1 + C2 + 1` 与 `max x0 x1`；行指标位于这些选择之后。
3. `eventual_L3_of_covolume_alt` 将该逐点命题搬运为 `summandL3Bound`，不求和。
4. `linked_bundles_l3_of_open_alt` 直接调用上述搬运定理；`CovolumeBoundThirdPlaceSeries` 仍是 row 包装的逐 summand `L3`。
5. `row_rRows_stage0_alt` 将 `hL3`、`hMi`、`hKap`、`hDf` 分开传入 `row_rRows_of_parts_alt`。
6. `row_rRows_of_parts_alt` 分别取得 `hL3` 与 `hM`，只合并常数阈值和空间阈值，然后逐行构造记录。
7. `IndefiniteRealisationConstantBounds` 将 `covol` 与 `miStar` 声明为独立字段；`ShapeOf` 和 `HefunFunTop` 原样转交这些字段。
8. 顶层 `nonempty_hyps_definite_side_of_closed_bound` 把 `hL3` 送入 hypothesis bundle；固定直接路线中没有出现后置的 L3 求和。

## `ChainCompositionCertificate` 六项核对

| 必需字段 | 状态 | 精确缺口 |
|---|---|---|
| chain-indexed determinant line | OPEN / ABSENT | 没有以链节点为索引的同一 based saturated determinant line |
| `m(X)` bound | OPEN / ABSENT | 没有 admissible chain 及其长度/重数的定理级界 |
| cross-cover metric/normalization | OPEN / ABSENT | 没有证明相邻 cover 的度、metric 与 determinant normalization 可交换 |
| joint energy | OPEN / ABSENT | `covol` 与 `miStar` 分立，没有全链 descent-map energy |
| terminal estimate | OPEN / ABSENT | 没有把 `m(X)` 代入最终误差并证明仍满足目标指数 |
| charge owner | OPEN / ABSENT | 没有对象负责证明 divisor/metric/L3 成本只支付一次 |

## 精确 no-go

本审计同时排除两个相反但都不严谨的结论：

- 不能因为 assembler 和记录消费者没有显式倍数，就宣称全塔无损；跨层组合定理根本没有出现。
- 也不能人为添加 `m(X)` 或 row-count multiplier；固定直接消费者没有执行 L3 求和。

因此缺口不是一个尚未算出的常数，而是终端接口缺失：必须新增或定位一个真实的 `ChainCompositionCertificate` 实例，并把它绑定到上述实际消费者，而不是停留在单 cover、单 row 的 `L3` 字段。

## 验收边界

F14 只有在源码提供下列同一条定理链时才能退出 open：链对象与 `m(X)` 界、每个节点的共同 determinant line、层间 metric/normalization 等式、全链 joint energy、代入 `m(X)` 后的终端估计、以及明确的 once-paid charge owner。任一项只在说明文档中出现、但未绑定到实际 `covol` consumer，都不构成闭合。

机器证书为 `rh-iii2-f14-l3-terminal-consumer.json`；固定文件检查器为 `computations/rh_iii2_f14_l3_terminal_consumer_audit.py`。
