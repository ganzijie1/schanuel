# RH 方法论深度第二遍：33 个未类型化单元的证据审计

日期：2026-11-26

## 0. 审计目标与判定口径

本轮只处理 `computations/rh_methodology_depth_audit.py` 在第二遍开始时报告的 33 个 `untyped` 单元。`untyped` 的含义是 registry 单元已有较长说明，但没有明确呈现该列应有的资产类型；它不等于命题错误，也不等于数学义务已经闭合。

每项按三层证据核对：

1. 对应 seven-asset package 的同类资产章节；
2. `RH-METHODOLOGY-ASSET-REGISTRY.md` 原单元中的对象、接口或开放义务；
3. 可用时，再对照专项 reconciliation、deep audit 或 Lean/source 审计。

只有同时能指出具体对象/接口、机制及边界时，才把**方法类型证据**记为 `closed`。registry 原有的 `partial/open` 数学状态保持不变。没有因为检查器的 cue 列表而添加无来源术语。

## 1. 逐项审计

表中“判定”只针对原 `untyped` 问题；“仍 open”记录该单元所在数学资产尚未闭合的部分。

### 1.1 V1 内核、陈述与导出验证

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D01 | budget_flow | `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md` §4 给出 1,478,243 常量、约 116M edges、链长 462，并把 jobs/peak memory/disk/time/output 分成 resource ledger；§5 定义 `ResourceFailureCertificate` | closed：回填为“资源预算账本”，OOM 只进入资源失败证书 | 缺失 128.6MB edge table；本机完整构建未复现 |
| D02 | scope_boundary | 同文件 §7 明确 kernel 只证明 recorded environment 中 term:type 和 statement identity，不证明中间模型、active-use、正规化或方法成熟 | closed：边界已有明确正反两面 | semantic ledger 和方法论集成仍开放 |

### 1.2 I1 单侧 Landau/极点隔离

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D03 | normalization | `RH-I1-SEVEN-ASSET-PACKAGE.md` §3 固定 `Gm F=Lambda.Gm`、`ZeroFree` transport、`U=log Y`、symmetrized Phi、共轭零点和 `VWin/VWinAt` 区分；`RH-I1-CONCRETE-POLEDATA-WINDOWHYPU-RECONCILIATION.md` 对具体接口复核 | closed：是对象正规化账本，不只是等式列表 | 独立 `VWin` 构造不由 I1 提供 |
| D04 | scope_boundary | I1 包 §7 分离 kernel concentration 等可迁移骨架与 positive-weight Dirichlet/simple-pole/full-window 专用输入 | closed：补入 multiple pole、signed weight、average-window 需要新接口的限制 | compiled edge/axiom 和端到端窗口供应者开放 |

### 1.3 I2 有限 Fourier 平衡

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D05 | normalization | `RH-I2-SEVEN-ASSET-PACKAGE.md` §3 给出 `G/PhiSet/chC/partner/ASK/MAIN/De` 字典、共轭 Fourier convention、`1/card(PhiSet)` 和 partner multiplicity one；`RH-I2-METHODOLOGY-RECONCILIATION.md` 对账 | closed：具体对象、系数和局部分支足够 | compiled transitive slice 与 call-site composition 开放 |
| D06 | scope_boundary | I2 包 §7 给出可迁移链 `orthogonality -> classification -> sparse support -> endpoint transport`，并要求新应用重建 host facts、bad local type 和 endpoint vanishing | closed：通用核和专用 host 已明确分离 | 算术 host 与下游 analytic consumer 仍需实例化 |

### 1.4 I3 上同调/局部条件消失

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D07 | scope_boundary | `RH-I3-SEVEN-ASSET-PACKAGE.md` §7 指出 mapping-cone/framed Euler ledger 可迁移，rank-three weights、Gaussian/CM host 和六个 arithmetic suppliers 专用；`RH-LEAN-I3-COHOMOLOGY.md` 给出形式化边界 | closed：还明确说明不推出 rigidity/unique lift/absolute Selmer vanishing | compiled/axiom closure 与 generic leaves 开放 |

