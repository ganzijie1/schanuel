# RH A4 ActiveConsumerSliceAudit

日期：2026-11-26

## 0. 结论边界

本审计从 `VWin`、`EveryCharacter` 和 `src/Main.lean` 的五个 exports 反向提取**当前证据允许确认的最小直接源码活动切片**。它没有本地复建外部约 116M 条 compiled dependency edges，也没有把 import closure 当 proof-term closure。

本轮结论是：

```text
source_direct_slice=PASS
per_node_compiled_join=OPEN
field_projection_census=OPEN
A4_OVERALL=PARTIAL
completion_claim=NONE
```

`PASS` 只适用于本文列出的直接 proof-body edge 和 pinned source hashes。`A4` 整体保持 `PARTIAL`，不宣称 RH 已证明，也不宣称全传递最小切片已经取得。

## 1. 固定语料与 roots

源语料固定为：

```text
repository: E:/schanuel/anthropic-rh-grh/lean-source
commit: 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4
src/Main.lean sha256:
  79950db1ad48869e7cd8774e6f7d01add301e373b2cc58cf1d7eb63ce6a59b5b
external Main.olean sha256:
  9146dfb4148e24d2252e04c50742f3e49dd126dfcc5006d10bf5f873ddf796ad
```

七个 roots 是：

1. `UpperTheory.Top.VWin`；
2. `UpperTheory.EveryCharacter`；
3. `riemannHypothesis`；
4. `riemannZeta_eq_zero_re`；
5. `LFunction_ne_zero_of_half_lt_re`；
6. `LFunction_eq_zero_re`；
7. `LFunction_eq_zero_re_of_isPrimitive`。

五个 export 的 exact source bodies 是：

```text
riemannHypothesis                    := rhOfAll
riemannZeta_eq_zero_re               := rhOfAll
LFunction_ne_zero_of_half_lt_re      := allChi
LFunction_eq_zero_re                 := claimAll.2.1
LFunction_eq_zero_re_of_isPrimitive  := critAll
```

因此五个 export 并不是五条互不相关的证明；它们在 `MainTheorems.lean` 汇到 `allChi : UpperTheory.EveryCharacter`。

## 2. 四种活动性分类

### `actual_consequence`

源码 proof body 直接引用供应者，且其结论流入 root。它只证明 source edge 活动；若没有逐常量 compiled join，compiled 列仍为 open。

### `constructor_only`

声明只负责构造 record/package 并把它送入下游。若尚未证明哪些字段被实际投影，就不给每个字段供应者 proof credit。constructor 存在和 record 被传递，不等于所有字段承重。

### `import_only`

模块或声明可从 root 的文件 import closure 到达，但 root proof body 没有活动 consequence edge。此类项不得因为“编译过”“同名”或“在同一文件”而记功。

### `open`

现有 source/top-chain/compiled 摘要不足以判定具体字段或逐常量边。保持 open 比从 import 或 theorem 名推断更准确。

## 3. 已确认的活动脊柱

### 3.1 五个 exports 到 `EveryCharacter`

```text
riemannHypothesis, riemannZeta_eq_zero_re
  -> rhOfAll
  -> Formalism.VW.rh_of_every allChi

LFunction_ne_zero_of_half_lt_re
  -> allChi

LFunction_eq_zero_re
  -> claimAll
  -> allChi + Claim.strip allChi + Claim.zeta allChi

LFunction_eq_zero_re_of_isPrimitive
  -> critAll
  -> Formalism.VW.critLine allChi

allChi
  -> UpperTheory.FinalTheorems.everyCharacter
```

这部分所有边均由 `Main.lean` 或 `Supplements/Kernels/MainTheorems.lean` 的直接 body 支持，分类为 `actual_consequence`。

一个重要的负结果是：

```text
UpperTheory.FinalTheorems.riemannHypothesis
```

虽然在 `CharacterBoxes/MainConclusion.lean` 中存在，但五个 export 实际调用 `rhOfAll -> Formalism.VW.rh_of_every`。因此该同名顶层定理在 A4 roots 下分类为 `import_only`，不计 proof credit。

### 3.2 `EveryCharacter` 到活动 `VWin`

```text
UpperTheory.FinalTheorems.everyCharacter
  -> everyCharacter_of_row
  -> galoisLocalGlobalStrong_recParameter

everyCharacter_of_row h
  -> every_character_of_literature_of_vWin
       OpenLiteratureStatements {h, recTExists, h}
       (vwin_of_row h)
```

