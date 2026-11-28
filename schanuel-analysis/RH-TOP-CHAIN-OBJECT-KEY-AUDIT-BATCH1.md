# RH TopChainObjectKeyAudit：第一批 R2--R4

日期：2026-11-26

## 0. 范围与纪律

本批执行 `RH-END-TO-END-METHODOLOGY-SECOND-PASS.md` 的 A1，范围严格限定为：

- `R2 -> R3` 的直接 `Row -> VWin -> EveryCharacter` adapter；
- `R3 -> R4` 的 `EveryCharacter -> RiemannHypothesis -> exports`；
- 为判断实际 source key 而必需的单字段/三字段 record packaging。

每条边登记 source key、target key、transport class、cost 和 evidence。transport class 只用：
`equality`、`based iso`、`controlled transport`、`open`。相同名字、相同 rank、可 import
或 theorem 可调用都不构成对象同一性。

本批的 `equality` 包含 definitional equality 和 proof alias，但必须给出实际定义；
`controlled transport` 表示 source/target 不相同但 theorem body 明确消费 source 并产生
target；`open` 表示存在 theorem edge，但对象键、正规化或成本尚未调和。这里没有需要
`based iso` 的边。

## 1. Actual normalized keys

| key | normalized type / identity |
|---|---|
| `K_ROW` | `UpperTheory.GalStar.Row0b (fun h rc => UpperTheory.Zero.LLC.IsRecT h rc)` |
| `K_ROWT` | `UpperTheory.V.Z.Win.RowT`，定义展开为 `K_ROW` |
| `K_MROW` | `UpperTheory.One.M.Row`，定义展开为 `K_ROW` |
| `K_OPEN` | `OpenImageCondition`，单字段 `galoisRepOfPolarizedPairLit : K_ROWT` |
| `K_LIT` | `OpenLiteratureStatements`，字段为 `K_MROW, RecTExists, K_MROW` |
| `K_VWIN` | `forall psi : PChar, VWinAt psi 401` |
| `K_EVERY` | `forall N [NeZero N] chi s, 1/2 < re(s) -> (chi != 1 or s != 1) -> L(chi,s) != 0` |
| `K_RH` | Mathlib `RiemannHypothesis` proposition |
| `K_EXPORT_RH` | root theorem `riemannHypothesis : K_RH` |

`K_ROW=K_ROWT=K_MROW` 是源码定义展开后的 proposition equality，不是“名字相似”或
“rank 相同”。反之，`K_ROW`、`K_VWIN`、`K_EVERY`、`K_RH` 是不同 proposition；它们
之间只能由 controlled theorem 或 open adapter 连接。

## 2. 逐边 ledger

| edge | source key | target key | transport class | cost | evidence | 判定 |
|---|---|---|---|---|---|---|
| E01 `h -> OpenImageCondition.mk h` | `K_ROW` | `K_OPEN.galoisRepOfPolarizedPairLit : K_ROWT` | `equality` | `0`，仅 record packaging | S2 source+consumer | definitionally same row proof |
| E02 `h -> automorphic_window_of_inputs(...,h)` 的 `gal` 参数 | `K_ROW` | `K_ROWT` | `equality` | `0` | S2 source+consumer | `RowT` 展开即 `K_ROW` |
| E03 `vwin_of_row` | `K_ROW` | `K_VWIN` | `open` | **OPEN**：branch constants、`psi`/field/window scale 的统一收费未在该 adapter 暴露 | S2 theorem body；全语义 S3 未闭合 | **首个 open：保留** |
| E04 `h -> OpenLiteratureStatements` 第一、三字段 | `K_ROW` | 两个 `K_MROW` 字段 | `equality` | `0`，record packaging | S3 active final call | 两字段是同一个 `h`，非两个独立 rows |
| E05 `recTExists -> OpenLiteratureStatements.localLanglandsExists` | `RecTExists` | `RecTExists` | `equality` | `0` | S3 active final call | exact theorem value |
| E06 `hV -> every_character_of_literature_of_vWin` | `K_VWIN` 加 `K_LIT` | `K_EVERY` | `controlled transport` | adapter 本身无显式数值收费；内部 published/Green/imprimitive 成本归各 supplier | S3 direct consumer；深 semantic leaves partial | actual body 把 `hV` 作为最后输入消费 |
| E07 `everyCharacter_of_row` | `K_ROW` | `K_EVERY` | `controlled transport` | 不新增独立成本；继承 E03、E06，禁止 wrapper 重收 | S3 source route | exact assembly body |
| E08 strong-row theorem -> `everyCharacter` | theorem proof of `K_ROW` | `K_ROW` consumer slot，再到 `K_EVERY` | `equality` at slot | `0` at slot；E07 成本继承 | S3 active consumer | proof application，不是对象转换 |
| E09 `EveryCharacter -> rh_of_every` | `K_EVERY` | `K_RH` | `controlled transport` | `0` numeric；specialize `N=1, chi=1` 并调用 zeta right-half-plane bridge | S3 source body；compiled export closure separately known | proposition changes，非 equality |
| E10 `everyCharacter -> allChi`、`rh_of_every allChi -> rhOfAll` | `K_EVERY` | `K_EVERY` then `K_RH` | `equality` then `controlled transport` | alias `0`；RH transport同 E09 | S3 actual kernel wrapper | root export 使用的活动路径 |
| E11 `rhOfAll -> riemannHypothesis` | `K_RH` | `K_EXPORT_RH` theorem proof of `K_RH` | `equality` | `0` | S3 source + external compiled/export evidence | exact proof alias |