### 1.5 I4 同时辅助素数选择

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D08 | normalization | `RH-I4-SEVEN-ASSET-PACKAGE.md` §3 将 `chi/N/pK/Kstar/r1/r2` 绑定到同一 `Host h.chi=chi`，并证明坏乘积经 discriminant identity 对齐 | closed：是 host 前后对象运输图 | compiled edge/axiom closure 开放 |
| D09 | scope_boundary | 同文件 §7 将 pre-host two-prime pattern 与 `Kstar/hostIndex/PChar/Kato` 等实例专用部分分开，要求迁移时重建 bad factorization 和 host admission | closed：迁移前置条件明确 | 外部分布供应者与目标消费仍需核验 |

### 1.6 II1 迭代 theta lift 强整除

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D10 | scope_boundary | `RH-II1-SEVEN-ASSET-PACKAGE.md` §7 列出 generic compiler 所需 Dedekind ring、finite shift support、full lattice、pairing/metric ties，并把 theta/CM/Weyl/eta-Weber 留给 `adm2`；`RH-II1-WHOLE-METHODOLOGY-AUDIT.md` 对账 | closed：边界由输入类型和 owner 同时界定 | outer tower 的 common normalization、length 与 no-repeat charge 开放 |

### 1.7 II2 平均 Bost 斜率与 frame defect

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D11 | reusable_interface | `RH-II2-SEVEN-ASSET-PACKAGE.md` §5 定义 `PairedQuotientCovolume`、`AffineTraceDualPolygon`、`FiniteHNExtremizer`、`ThresholdCorankLayerCake` 与 `II2SameObjectBridge`；前四项 source-grounded，最后一项明确开放 | closed：接口名、字段和证据等级均具体 | `II2SameObjectBridge` 未实例化 |
| D12 | scope_boundary | 同文件 §7 及 `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md` 分离 saturation/HN averaging 骨架与 theta-period、totally-complex、relative-trace providers | closed：迁移条件要求先交付 same-object equality/isometry | II1 finite-place 与 II4 frame 尚未证明为同一 determinant line |

### 1.8 II3 阿基米德高度预算

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D13 | budget_flow | `RH-II3-SEVEN-ASSET-PACKAGE.md` §4 的表格给出 internal chain、terminal pairing、covolume、distinguished place、metric frame、exact mean、main cancellation、residual error、final scale 九个唯一收费点；`RH-II3-ARCHIMEDEAN-BUDGET-METHODOLOGY.md` 深挖 | closed：回填的是可核对的 charge ownership，不是“预算”标签 | 21 条件的 supplier/quantifier/object/consumer ledger 未全 source-reconcile |
| D14 | scope_boundary | II3 包 §7 分离 coupled-chain/merge-before-optimize/mean-preserving/cancellation-first 与 theta-period、totally-complex、LinkS 专用正规化 | closed：迁移骨架和替代供应者要求明确 | II1/II2/II4 same-object bridge 开放 |

### 1.9 Jacquet--Shalika/自守刚性

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D15 | scope_boundary | `RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md` §7 分离 common witness、rank branch、power-sum matching 与 adelic GLn/generic Whittaker/SMO/Galois exclusion，并排除 non-generic/residual spectrum 的直接外推 | closed：范围和替代供应者义务具体 | 目录外 published inputs、SmoothVector 41/42 与 compiled closure 开放 |

### 1.10 III1 Selmer--obstruction 计数

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D16 | failure_certificate | `RH-III1-SEVEN-ASSET-PACKAGE.md` §6 列出 11 类拒绝条件，包括未实现 square-zero lift、丢 framing/gauge、三分支混并、双预算和量词倒置；`RH-III1-UNIFORM-SELMER-METHODOLOGY.md` 支持 | closed：失败对象和触发条件可复查 | PT/Euler supplier 与 compiled closure 开放 |
| D17 | scope_boundary | III1 包 §7 分离 framed cone/constructive obstruction/finite defect/single cotangent 与 rank-three lift、trace separator、CM host、`+1` shift | closed：通用骨架和实例专用部件明确 | 深层统一供应者开放 |