这里有三层不同状态：

| 对象 | 分类 | 理由 |
|---|---|---|
| `everyCharacter_of_row` | `actual_consequence` | 被 final producer 直接调用 |
| `galoisLocalGlobalStrong_recParameter`、`recTExists` | `actual_consequence` | 直接填入被消费的三字段 record；top-chain 记录活动投影 |
| `OpenLiteratureStatements.mk` | `constructor_only` | record 构造本身不把每个深层 wrapper 自动升级为承重 supplier |
| `every_character_of_literature_of_vWin` | `actual_consequence` | 直接输出 `EveryCharacter` |
| record 内全部 published field suppliers | `open` | 必须逐 projection 审计，不能由 record 整体传递推断 |

### 3.3 `vwin_of_row` 到 Count/Sum 汇合

本轮确认了此前不能仅凭同类型推断的一条关键活动链：

```text
vwin_of_row
  -> automorphic_window_of_inputs
  -> v_window_of_depth_zero_residual_bc_cm
  -> v_window_of_literal_automorphy_n
  -> v_window_of_automorphy_csd_ss_mono_odd
  -> vwin_of_hypotheses_H_E_alt
  -> Core.of_four_alt
  -> vwin_of_counts
```

因此 `vwin_of_counts` 不是一个与 final route 无关的“另一个 VWin 构造器”；它确实位于 final `EveryCharacter` 的 source consequence path 上。

`vwin_of_hypotheses_H_E_alt` 直接取得：

- `LemmaK`；
- end data；
- `CountI`；
- `CountII` 和 `CountIII`；
- `CountV`；
- 然后交给 `Core.of_four_alt`。

`Core.of_four_alt` 再构造 `ThmBab K 401`、`ThmBcFree` 和 `CountZ`，最终调用 `vwin_of_counts`。这些 branch outputs 对 final VWin 是 `actual_consequence`；但每个 branch 的全传递 compiled/semantic supplier closure 不由本轮自动闭合。

### 3.4 Count/Sum 到 VWin 的直接源码切片

`JointWinOfCounts.lean` 给出以下直接链：

```text
CountII + CountV + countVs + countIV -> sumIn
CountI + CountZ + CountII + CountIII -> sumOut
sumIn + sumOut                       -> pointHV_of_counts
pointHV_of_counts                    -> thmHV_of_counts
thmHV_of_counts + ThmBab             -> jointWin_of_counts
jointWin_of_counts + ThmBcFree       -> vwin_of_counts
```

这关闭了命名接口层的“Count/Sum 是否真的进入 final VWin”问题。它没有关闭各 Count supplier 的深层输入、对象身份、量词和 compiled join。

## 4. constructor-only 边界

下列包构造器在 source path 上真实出现，但本轮不把其全部字段当作 `actual_consequence`：

| 构造器 | 下游 | 本轮边界 |
|---|---|---|
| `OpenLiteratureStatements.mk` | `every_character_of_literature_of_vWin` | 三字段顶层用途已知；深 published wrappers 逐字段活动性仍 open |
| `LiteratureRankNHypothesis.mk` | `v_window_of_literal_automorphy_n` | package 被消费；field projection census 未完成 |
| `local_inputs_from_literature` | rank-N package | record constructor；各 local theorem 需实际 projection edge |
| `automorphic_inputs_from_literature` | rank-N package | 同上 |
| `cm_abelian_inputs_from_literature` | automorphic window | 同上 |

这一区分阻止两种误报：

1. record 有 50 个字段，所以 50 个 theorem 都对 root 承重；
2. 某字段 wrapper 名称很强，所以它一定提供所宣传的数学 consequence。

## 5. import-only 证书

### 5.1 wrapper imports

`MainTheoremsAll.lean` 只含 imports，并不重新定义五个 export 使用的 proof bodies。其中：

```text
Development.AutomorphicArithmetic.AutomorphicVarieties.SmallClassNumbers.CorGKOf
```

对本次 roots 是 `import_only`。

`MainTheoremsCritical.lean` 同样只 re-export `MainTheorems` 并额外 import：

```text
...SmallClassNumbers.ClassNumberThree
...SmallClassNumbers.LenEqZeroIff
...SmallClassNumbers.OnePoint
```

这些模块可能包含正确且重要的定理，但没有进入 `Main.lean` 五个 root 的上述 proof bodies，所以 A4 不给活动 proof credit。

