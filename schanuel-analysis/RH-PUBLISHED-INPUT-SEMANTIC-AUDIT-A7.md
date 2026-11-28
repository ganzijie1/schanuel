# RH A7 PublishedInputSemanticAudit：R3 活动投影与 published leaves

日期：2026-11-26

## 0. 范围、状态与证据纪律

本审计固定在 R3 活动文件
`EveryCharacterOfLiteratureOfVWin.lean`，只沿实际投影和实际 consumer 检查：

```text
OpenLiteratureStatements { h, recTExists, h }
  -> pair_u / carU / literature_automorphy / final LLC input
  -> every_character_of_literature_of_vWin
```

不因 `*_of_literature` 名称、record constructor、import reachability 或相同 rank 认定语义
忠实。每项分开登记 intended proposition、actual normalized type、assumption use、
normalization、active consequence，以及 source/compiled/axiom/semantic 四列。

状态词：`ACCEPTED-SOURCE` 只表示本地类型/body/consumer 已核对；`MISMATCH` 表示已有
明确 name/type/model witness；`OPEN` 表示深叶或证据列未闭合。source PASS 不能填补
compiled/axiom/semantic OPEN。本文件不声称 RH 闭合。

## 1. 三字段 record 的 actual normalized ledger

`OpenLiteratureStatements` 实际只有三字段，最终实例是 `{h, recTExists, h}`，其中
`h : K_ROW`，且 `UpperTheory.One.M.Row` 定义展开为同一个 `K_ROW`。

| ID | intended proposition | actual normalized type | assumption use | normalization | active consequence | source | compiled | axiom | semantic | 状态 |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 `caraianiLocalGlobalDual` | dual local-global Galois row | `K_ROW = Row0b(IsRecT)` | 直接投影到 `carU_local_global_of_literature`；另装入 `literature_automorphy.car` | 同一 field/place/local-component row；dual 运输另需 Gelfand--Kazhdan | 进入 `CarUAlt`，并成为 R3 automorphy bundle 的 `car` | PASS，S3 projection | exact field edge join OPEN；顶层 compiled closure 已知 | local axiom slice OPEN | row source normalization已读；深 LitAut leaves OPEN | `ACCEPTED-SOURCE/OPEN` |
| P2 `localLanglandsExists` | local Langlands correspondence existence | `UpperTheory.Zero.LLC.RecTExists` | `local_langlands_recT_exists_of_literature O := O.localLanglandsExists`；又进入 reconstructed `local_langlands_gl_recT_exists...` | `IsRecT` normalization；raw local representation 不得替换 `algNorm` consumer | final `every_character...` 的 LLC 参数及若干 local adapters | PASS，S3 projection | exact projection compiled join OPEN | axiom slice OPEN | direct type matches；transitive LitLoc semantics OPEN | `ACCEPTED-SOURCE/OPEN` |
| P3 `galoisRepOfPolarizedPairLit` | polarized-pair strong Galois row | `K_ROW = Row0b(IsRecT)` | 进入 `pair_u_of_literature` 的最后参数 | 同一 `h` 与 P1；`field_of_starFull_alt` 实际只消费此 row | 产生 `PairUAlt`，再进入 `CuspUAlt`/automorphy bundle | PASS，S3 projection | exact field edge join OPEN | axiom slice OPEN | row normalization source-confirmed；deep theta/Galois leaves OPEN | `ACCEPTED-SOURCE/OPEN` |

P1 和 P3 不是两个独立 published assumptions：最终 constructor 把同一个内部证明 `h`
放入两个字段。它们在 consumer 中角色不同，但不能重复计算 proof credit 或成本。

## 2. 活动 wrapper 与 assumption-use ledger

| ID | intended proposition / advertised role | actual normalized type/body | assumption use | normalization | active consequence | source | compiled | axiom | semantic | 状态 |
|---|---|---|---|---|---|---|---|---|---|---|
| W1 `local_langlands_recT_exists_of_literature` | 从 literature record 提供 LLC existence | `RecTExists := O.localLanglandsExists` | 只用 P2 | identity | 给 W2 和 reconstructed LLC | PASS | OPEN edge join | OPEN | 类型和模型匹配 | `ACCEPTED-SOURCE` |
| W2 `field_of_starFull_alt` | 名称/签名暗示 LLC、local converse、Langlands exhaustion 共同加强 row | `(RecTExists) -> LocalConverseGL -> LanglandsExhaustionGL -> K_ROW -> PairUAlt`; body `pairU_of_star_alt H` | **前三参数未使用，只消费 P3 row** | `K_ROW -> PairUAlt`；证明信用归 row | `pair_u_of_literature` | PASS，body exact | OPEN edge join | OPEN | assumption-use/advertised-role mismatch；结论本身 substantive | `MISMATCH: ignored-premise/thin-adapter` |
| W3 `carU_local_global_of_literature` | dual local-global row 产生 `CarUAlt` | `ofDual_star_alt(GKD, O.caraianiLocalGlobalDual)` | 用 P1；另用 Jacquet--Shalika、multiplicity-one 生成 GKD | dual/polarization normalization explicit | `literature_automorphy.car` 和 W4 第三参数 | PASS | OPEN edge join | OPEN | direct transport source-confirmed；GKD deep leaves OPEN | `ACCEPTED-SOURCE/OPEN` |
| W4 `carU_of_finite_gl_recT` | 名称/签名暗示 finite-GL 与 LLC 加强 `CarUAlt` | `AutomorphicFormsFiniteGL -> RecTExists -> CarUAlt -> CarUAlt := fun _ _ h => h` | **前两参数未使用，只返回 W3** | identity on `CarUAlt` | `carU_above_l_of_literature` | PASS，body exact | OPEN edge join | OPEN | proof-credit mismatch；并非新 above-l compatibility proof | `MISMATCH: ignored-premise/thin-adapter` |
| W5 `unramified_doubling_gl_of_literature` | unramified doubling theorem | actual type `Published.UnramifiedDoublingGL`; body `UnramDoublingProof.unramifiedDoublingGL` | 不使用 `O`，使用内部 substantive supplier | supplier normalization需在其深链审计 | final analytic published bundle | PASS | local compiled edge OPEN | axiom OPEN | wrapper语义为 adapter-only；supplier semantic OPEN | `ACCEPTED-SOURCE/OPEN` |
| W6 `weil_siegel_formula_unitary_of_literature` | unitary Weil--Siegel formula | actual type `Published.WeilSiegelFormulaUnitary`; body `UpperTheory.Lit.Sw47.weilUnitary` | 不使用 `O`，使用内部 substantive supplier | unitary group/measure normalization属于深 supplier | final analytic published bundle | PASS | local compiled edge OPEN | axiom OPEN | wrapper语义为 adapter-only；supplier semantic OPEN | `ACCEPTED-SOURCE/OPEN` |
| W7 `siegel_eisenstein_simple_pole` | 名称与 final field 暗示 Siegel Eisenstein simple-pole input | actual type `GlobalTheory.Published.UnusedSlot72`, definitionally `True`; body `trivial` | 不使用 `O`，不使用另存的 substantive `SiegelEisensteinSimplePole` | none; degenerate `True` model | 安装到 final field `siegelEisensteinSimplePole`，下游 doubling adapter只收到该 unused slot | PASS，explicit witness | compiled local field edge OPEN | axiom OPEN | intended/actual proposition 和 model class 不同 | `MISMATCH: name/type/model` |