### 1.11 II4 relative trace/frame

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D18 | causal_chain | `RH-II4-SEVEN-ASSET-PACKAGE.md` §2 将 `QUAL-FINITE` 路径与 main/loop/off-diagonal/density/energy 多供应者在 `linkS_concl -> LinkS_at -> LinkS` 汇合明确分开 | closed：不再把 record constructor 当单一 proof source | finite-index transitive closure 和深层 provider 开放 |
| D19 | budget_flow | 同文件 §4 及 `RH-II4-QUANT-RATE-PROVIDER-RECONCILIATION.md` 区分 fixed-object finiteness 与 `eta0/eta1/sqrt(e0)` family rate | closed：预算类型、阈值和 active consumer 已写明 | QUANT-RATE 深层叶和 active binding 开放 |
| D20 | scope_boundary | II4 包 §7 与 `RH-II4-DEEP-BUDGET-METHODOLOGY.md` 分离 provider typing 等骨架和 unitary/Bessel/Siegel--Weil、exact LinkS scale | closed：可迁移条件具体 | family-uniform 常数、compiled/axiom closure 开放 |

### 1.12 III2 geometry/covolume tower

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D21 | normalization | `RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md` §2 用 `FamilyIndex` 绑定 `Y.U`、degree/height、`latOn/normOn`、Gram/bad-rank 和尺度 convention；`RH-III2-DEEP-SUPPLIER-AUDIT.md` 补充供应者边界 | closed：同 cover 对象一致性有明确账本 | cross-cover common saturated determinant line 开放 |
| D22 | scope_boundary | III2 包 §6 明确只覆盖 finite well-founded cover、common determinant line 和 joint energy；排除 arbitrary tower、metric family、unsaturated quotient 和 infinite branching | closed：正范围和排除范围均明确 | `ChainCompositionCertificate`、`m(X)` 与 L3 amortization 开放 |

### 1.13 III3 Galois/local input fidelity

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D23 | failure_certificate | `RH-III3-SEVEN-ASSET-PACKAGE.md` §6 列出 12 类失败：algNorm、place、spherical/Iwahori、wdOf/wdAt、mono0、power traces/density 等；`RH-LEAN-III3-GALOIS-DESCENT.md` 给出形式化边界 | closed：每个失败对应具体对象/分支 | LitLoc/LitAut published fields 和 compiled closure 开放 |
| D24 | scope_boundary | III3 包 §7 分离 all-power-trace recovery/keyed transport 与 LLC/CM/p-adic Hodge/Breuil--Kisin/Row schema | closed：不能用“改名”代替供应者的边界明确 | 外部文献逐字段数学忠实性开放 |

### 1.14 饱和 determinant line/平均斜率

| ID | registry 单元 | 资产包/深挖证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D25 | normalization | `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md` §3 要求同一 rational subspace、saturated lattice、based line、archimedean metric 与 affine shift `c_K`；并要求 III2 cover 共用同一 line | closed：对象身份及允许的 norm-preserving transport 明确 | cross-cover line 尚未闭合 |
| D26 | failure_certificate | 同文件 §6 把 nonprimitive image、unsaturated quotient、finite/Gram basis mismatch、missing shift、quantifier inversion、metric drift、per-layer charging 定义为未支付成本证书 | closed：失败证书不是泛称，能定位成本 | once-paid tower composition 开放 |
| D27 | scope_boundary | 同文件 §7 分离 saturation/affine dual/HN/joint energy 与 CM/theta/Hodge/relative-trace providers；T2/T4 还要求同一 integral quotient、metric 和 filtration | closed：迁移门槛具体 | T2--T4 metrized same-object identification 开放 |

### 1.15 B 共享基础

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D28 | scope_boundary | `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md` §7 分离 evidence/object-key/active-use/charge certificate 与 field/DVR/character/measure/rigidity 叶，并明确 shared API 不推出同一语义对象 | closed：共享层能做什么和不能做什么均具体 | 全承重叶 census、版本锁定 compiled/axiom closure 开放 |