### 5.2 同名 alternate theorem

`UpperTheory.FinalTheorems.riemannHypothesis` 是一个有效声明，但 source roots 没有调用它。存在、同名、同结论和处于 import closure 都不能替代实际 consequence edge。

## 6. compiled 证据边界

当前 compiled records 支持：

- 五个 export roots 的独立构建、statement/axiom 核对和多内核重放；
- 五 roots 联合 closure 为 1,478,243 constants；
- `riemannHypothesis` closure 为 1,478,219 constants；
- 约 116M edges，最长链 462。

本地缺少 exact per-declaration edge table。因此不能对本文每个 source edge声称“已经与外部 compiled graph 的同一 FQN/hash 节点逐边 join”。结构化证书把非 root 节点的 compiled 状态写为：

```text
exact_local_join_open
member_reported_not_locally_joined
field_projection_join_open
```

这也是 `A4_OVERALL=PARTIAL` 的主要原因。外部总量摘要不能替代逐节点 join。

## 7. 结构化证书

机器可读证书位于：

```text
rh-active-consumer-slice-a4.json
```

它包含：

- commit、source/export hashes 和 compiled 摘要；
- 七个 roots；
- 12 个 pinned source files 及 SHA-256；
- declaration nodes 和四类 activity status；
- consumer-to-supplier direct edges 及 exact source anchors；
- import-only evidence；
- open frontiers 和非完成边界。

边方向固定为 `consumer -> supplier`。证书自称的是 `minimal_known_direct_source_slice_with_compiled_boundaries`，而不是 full transitive minimal slice。

## 8. 低内存 checker

检查器：

```text
python computations/rh_active_consumer_slice_audit.py
```

它只流式计算 12 个文件的 hash，并读取这些目标文件验证直接 proof-body anchors。它不扫描 175,187 modules，不加载 1 GB SQLite，不复建 compiled edge table。

检查项：

- root set 和 source artifact 是否漂移；
- pinned file hash 是否一致；
- 每条 `actual_consequence`/`constructor_only` edge 是否有直接源码 anchor；
- `import_only` 节点是否被错误接入活动边；
- constructor 是否被误当作字段 consequence；
- compiled join 和 field census 是否继续保持 open；
- 文档是否保留 `A4_OVERALL=PARTIAL` 和 `completion_claim=NONE`。

checker 的 `PASS` 表示证书内部和 pinned source 一致，不表示数学证明完成。

## 9. A4 状态与后续接口

本轮关闭：

1. 五 exports 到 `EveryCharacter` 的直接 source route；
2. final `EveryCharacter` 到活动 `vwin_of_row` 的直接边；
3. `vwin_of_row` 到 `vwin_of_counts` 的真实 source consequence path；
4. Count/Sum/PointHV/JointWin 到 VWin 的直接 source chain；
5. 代表性 constructor-only、import-only 和 alternate-route 误报。

仍开放：

1. 逐 declaration 的 external compiled edge join；
2. `OpenLiteratureStatements` 和 `LiteratureRankNHypothesis` 全字段 projection census；
3. whole-record/typeclass/coercion/higher-order hidden channels；
4. branch suppliers 的全传递 source/compiled/axiom/semantic 四账本；
5. 对象、量词和预算的 A1/A2/A3 审计。

## 10. CountV batch 2 extension

`RH-A4-COUNTV-ACTIVE-CONSUMER-SLICE-BATCH2.md` and
`rh-countv-active-consumer-slice-batch2.json` expand the active `CountV`
frontier through the concrete printed-input producer to
`abstract_count`, `hostFrame_count`, private `hc_count`, and
`selmerComplex_finite_and_euler_characteristic`.  They also record the direct
`exists_relations -> Abs.coord_count` consumer branch that turns the
Selmer/obstruction dimensions into the shared `V` used by the final CountV
inequality.

The extension separates the import-only
`UnitaryThreeDeformations.CountVOf` and `HeightAndVanishing.FinalU` modules
from the active theorem in `DenseThresholdCases/CountVOf.lean`.  Private
helper compiled joins, deep compiled/axiom closure, and the complete
`Frame`/`IsHostFrame` projection census remain open.  Thus batch 2 is partial
and does not change the A4 or mathematical completion status.

因此 A4 不能升级 `E_END_TO_END` 为 closed，也不能被用作 RH 完成声明。