W2/W4 不能被描述为“错误定理”或“vacuous conclusion”：它们的输出由最后一个实质
输入提供。准确结论是签名比 body 实际需要的更强，前置 assumptions 不应获得 proof
credit。W5/W6 也不投影 `O`，但各有内部 substantive supplier；应标 `adapter-only`，
不能与 W7 的 `True/trivial` 混为一类。

## 3. 明确 mismatch witnesses

### M1 name/type/model mismatch

```text
advertised/final field name : siegelEisensteinSimplePole
wrapper name                : siegel_eisenstein_simple_pole
actual type                 : GlobalTheory.Published.UnusedSlot72
normalized model            : True
body                        : trivial
separate substantive type   : GlobalTheory.Published.SiegelEisensteinSimplePole
```

这是 source-confirmed mismatch。它不自动推出 RH theorem false；它说明该 final slot 不得
获得 substantive simple-pole proof credit，且 downstream 语义必须按 `UnusedSlot72=True`
审计。

### M2 ignored-premise/model-credit mismatch

```text
field_of_starFull_alt _ _ _ H = pairU_of_star_alt H
carU_of_finite_gl_recT _ _ h = h
```

LLC/converse/exhaustion 和 finite-GL/LLC assumptions 在这两个 adapter body 中均未被使用。
如果这些 assumptions 在别处有活动 consumer，应在别的 ledger row 记账；不能把它们的
数学贡献归给 W2/W4。

## 4. 深 published leaves 的 OPEN frontier

以下条目位于活动 R3 bundle 的传递闭包，但本 A7 批次没有把深数学语义升级为 closed：

| frontier | intended family | actual source status | normalization obligations | 四证据状态 |
|---|---|---|---|---|
| D1 `LitLoc` | local existence/converse、depth-zero、multisegments、cosocles、geometric lemma、BZ finiteness | wrapper 到 named internal suppliers 已定位 | `algNorm`、place、WD/LLC correspondence、above/away-l 分支 | source partial；compiled OPEN；axiom OPEN；semantic OPEN |
| D2 `LitAut` | Clozel purity/cohomology、Gelfand--Kazhdan、polarized-pair、Caraiani local-global | direct row consumers和若干 suppliers 已定位 | cusp object、twist/purity shift、field/place/local component | source partial；compiled OPEN；axiom OPEN；semantic OPEN |
| D3 analytic/theta | Siegel--Weil、doubling、theta matching、covolume、Green regularity | W5/W6 等内部 supplier names 已定位 | Haar/Petersson measure、unitary model、window scale | source mixed；compiled OPEN；axiom OPEN；semantic OPEN |

“内部 supplier name 已定位”不等于 published proposition 的 intended mathematical
semantics 已验证。升级必须给 exact statement、hypothesis-use、normalization square、活动
consumer、compiled node 和 axiom slice。

## 5. 四证据列的验收规则

```text
PublishedInputSemanticCertificate
  fieldOrWrapper
  intendedProposition
  actualNormalizedType
  modelClass
  assumptionsUsed
  assumptionsIgnored
  normalizationKey
  activeConsequence
  sourceBody
  compiledNode
  axiomSlice
  semanticVerdict
```

- `sourceBody` PASS 不升级 `compiledNode`；
- compiled theorem 可核验不升级 intended/actual semantic equality；
- clean axiom scan 不处理 ignored premise 或 degenerate model；
- 只有 actual consumer consequence 可决定 proof credit；
- mismatch 不得被 wrapper 名称、相同 rank 或 record constructor 掩盖。

## 6. 结论边界

本批关闭了三字段的直接 source projection 问题，并精确区分：direct projection、thin
adapter、adapter-only substantive supplier、name/type/model mismatch。它没有关闭 D1--D3
深 published leaves，也没有完成 A7 全量 census。

`r3_active_projection_source_audit=true`，`deep_published_semantics=false`，
`compiled_axiom_join=false`，`mathematical_completion_claim=NONE`。