### 1.16 corpus-wide 规格忠实性

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D29 | budget_flow | `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md` §4 要求每 row 登记 declaration/supplier/consumer/hidden transport/model/evidence/permission，cost 和 proof credit 跟随 substantive supplier | closed：是 provenance/credit 预算流，而非数字常数预算 | 全 corpus ledger 开放 |
| D30 | failure_certificate | 同文件 §6 列出 10 个不可推论，包括 unused binder、True field、thin theorem、clean scan、S4 compilation 和 sample-to-corpus 外推 | closed：scanner 误判有明确反例模式 | remaining whole-record/typeclass/adapters 未普查 |
| D31 | scope_boundary | 同文件 §7 说明 triangle/evidence/permission 可迁移，但 unfolding/coercion/typeclass/higher-order 是 Lean 专用 hidden channels | closed：静态 projection 搜索的不完备性明确 | focused elaboration 与 transitive hidden-channel audit 开放 |

### 1.17 端到端 RH 组装

| ID | registry 单元 | 资产包证据 | 判定 | 仍 open |
|---|---|---|---|---|
| D32 | failure_certificate | `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` §6 定义 import reachability、compiled descendant、object drift、quantifier inversion、duplicate charge、determinant drift、circular route、semantic adapter 八类证书 | closed：失败类型与触发条件具体 | 全分支 regression 尚未闭合 |
| D33 | scope_boundary | 同文件 §7 分离 window contradiction/provider budgets/evidence discipline 与 Dirichlet/CM/theta/Selmer/JS/trace providers，并要求 Schanuel 自备 nonzero evaluation、product-formula object、height contradiction | closed：迁移边界具体且未声称输入自动迁移 | 全局 same-object、全预算和外部 dependency reconciliation 开放 |

## 2. Registry 更新原则

本轮对 `RH-METHODOLOGY-ASSET-REGISTRY.md` 的修改遵守：

- 不修改 33 个单元原有的 `closed/partial/open` 状态；
- 不把 source evidence 改写为 compiled/axiom evidence；
- 不把“可迁移骨架”改写为 RH 专用供应者已迁移；
- 对 partial 单元同时写出已经有证据的资产和仍缺的桥；
- 对 scope 单元同时记录正适用范围和禁止外推范围；
- 对 failure 单元记录具体失败对象和未支付成本，而非只加“失败证书”四字。

## 3. 第二遍结果

审计前：

```text
substantive_asset_cells=126/126
methodology_typed_cells=93/126
untyped=33
whole_methodology=OPEN
```

回填并复跑后：

```text
substantive_asset_cells=126/126
methodology_typed_cells=126/126
shallow_or_placeholder_cells=0
depth_schema=PASS
whole_methodology=DEPTH_COMPLETE
completion_claim=NONE
```

这里的 `DEPTH_COMPLETE` 只表示 seven-field registry 的内容已按列类型化。它不覆盖发现路径、逐 Lean 声明、外部 published supplier、compiled/axiom closure、cross-cover same-object bridge、once-paid tower composition 或端到端 RH 装配。因此整个 RH 方法论整理仍是开放状态，且本文不宣称 RH 已证明。

## 4. 仍开放的承重簇

33 个“类型缺口”已经闭合，但以下数学/集成缺口没有被本轮改变：

1. **同对象桥**：II1 finite-place lattice、II2 determinant line、II4 frame metric、III2 cross-cover line 尚未统一为一张可验证证书。
2. **定量供应者**：II4 的 QUANT-RATE family leaves、II3 的 21 条件和若干 published analytic constants 未全绑定 active consumer。
3. **塔式一次收费**：III2 的 chain composition、`m(X)`/L3 amortization 和 determinant tower once-paid identity 仍开放。
4. **形式化闭包**：多个分支仍只有 source route 或 direct-node membership，缺 transitive compiled edge/axiom slice。
5. **语义忠实性**：corpus-wide whole-record、typeclass、coercion、higher-order hidden channel 未全 census。
6. **发现路径**：七项资产包的机制已有，但逐分支“旧路线为何失败、哪次实验/反例发现新机制”仍需独立回填。
7. **端到端装配**：全局 object key、quantifier registry、charge ledger 和 external dependency reconciliation 仍未闭合。

因此下一轮应优先攻克这些承重簇，而不是继续增加同义摘要或仅追求检查器输出。