## 3. 首个 open 的精确含义

E03 不是说 `vwin_of_row` 没有 Lean proof。其 body 明确调用：

```text
automorphic_window_of_inputs
  (OpenImageCondition.mk h)
  baseChangeN
  h
```

问题是 A1 审计需要的不只是可居住的 implication。`K_ROW` 量化 number field、place、
prime、cusp form 和 local representation data；`K_VWIN` 量化 primitive character、
`eps,e,q,d,X,Y,x` 并固定窗口常数 `401`。当前直接 adapter 没有暴露下列 join：

1. row 中 field/place/local type 与每个 `psi : PChar` 的 construction key；
2. `PageN/VAt/VWinAt` 的 `eps,q,d,e,x` 与上游 branch 参数的同一性；
3. base-change、open-image、literal-automorphy、covolume 等内部成本到 `401` 的唯一收费表；
4. source edge 与对应 compiled node、axiom set、semantic normalization 的同 artifact join。

因此 E03 的 theorem existence 是活动性证据，但 transport class 必须保持 `open`。后续 E06
到 E11 即便类型和 consumer 很清楚，也不能倒推 E03 已闭合。

## 4. Drift 检查结果

本批没有发现 `K_ROW/K_ROWT/K_MROW` 的类型 drift：三者定义展开一致，且
`everyCharacter_of_row` 把同一个 `h` 放入 literature record 的第一和第三字段。

发现一个需要防止的**信用 drift**：E06 的大量 wrapper 可能接受 `K_LIT` 却不投影它；
其 proof credit 必须归实际内部 supplier。A5 首批已经确认三个真实 literature 字段活动，
但没有把 wrapper 名称当作额外对象或成本。

发现一个保留的**normalization open**：E03。它是本批首个未闭合对象运输点，也是后续
A2/A3/A6 应优先 join 的边。

## 5. Cost 与 evidence 边界

- `equality`/alias/record packaging 边 cost 为 `0`；不得把同一 row proof 因装入两个字段
  收费两次。
- `controlled transport` 的 `0 numeric` 只表示 wrapper 没有新显式数值常数，不表示
  其深 supplier 免费。
- E03 cost 为 OPEN；不能从 target 常数 `401` 反推所有 branch cost 已唯一调和。
- S3 source route、compiled closure、axiom closure、semantic fidelity 是不同列。本批
  checker 固定 source anchors，不产生 S4。

## 6. 下一步退出证书

要把 E03 从 `open` 升为 `controlled transport`，至少需要：

```text
RowToVWinObjectKeyCertificate
  rowKey
  primitiveCharacterKey
  fieldPlaceLocalTypeMap
  windowParameterMap
  constant401Ledger
  supplierConsumerSlice
  sourceCompiledAxiomSemanticJoin
  noDuplicateCharge
```

随后对 E06 的 deep published/Green/imprimitive leaves 做同 artifact semantic join。本批只
完成 R3--R4 和直接 R2--R3 adapter 的第一层对象键审计：
`first_open=E03`，`full_object_reconciliation=false`，
`mathematical_completion_claim=NONE`。

