# RH/GRH 全证明方法论资产登记表

日期：2026-11-25

## 1. 用途与完成标准

本表登记的是整个证明过程产生的方法论资产，而不是顶层结论或关键引理清单。每项资产必须同时回答：

1. 它在全证明中消除什么障碍，输入和输出是什么；
2. 真正承重的机制是什么；
3. 沉淀出什么可复用范式、接口、证书或计算工具；
4. 哪些假设不可删除，哪些自然替代路线已经失败。

状态分四轴：`C` 为结论核验，`M` 为机制理解，`T` 为迁移资产，`I` 为全局集成。`closed` 只允许在四轴都闭合时使用；单个 proof term 已核验不等于方法论整理完成。

四类正交迁移视图见 `RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md`。该视图按“新思路/
新范式/新框架/新工具”重排本表资产，并逐项给出原 RH 环节、抽象模板、适用条件、
失败模式、Schanuel 可测试预测和证据状态；工具箱编号到本表分支及 whole-gap 层的
映射见该文件第 6 节。本表仍是全量事实与状态的唯一主登记表。

这里的登记单位不是“定理结论”，而是一个可复查、可迁移的**七项方法论资产包**。每条证明主干必须同时交付：

1. **因果主链**：从输入异常到输出矛盾的承重引理顺序，以及每一步为何必要；
2. **正规化账本**：对象、测度、格、导数、局部因子、度量与参数在跨模块运输时如何保持同一含义；
3. **预算与常数流**：维数、秩、亏格、导数阶、有限处赋值、阿基米德范数和阈值分别由谁供应，在哪里且只在哪里计费；
4. **可复用接口**：能脱离 RH 专用名词陈述的输入/输出契约、证书格式、算法或检查器；
5. **失败证书**：已被精确反例、秩计算、符号障碍、共同核或资源实验排除的自然路线；
6. **适用边界**：通用机制与依赖 CM、theta、Hecke、Selmer、自守表示或特定局部模型的专用能量来源之间的界线；
7. **形式化与计算工具**：compiled slice、declaration--consumer--supplier 三角、有限证书生成器、数值/符号扫描器、低内存复现方案及其证据等级。

七项中任何一项缺失，该分支都只能登记为部分完成。尤其，结论轴 `C=closed` 既不推出机制轴、迁移轴或集成轴闭合，也不能被用作“整个 RH 证明成果已整理”的替代表述。

### 1.1 全量方法论整理的附加验收层

这里的“成果”指整个证明过程产生的方法论，而不是某一个结论、某一条
supplier--consumer 链或某个已经闭合的局部接口。七项资产包解决“证明由什么
组成”；在此之外，每个承重分支还必须补齐下面两层，才允许退出方法论未完成
队列。

**发现路径层**必须说明：原来遇到的障碍是什么；为什么旧路线不足；哪个
有限模型、反例、秩计算、渐近式或 proof-term 结构暴露了新机制；候选机制经过
哪些证伪与正规化才成为可用定理。事后把结论包装成一个漂亮抽象，不等于重构
了发现路径。没有源码、实验记录或失败证书支撑时，应明确标为“不可重构”，
不得补写推测性故事。

**四类提炼层**要求把产物正交分为：

1. **新思路**：改变观察对象或矛盾载体，例如把坏方向改看成 determinant-line
   预算，把构造失败改看成刚性或对称性来源；
2. **新范式**：可以反复执行的证明组织，例如先饱和再度量、先局部分型再全局
   平均、先总化所有面再签发同对象证书；
3. **新框架**：能容纳多模块并规定对象、量词、预算和失败回路的组合体系，
   例如 provider-typed budget graph、once-paid determinant tower；
4. **新工具**：可调用或可核验的接口、证书、算法、检查器和低内存复现流程。

四类不能互相冒充：一句启发不是框架，抽象框架不是已核验工具，局部 checker
也不是端到端方法论。每个条目必须写出原 RH 环节、抽象契约、不可删除的假设、
失败模式和对 Schanuel 的可检验预测。Schanuel 实验只充当迁移压力测试，不计入
RH 方法论覆盖率。

### 1.2 2026-11-26 基线审计

当前结构审计确认 18 个七项资产包均具备七类标题和三类证据边界。第二遍已把
原先 `33/126` 个未类型化单元逐项回查到对应资产包的同类章节，并只在有具体
对象、接口、预算或失败证书依据时回填；`rh_methodology_depth_audit.py` 现报告
`126/126` 个单元均具备其字段类型所要求的方法内容。这个结果只闭合七字段的
**报告深度**，不改变矩阵原有 `closed/partial/open` 数学状态，也不证明跨层桥、
深层 published supplier 或 compiled/axiom closure。逐项证据和仍开放理由见
`RH-METHODOLOGY-DEPTH-SECOND-PASS.md`。此外，现有资产包普遍没有显式的
“发现路径”字段，四类提炼主要集中在综合地图而未逐分支回填。

因此当前准确状态仍是：**整个 RH 证明的方法论整理开放**。深度检查器输出的
`DEPTH_COMPLETE` 仅表示本矩阵的七字段不再是无类型摘要，不表示 RH 证明、
端到端装配或全部方法论整理完成。后续退出条件不是
增加文档数量，而是逐分支完成“七项资产 + 发现路径 + 四类提炼”，并通过同一
对象、同一量词、同一常数/高度账本的端到端审计。

六门合取的正式完成口径见 `RH-METHODOLOGY-COMPLETION-CONTRACT.md`。其中把
七项资产之外的发现/证伪路径、四类正交提炼、真实 active consumer、
同对象/同量词/唯一收费以及 source--compiled--semantic--axiom 证据分别设为
独立门；任何单一结论、局部 proof term 或结构 checker 均不能单独升级整包状态。

## 2. 机制依赖图

全证明不是线性地调用若干大定理，而是把同一个“异常/缺陷数据包”在不同数学语言间反复运输：

```text
零点异常
  -> 单侧窗口与极点主项
  -> 有限 Fourier 误差角色包
  -> Galois/变形局部条件与 Selmer 障碍
  -> 自守表示、theta/base-change 与谱选择
  -> Rankin--Selberg / relative trace 的能量和 frame defect
  -> 几何 period、消失阶与有限处整除
  -> 饱和 determinant line、余体积与平均斜率
  -> 乘积公式中的不可兼容上下界
  -> 排除最初零点异常。
```

其中有三条反馈支路，不能压成单向黑箱：

- 构造失败会返回“自扭曲/额外 endomorphism/低缺陷”等对称性，再由分类和不可约性排除；
- 局部条件失败会返回 obstruction class，经 framing 和平方零加厚变成可构造反证；
- 几何迭代中的坏方向不会逐个消灭，而是返回共同 determinant line，在全过滤上按秩比例摊销。

因此全局集成轴要求同一个对象在角色、上同调、谱、几何和格五种表示间正规化一致。局部模块各自成立但对象标识、测度、格或度量不一致，仍不能形成端到端证明。

### 2.1 三类产物严格分层

**新思路**改变的是观察对象：把误差看成有 Fourier 支撑的结构对象；把失败看成对称性来源；把少数坏方向看成可按秩稀释的预算；把有限处整除与无限处 Gram 损失看成同一 determinant-line 度数。

**新范式**给出可重复的证明组织：单侧窗口；局部分型后平均；framing 后计数；构造或自扭曲二分；能量先于逐点上界；饱和商优先；有限良基上的一次预算摊销；内核正确与规格忠实的双账本。

**新工具**必须有可调用或可核验形态：sparse Fourier selector、六项映射锥账本、共同卷积见证、last-row cutoff、frame/Gram defect certificate、Smith/exterior 双证书、compiled constant slice、hypothesis-use ledger、有限计算证书和低内存复现配置。

三者之间的验收顺序是：思路必须被写成有输入输出和失败条件的范式；范式必须至少产生一个可复核工具或接口；工具必须在全局依赖图中实际消除一个承重缺口。否则只能标为启发，不能标为成熟方法论。

### 2.2 七项资产覆盖矩阵

这里的 `closed` 只表示该字段在当前审计深度上有明确证据，不表示整行或整个证明完成；`partial` 表示已有主干但仍有承重叶、量词或集成缺口；`open` 表示尚未形成可验收资产。

| RH 主干 | 因果主链 | 正规化 | 预算/常数流 | 可复用接口 | 失败证书 | 适用边界 | 形式化/计算工具 |
|---|---|---|---|---|---|---|---|
| V1 内核、陈述与导出验证 | closed：source commit/hash -> pinned Lean/Mathlib -> 175187-module external build -> 五 statement/axiom -> reference + 四独立 checker -> byte-identical export | closed：source hash、toolchain/manifest、五 FQN/normalized statements、61.57GB export 与 `Main.olean` hash 已分型；本机输出缺失已明记 | closed：资源预算账本把 1478243 常量、约 116M edges、链长 462 与 build jobs/peak-memory/disk/time/output-exists 分离；OOM 只进入 `ResourceFailureCertificate`，不作数学反例 | closed：source、export identity、axiom closure、multi-kernel replay、resource failure、kernel-semantic separation 六接口 | closed：仅编译/no-sorry/no-axiom/import closure/单 checker/跨版本拼接/OOM 误判/kernel 即语义忠实等失败证书 | closed：适用边界为同环境下 term:type 与 statement/axiom/export 身份；只证明工件身份，不证明中间模型、正规化、active-use、预算和方法论成熟 | partial：外部 V1 闭合且本地 hash checker 形成；本机完整构建复现、缺失 128.6MB edge table 与逐机制 semantic ledger 开放 |
| I1 单侧 Landau/极点隔离 | closed：16-module/44-declaration 内核机制与 `level_family -> formB -> zeroFree_of_rpow_window -> lemmaL -> landau_window -> zeroFreeOn` source 因果链已对账 | closed：对象正规化账本固定 `Gm F=Λ.Gm`、`ZeroFree F↔Λ.ZeroFreeAbove`、`U=log Y`、正权 symmetrized Phi/共轭零点集；I1 输出对象与 `VWinAt` 已区分 | partial：核集中、双尾、`abs(g)+g<=2R`、增长 `sum a_i C_i`、窗口 `C=1,delta=la-1` 与 `c,d,e,M,eta` 唯一收费已分账；compiled constant slice 开放 | closed：PoleData、SparseFullWindowMajorant、UniqueNearestPole、LandauBudget、ConcreteWindowTransport 五接口 | closed：等距多极点/复主部相消、real/nonreal 分支误用、孤立好点、非正权、同名/import 假边及把 formB 当 VWin 的失败证书 | partial：适用边界中，核集中/避有限坏参数/严格 base gap 可推广；有限正权 Dirichlet、simple pole、完整窗口限于当前供应者，平均窗口或多重极点要求新接口 | partial：内部 source audit、concrete 11-file checker 与聚合 12-file checker 闭合；compiled edge/axiom/minimal-import 及到独立 `VWin` 构造的端到端 slice 开放 |
| I2 有限 Fourier 平衡 | closed：`HostFactsS -> cardI/ounram/lunram/lsplit/ld -> askExp -> ch_balance -> CharacterBalanceMoves.core -> ch_core` 真实 source proof-body 链已定位；`ch_top` 为独立 gap supplier | closed：对象正规化账本固定 `G/PhiSet/chC/partner/ASK/MAIN/De`、共轭 Fourier convention、`1/card(PhiSet)` 与 inert/ramified 两支 | closed：5 类 factor-two 来源、floor cutoff、`x>=3`/CostWindows 与 `A1,s,e,max3,maxx1x2` 常数流已逐项分离 | closed：有限角色稀疏 selector、partner involution、精确截断与 host-adapter 迁移接口已给出 | closed：角色支撑泄漏、partner 非双射、阈值越界、两类 2 混同、host/consumer 误接等失败证书已给出 | partial：适用边界中有限 Fourier 核可推广；算术 host facts、ramified local data 与下游 analytic consumer 要求目标问题重新实例化 | partial：20 个直接 compiled candidate 的 membership 已确认；传递 edge/axiom slice 与最终 family call-site composition 尚未取得；import closure 明确不作活动 proof slice |
| I3 上同调/局部条件消失 | closed：六供应商经 `hN.coh.{lf,lt,le,gf,ge,pt} -> countV_of_finiteness_duality_euler_host -> hostFrame_count -> hc_count -> selmerComplex_finite_and_euler_characteristic` 的真实主链已定位 | closed：`gbar/gloc/ZL/Selmer/Ob`、系数指数、对偶 twist、place set 与 framed relative `H2` 已正规化 | closed：`dim Selmer-dim Ob` 六项 Euler 预算、tame/exceptional 分支及 `{-1:-1,1:1,2:1}` defect 表已分账 | closed：`LocalConditionSubcomplex/FramedObstructionPair/SixTermConeCertificate/DefectTable` 四接口已给出 | closed：supplier 缺失、PT 非满射、错置 `ZL`、裸 `H2`、frame/指数漂移及 import-only 等失败证书已给出 | partial：适用边界中 mapping-cone bulk cancellation 可推广；rank-three weight 表、Gaussian/CM host 与局部正规形仅适用于当前算术实例，且不推出绝对 Selmer 消失 | partial：六 supplier 在声明 source interface 闭合；compiled edge/axiom closure 与 generic 基础叶 all-declaration 审计尚未取得；import closure 不作 proof slice |
| I4 同时辅助素数选择 | closed：`PropGK -> U3.corGK -> U3.countI -> Z.Kato.caseI -> VwinOfLeaves.countI -> sumOut/pointHV/vwin` 活动路线及旧 `CorG -> HV.countI` 非活动分支已分离 | closed：对象正规化图固定 `chi/N/pK/Kstar/r1/r2` 与同一 `Host h.chi=chi`，并把后置 `H/orb/GD/Vn` consumer 与选择对象分开 | closed：`∀chi, ∃C r1 r2, ∀host` 量词顺序、共同基阈值 `30*N*pK+1`、`r2>=r1+1`、四个 host 上界及双对数成本已分账 | closed：`SimultaneousAuxPrimeSelector + HostAdmission` pre-host 接口已给出 | closed：分别存在、host 后选择、判别式漏因子、旧路线混用和 `UnusedSlot33.SecondMomentBadEventsBound` 误接等失败证书已给出 | partial：适用边界中 pre-host 双素数模式可推广；`Kstar/hostIndex/PChar/Kato`、坏乘积与 host-admission 证书限于当前实例，迁移时要求重建 | partial：活动 source 路线已核；compiled edge/axiom closure 尚未取得，源码定位不作 compiled 证据 |
| II1 迭代 theta lift 强整除 | closed：`adm2 -> perToVal2F/span -> val2AllAtRF -> divClausesR_of -> wordFacts -> linkDIVt` active source route 达 S3；theta supplier 不重复记账 | closed：`perCol/Pt/Nu -> shiftZ/shiftIdeal/shiftLat -> col.B/dualLat RR -> Bk/cc` 及 metric ties 已逐对象核对 | closed：floor defect、精确 `shiftMu`、双 `28`、`Q`、`50*C0+10`、`60*ce`、`Cabs*eps` 和 common threshold 已分 provider/唯一收费；outer-tower 摊销另开放 | closed：generator valuation、finite divisor shift、valuation-to-dual、exact-mean majorant、coordinate-to-word、provider-typed budget 六接口 | closed：dead `annColength`、constructor-only、unused descent、zero pairing、finite support、local/global、word/tower 与 S3/S4 误称失败证书 | partial：适用边界要求 Dedekind 整数环、有限 shift support、正秩 full lattice 和 tied metric frame；`adm2` 的 theta/CM/type-level/Weyl/eta-Weber 输入仅限当前供应者，outer tower 还要求共同正规化与 no-repeat charge | partial：固定 6 文件 checker 与 S1--S3 consumer audit 闭合；deep suppliers、S4 compiled/all-declaration 与 outer-tower common normalization 开放 |
| II2 平均 Bost 斜率与 frame defect | closed：`untwisted_choice -> second_step_refined_weak/lemmaRb -> divisor_bounds_chain_weak -> divisor_bounds_sum -> slope_bounds` 与 dual/HN/layer-cake source 链 | partial：trace dual/different/discriminant/complex-place/orthogonal quotient metric 已正规化；II1 shiftLat 与 II4 frame 的 same-object bridge 开放 | partial：finite index、paired Gram、affine field shift、frame defect 四收费点及 HN threshold/corank/layer-cake 单 energy 已分账；端到端唯一收费开放 | closed：可复用接口证书为 `PairedQuotientCovolume`、`AffineTraceDualPolygon`、`FiniteHNExtremizer`、`ThresholdCorankLayerCake`；前四项有 source 依据，`II2SameObjectBridge` 待实例化 | closed：非原始/非饱和、trace/Euclidean dual 混同、双 place/双 basis、逐 HN 重收费、伪 isometry、II1/II4 名称拼接及横向重复记账失败证书 | partial：适用边界中 saturation-first quotient、affine dual 与 HN layer-cake 可推广；theta-period、totally-complex/product-formula、relative-trace energy 要求专用供应者，组合前要求 same-object bridge | partial：固定 9 文件 checker 与 69-file HN source closure 已有；shared-foundation compiled/axiom 及 II1/II4 same-object consumer closure 开放 |
| II3 阿基米德高度预算 | closed：`KerSide + LastSide -> exists_htNums_of_kerSide_lastSide -> rowsBody_colFace/rowsBody_of_framed -> height_chain_atR -> HtNums.le_hu -> height_bound_at_set -> exists_cu -> wordFacts` 活动 source consumer 图及共同阈值已固定 | partial：同一 metric frame、first-column isometry、embedding/place factor two、exact-log-mean common correction 已入账；II1/II2/II4 same-object bridge 开放 | partial：预算流以 internal chain、terminal pairing、covolume、distinguished place、metric frame、exact mean、main-term cancellation、residual errors 和 final rescale 九个唯一 charging point 分账；21 条件的 supplier/quantifier/object/consumer 深层 ledger 开放 | closed：CommonThresholdHtNums、MetricFrameTransport、EmbeddingPlaceMean、MeanPreservingMajorant、DistinguishedPlaceTail、CancellationFirstErrorLedger 接口 | closed：未消费 `third_descent_inequality`、独立逐 place 修正、先绝对值后消去、重复 determinant/terminal 收费及 `FrameNumberBoundFamily`/`Compl3`/`LinkS` 伪同名拼接失败证书 | partial：适用边界中 coupled-chain、merge-before-optimize、mean-preserving majorant 与 cancellation-first 可推广；theta-period、totally-complex 和 relative-trace 正规化要求外部替代供应者 | partial：固定 9 文件低内存 checker；21 条件、theta pairing、共同修正到最终 consumer、shared-foundation compiled/axiom closure 开放 |
| Jacquet--Shalika/自守刚性 | partial：67-file `kernel branches -> rspole_of -> rsPole_of_inputs -> rsPole -> rigid` 与 `cycC_of_fin_js` consumer 已定位；目录外 published supplier proof bodies 仍开放 | closed：共同 field/rank/Satake bad set、unitary twist、Haar/withDensity、centre band、additive character 与 Whittaker frame 已正规化 | partial：strict/equal-rank kernel growth、pole/orthogonality、Landau--Euler matching 三类预算已分账；目录外常数传递闭包开放 | closed：`NormalizedAutomorphicPair/CommonKernelWitness/RankinSelbergPoleCertificate/FinitePowerSumRigidity/BaseChangeAlternative` 接口已给出 | closed：无共同匹配的分析矛盾、strict/equal-rank 分支和 base-change failure 的 self-twist 分支已分型；measure/kernel/normalization/67-file 外推失败证书已给出 | partial：适用边界中 common-witness、strict/equal-rank 分支和 finite power-sum matching 可推广；adelic `GL_n`、generic Whittaker、JS bound、SMO 与 Galois self-twist exclusion 要求专用供应者，non-generic/residual spectrum 不在当前范围 | partial：67-file source slice checker 闭合；目录外 published inputs、SmoothVector 41/42 对账及 compiled edge/axiom closure 尚未取得 |
| III1 Selmer--obstruction 计数 | closed：`F.Count -> exists_relations -> Abs.coord_count -> abstract_count -> CountV` 源码因果链 | closed：framed Selmer/Ob、marked universal deformation、minimal weighted presentation 与 orbit quotient | closed：bulk cancellation、fixed defect、single cotangent budget、`C_host+1` | closed：`FramedDefectCertificate`、`ConstructiveRelationBound`、`OneCotangentBudget`、`FamilyUniformExponent` 四接口连接 Euler 差、可实现关系、共同见证与外层统一幂 | closed：失败证书覆盖 square-zero lift 未实现、framing/gauge 丢失、三类 local lift 混并、双 cotangent 预算、host 后选 exponent 与量词倒置 | partial：适用边界中 framed mapping-cone、functional-to-square-zero contradiction 与 finite defect profile 可推广；rank-three local lift、trace separator、Gaussian CM 与 `+1` exponent shift 限于当前实例 | partial：低内存审计已闭合；PT/Euler suppliers、compiled closure 与 axiom slice 尚未取得 |
| theta/base-change/induction | partial：`quadBC2 -> lift/self-twist -> upQuadI`、`upSolI/awUp` 强归纳及 `E/M -> IndAutLP` consumer 链已定位；published/compiled closure 开放 | partial：`TowerState` 登记 field/form/restriction/attachment/weights/character/bad-set/local support/normalization/nonzero；全塔逐声明对账开放 | partial：finrank 严格下降、rank、weight、bad-place、twist、window/support 与 nonzero 预算已分账；深层分析常数开放 | closed：`ThetaKernelConstructor` 六证书、`PrimeTowerStep`、`FailureImpliesSymmetry` 接口已提炼 | closed：trivial-orbit nonvanish -> self-twist；zero/cusp/local/tower/character/final-assembly 失败已分型 | closed：rank-two quadratic、prime cyclic/solvable、GLn/CM/local-Hecke 专用边界已列明，不外推一般函子性 | partial：低内存五文件 checker 已形成；published inputs、compiled edge/axiom closure 开放 |
| II4 relative trace/frame | closed：因果主链包含 MajPtC/CountC 到 `OOLintSumC` 的 `QUAL-FINITE` 路径，以及 main、loop、off-diagonal、Euler/density 和 real energy 各自供应后汇入 `linkS_concl -> LinkS_at -> LinkS` 的 provider graph | closed：word/row/frame 与 Haar、Gram-fibre、product-one 正规化 | partial：预算流区分 `QUAL-FINITE` 换序常数与 `QUANT-RATE` 的 `eta0/eta1/sqrt(e0)` family 阈值；后者深层叶与 active binding 开放 | closed：provider/evidence 双类型、frame/测度接口、II2/II3/III2 预算边界 | closed：rank-charge lint 与单一 global majorant 失败证书 | partial：适用边界中 provider typing、one-majorant/many-projections、square-root energy defect 与 unique rank charge 可推广；unitary/Bessel/Siegel--Weil、`Dstar/Dall` 和 exact `LinkS` scale 要求专用供应者 | partial：低内存审计闭合；定量叶、active-family/tower、compiled/axiom 闭包开放 |
| III2 geometry/covolume tower | partial：compactification/proportionality/top-Chern -> degree/share/height/HS -> low bound -> 八条件 `CovolumeBoundOfX` -> actual row-record `L3` consumer 已定位；深层/compiled closure 开放 | partial：对象正规化账本以 `FamilyIndex` 绑定同一 `Y.U`、`vZero/topDeg/dg/rkC/degC/ht`、`latOn/normOn` 与 `binT/lenT/unitE`；单 cover 一致，但 cross-cover common saturated determinant line 开放 | partial：`120`、`2000+Cb+C2`、`10000+2Cp`、`max CD ...`、`C1+C2+1` 及 bad-rank 吸收已分账；actual consumer 将 `covol` 与 `miStar` 分立封装且无 L3 sum，六项 `ChainCompositionCertificate` 字段与 `m(X)` 终端代入仍开放 | closed：`NormalizedGeometryLevel`、`QuantifierFirstCoverEstimate`、`OneBudgetCovolumeAssembler` 与待实例化 `ChainCompositionCertificate` | closed：model/volume/degree/metric/threshold/bad-rank/kernel/stagnation/consumer 聚合失败已分型；逐层统一不推出无损合成，也不得无 consumer 人工乘塔长 | closed：适用边界只覆盖 finite well-founded cover、共同饱和 determinant line 与 joint energy；toroidal/Hodge/Petersson/HS/theta-L3 限于当前供应者，任意 cover tower、非饱和 quotient 或无共同 determinant line 的系统不在范围 | partial：原固定 12 文件供应链 checker 加 F14 固定 12 文件 actual-consumer checker；deep leaves、compiled edge/axiom closure 开放 |
| III3 Galois/local input fidelity | closed：三字段 record -> internal strong row/LLC -> final consumer 与 ClosedPhi/local-global 主图 | closed：global cusp/local component/`algNorm`/`rc`/`wdOf`/`wdAt`/coefficient-place 对象键 | partial：Frobenius power traces、away/above-`l`、spherical/Iwahori 假设账本已核；深层 published 常数/量词传递开放 | closed：published-input、local-object-key、compatibility、source/compiled/axiom 四接口 | closed：失败证书覆盖 raw `sigma`/`rc(algNorm sigma)` 错正规化、place 漂移、spherical/Iwahori 与 away/above-`l` 混用、mono0 后误升级及 source/compiled/published 三层混称 | partial：适用边界中 all-power-trace dense-test、normalization-keyed transport 和 local branch separation 可推广；LLC、CM、p-adic Hodge、Breuil--Kisin 与 `Row0/Row0b` schema 要求替代供应者 | partial：低内存审计与 35-file source 边界闭合；`LitLoc/LitAut` field-by-field、compiled/axiom 闭包开放 |
| 饱和 determinant line/平均斜率 | closed：饱和子模 -> 正交商/primitive exterior -> index/Gram product formula -> HN 阈值/余秩/layer-cake -> cover joint-energy 的跨层因果链已建立 | partial：对象正规化账本要求同一有理子空间、饱和格、based determinant line、同一 archimedean metric 与仿射 shift `c_K`；cross-cover common determinant line 尚未闭合 | partial：finite index、Gram、field shift、frame defect、descent energy、bad-rank 六项唯一收费点已分账；`sqrt(X)` 塔长代入与 once-paid composition 开放 | closed：`SaturatedDeterminantSlopeTower`、Smith/exterior 双证书及 parameter-dependency/rank-charge 接口 | closed：失败证书逐项记录非原始像、未饱和商、finite/Gram 异基、trace-dual shift 丢失、量词倒置、metric drift 与逐层重复收费，并定位未支付的算术成本 | closed：适用边界只允许 saturation-first quotient、affine dual、HN averaging 与 joint energy 骨架迁移；CM place pairing、theta/period 格、Hodge/HS/relative-trace providers 要求替代定理，T2/T4 还要求同一积分商、度量和 filtration | partial：四份 source audit 与低内存 checker 已对齐；chain-indexed identity、compiled dependency/axiom closure 开放 |
| B 标准背景与共享基础库 | partial：四类代表性 active-use 复用图已核；全承重叶 census 开放 | partial：prime/completion、DVR/residue、Haar/self-dual、trace/charpoly 对象键已分账 | partial：finrank/length/ideal norm/Haar scalar 的用途与唯一收费已登记；全常数流开放 | closed：foundation-use、normalization-transport、import-reachability、shared-charge 四接口 | closed：宽 import、错对象键、层级混称、标量丢失、重复收费失败证书 | partial：适用边界中 evidence-layer separation、exact object key、active-use 与 unique-charge certificate 可推广；field/DVR/character/self-dual measure/local correspondence/rigidity 假设仅限各分支，且共享 API 不证明语义对象相同 | partial：固定 7 文件低内存 source checker 已形成；全 census、版本锁定 compiled/axiom 闭包开放 |
| corpus-wide 规格忠实性 | partial：五类代表 declaration--consumer--supplier 三角已 source/consumer/route 分级；全承重三角开放 | partial：normalized type、field position、model class 与隐式 transport 对象键已定义；whole-record/typeclass/coercion 全覆盖开放 | partial：预算与 provenance 流为每条承重 row 登记 field、parameter、substantive supplier credit、实际 consumer projection、hidden transport、evidence level 和 permission；代表分账已形成，全 corpus ledger 开放 | closed：semantic-ledger row、triangle acceptance、adapter credit、coverage frontier 与 S0--S4/五级迁移许可 | closed：失败证书覆盖 dead field、ignored parameter、薄 adapter、退化模型、name/type-import/body 错配及 scanner 误判，并禁止由代表样本外推 corpus-wide 完整性 | partial：适用边界中 fidelity triangle、evidence level、adapter class 与 permission 可推广；Lean unfolding/typeclass/coercion/higher-order hidden channel 要求专用检查且未全覆盖 | partial：固定 4 文件代表审计器已形成；所有承重 whole-record/typeclass/adapter census 与 focused compiled closure 开放 |
| 端到端 RH 组装 | partial：zero/pole -> Landau obstruction 与 `CountI/II/III/IV/V/Vs/Z -> SumIn/SumOut -> PointHV -> VWin -> EveryCharacter -> rh_of_every` 主图已建立；全传递 supplier reconciliation 开放 | open：character/local type -> Galois/framed condition -> automorphic/local component -> theta/geometry -> saturated lattice/metric -> window consumer 的同对象证明未闭合 | open：解析、Fourier、Selmer defect、辅助素数、theta/twist、trace/frame、index/Gram 与 cover energy 已列唯一收费类别；全链无重复收费及共同量词次序未闭合 | partial：`EndToEndWindowContradictionAssembly` 已定义 normalized object key、DAG supplier、provider charge、failure fallback、outer quantifier 与 export contract；尚无完整实例 | partial：端到端失败证书已分型为 import/reachability 假阳性、compiled descendant 缺失、object-key 漂移、量词倒置、duplicate charge、跨 adapter determinant drift、循环 route 与未核 semantic adapter；全分支回归检查仍未闭合 | partial：适用边界允许迁移 window contradiction、provider-typed budgets、normalized object keys 与 evidence separation；Dirichlet/CM/theta/Selmer/JS/relative-trace providers 不可迁移，Schanuel 要求自备 nonzero evaluation、finite/infinite product-formula object、height contradiction 与 same-object certificate | partial：compiled graph、semantic triangle、七资产包、coverage/depth/gap/crossdoc 与 rank-charge lint 已形成；外部 dependency graph 与全部 role audit 的无重无漏 reconciliation 开放 |

这张矩阵是以后报告“还剩多少”的唯一上层口径：不能按已验证定理数、已读文件数或已生成文档数折算完成率。只有某一行七列均闭合，并且四轴中的全局集成也闭合，该主干才可退出未完成队列。`Jacquet--Shalika/自守刚性`、`theta/base-change/induction` 和 `饱和 determinant line/平均斜率` 是横穿多个编号分支的机制层，保留为独立行是为了防止编号主链闭合后漏掉跨层正规化；它们不能与相邻编号行互相替代计数。

### 2.3 全证明覆盖约束：结论、过程与方法论不可互相替代

“整理一个分支”不是摘录其最终定理，而是重建该分支在全证明中的完整生命周期：

```text
上游异常/输入
  -> 对象构造与正规化
  -> 承重引理及其先后因果
  -> 常数、秩、赋值、范数和阈值的流动
  -> 下游 consumer 的精确调用
  -> 失败路线与适用边界
  -> 抽象接口、可复核证书和迁移实验
  -> 回填端到端主链，检查是否重复计费或对象漂移。
```

因此每个编号分支必须同时有三张图：

1. **证明图**：声明级 supplier--consumer 因果图，说明为何推出该分支结论；
2. **对象图**：同一数学对象跨角色、上同调、谱、几何、格和 determinant line 的正规化运输图；
3. **预算图**：每个损失的来源、量词、收费位置、摊销方式和最终 consumer。

三图之外还必须附失败证书、适用边界和可运行工具。只有结论、只有文件摘要、只有 Lean 依赖图、只有非正式数学解释，均不满足完成标准。方法论提炼与源码审计并行进行：新范式一旦被发现就立即形成接口和反例测试，再回到原证明验证；但在其 supplier、consumer、正规化与预算尚未闭合前，只能标为候选或部分资产，不能宣称成熟。

## 3. 解析层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 单侧窗口 Landau | 把全局零点异常压入可选择的局部窗口；高阶核同时提供符号和集中性 | window selector；核阶数、窗口宽度、尾误差三参数接口 | 对称窗口会混入不受控的另一侧零点；核阶数不能脱离尾预算单独优化 | C/M 深，T 已提炼，I 待全图复核 |
| 极点隔离 | 先抽出极点主项，再估计正则余项，保留可产生矛盾的符号 | pole/regular-part 分账；显式 residue certificate | 粗最大模把极点优势与误差一起放大，不能替代隔离 | C/M 深，T 已提炼，I 部分 |
| 截断与误差契约 | 将延拓、增长、核集中和尾界拆成可组合契约 | hypothesis-use ledger；误差来源标签 | 只记录最终 `O` 常数会掩盖参数依赖和重复计费 | M/T 已形成，compiled I 未闭合 |
| Linnik 异常分支 | 普通零由密度吸收，唯一异常实零由排斥补偿 | exceptional-object branch；均值与刚性异常分治 | 把零密度和 Deuring--Heilbronn 合成黑箱会丢失符号与范围 | M 中深，T 已识别，深层 I 待审计 |

## 4. 有限调和分析层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 精确 Fourier 平衡 | 以有限角色正交把 `ASK-MAIN` 精确变成误差角色包 | sparse Fourier selector；四层 source/member/edge/axiom manifest | 直接 compiled 候选不是传递切片；端点与 partner 重数必须分开 | C/M 深，20节点已匹配，edge closure 开放 |
| 支撑并集复杂度 | 多颜色成本由 Fourier 支撑并集而非颜色数决定 | support-union complexity；多 selector 共用角色评估 | 按颜色逐次三角不等式会虚增损失 | M/T 已形成，I 待下游常数图 |
| 局部分型后平均 | 先处理 split/inert/ramified 与 partner，再做全局角色平均 | local anomaly table；五类回归测试 | 三种 factor-two 来源不可混记；ramified cutoff 不可用通用纤维数替代 | M 已审计，T 已形成，compiled reconciliation 开放 |

## 5. 计数、变形与上同调层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| `CountV` 有限化 | 把变形空间问题转为有限域点数和局部条件维数 | tangent/obstruction/count 三层接口 | 只数切空间会忽略 obstruction；只用 Euler 数不会构造实际 lift | C/M 主链深，T 已形成，底层 I 开放 |
| 正规化 Poitou--Tate | 用映射锥同时容纳全局 cochains 与局部条件，精确计算 `Selmer-Ob` | six-term cone ledger；bulk cancellation | 未对齐 shift、对偶和局部条件会产生伪维数差 | M 中深，T 已形成，深层 supplier 开放 |
| framing 后计数 | 将自同构稳定子剥离，让大 Selmer bulk 与大 obstruction bulk 在加权呈示中相消 | framed deformation complex；固定 defect 表 | framing 不是任意加变量；必须在 Euler 特征中同时扣除 gauge | M/T 已提炼，主接口 I 已闭合 |
| 构造性 obstruction | 过多关系先给对偶泛函，再构造平方零加厚并用普适性反证 | relation -> functional -> thickening -> corrected lift | 纯维数反证不能替代实际变形；修正项须满足局部条件 | M 深，统一幂 noncircular；compiled closure 开放 |

## 6. Galois 与局部—整体层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| Frobenius 稠密传输 | 从闭点/未分歧素点数据恢复全局表示信息 | dense-test-object principle；闭子集传播 | 有限多个迹相等不够；必须核对连续性、半单化与稠密域 | M 中深，T 已识别，深层 I 部分 |
| 四局部下降 | 把局部兼容、补丁和 descent datum 分层 | local square + cocycle + effectiveness checklist | 只有对象同构而无 cocycle 不足以下降 | M/L 混合，T 部分，I 开放 |
| Selmer 消失刚性 | 将局部可解性提升为全局唯一/存在 | obstruction-killing interface | 消失群、对偶群与实际 deformation functor 必须同一正规化 | M 中深，T 已形成，深层供应商开放 |

## 7. 自守、theta 与谱层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 构造或自扭曲二分 | `quadBC2` 的 trivial-orbit vanish 分支构造 nonzero cuspidal constituent；nonvanish 分支由 `dih` 生成 self-twist，再由 Frobenius sign/Schur/restricted irreducibility 排除 | `FailureImpliesSymmetry`：失败不直接判死，而是返回可独立排除的对称性见证 | 只有协变、self-twist 见证和分类/不可约性使用同一对象时才可排除 | M 深，T/直接 failure certificate 已闭合，published/compiled I 部分 |
| 生成式 theta 构造 | `ne/smooth/exp -> nonzero span -> irr -> cap/split/unr`；作用、光滑、增长、非零、cuspidal、局部分量分别验收 | 六字段 `ThetaKernelConstructor`；非零性独立证书 | 形式协变或 moderate growth 均不等于非零 cuspidal representation | M 中深，T 已形成，最深输入与 compiled closure 开放 |
| solvable base change/induction | `upSolI`/`awUp` 以 finrank 强归纳，prime-index normal fixed field 严格降度；`IndAutLP` 在 `E=k0 sup T.K`,`M=k0 sup T.L` 上组装 | `TowerState` + `PrimeTowerStep`；逐层 field/form/character/bad-set/support ledger | 不可把全塔视为一次黑箱；character、local component、window 与 bad set 会漂移 | M/L 直接层已核，逐声明 transitive I 与 published/compiled closure 开放 |
| 有限 Hecke 生成元 | 用有限组生成元控制完整 spherical algebra | generator certificate；Satake 余陪集计算 | 只核对一个特征值不控制完整局部分量 | C/M 深，T 已形成，I 部分 |
| 共同卷积向量 | 强重数一反证中选择同时看见两表示的测试向量 | common witness construction | 分别存在的测试向量不能自动拼成共同见证 | M 中深，T 已识别，I 部分 |

## 8. Rankin--Selberg、Whittaker 与相对迹层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 逐列展开与递归测度 | 将高秩积分降到低秩 Whittaker 数据，显式追踪 Jacobian | recursive unfolding ledger | “标准展开”不足以保证测度、中心和正规化一致 | M 中深，T 已形成，I 部分 |
| last-row cutoff | 构造只选择所需轨道/末行的测试函数 | orbit selector；support certificate | 支撑小不自动给 cuspidal/局部匹配 | M 中深，T 已识别，I 部分 |
| Poisson + weighted `L2` | 用壳层分解将逐点误差改写为能量预算 | energy-before-supremum；height shell | 直接逐点求和会按轨道数或秩重复付费 | M/T 已形成，深层常数待审计 |
| relative trace frame | 主项、loop、off-diagonal 与 real-object energy 由不同 provider 建立，在 `LinkS`/Theorem-S 层合并 | multi-provider frame contract；`OOLintSumC` 内部的一量多用；`QUAL-FINITE/QUANT-RATE` 用途分型 | `linkS_concl` 的一次打包不等于单一 majorant；只服务换序的对象依赖常数不应伪装成 family-uniform 缺口，进入最终指数的常数也不能只证明逐对象有限 | M/T 已纠偏；`MajPtC/CountC` 直接构造已核，传递 finite-index 与最深定量叶开放 |

## 9. 几何、theta period 与整除层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 几何对象生成整除 | intersection/period/vanishing order 把解析小量变为有限处整除 | geometry-as-divisibility-generator | 只给高度上界而无整数性不能产生乘积公式矛盾 | M 中深，T 已形成，I 部分 |
| functorial iteration | 沿良基 cover 严格进展，在终端层触发 LowDefect | finite well-founded amortization | 不存在单一步 `defect+c` 黑箱；每层损失不可独立累加 | M 深，T 已形成，最深 supplier 开放 |
| 坏秩稀释 | 允许少数坏方向大，只控制其归一化秩比例和共同预算 | rank-proportion budget | 单层统一不蕴含长塔无损合成；必须证明共同 determinant line | 单层 M/T 已形成，全塔 I 开放 |
| 失败迫对称 | 估计失败先导出 symmetry，再用 equivariance 和分类排除 | conditional rigidity pipeline | 缺任一兼容条件都不能从失败推出矛盾 | M 深，T 已形成，I 部分 |

## 10. 斜率、余体积与行列式线层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 有限/无限处统一账本 | 复位 Gram 因子与有限相对指数进入同一算术度数 | determinant-line degree ledger | 分母、Gram 与 index 分开估计后相乘会重复付费 | M 深，T 已形成，I 部分 |
| 共同积分 refinement | 用同一饱和格比较两个基，借 CM norm/乘积公式消去换基 | basis-invariant covolume certificate | 两边若用不同 pivot、Rees 饱和或 chart，换基因子不再抵消 | M/T 已形成，III2 I 开放 |
| 共同证书装配 | 有限位、无限位、非零和评价不分别选证书，而以像理想正生成元 `a_N` 与定向类 `q_N` 统一承载 | `CommonRoyCertificate` 接口；valuation--covolume--height--evaluation 同对象账本；先把四面与关系复形带符号总化，再把实际标记常数放进唯一原格 endpoint matrix，循环 consumer 必须从该矩阵余核导出；在同一矩阵上计算 Smith、定向类与 Gram；收缩高度也须在该原始基中核算；大型端点先剥离可见 unimodular block，再以左核、删常数行的 determinantal ratio、显式整数原像和模素数消费者四重核对 primitive constant line；常数增广 `[M|-E]` 与 based maps `S,T` 固定秩一商的 metric pullback 类型 | 各自次临界的指数表不能推出乘积公式矛盾；有限主关系的非平凡 primary consumer 与 prototype Gram 不等于相邻窗口一致、任意素理想、Roy 小值或真实 T2 度量；同阶且被同一消费者检出也不蕴含两个余核类相同；保持 `M`/Smith/consumer 不变而改变源权重即可任意缩放 leverage，故有限处不变量不决定阿基米德度量；事后人工直和一个循环群无效 | M/T 已形成；WMTT 有限完整四面原型已闭合同对象组装，`(2X-t)` 进一步闭合非平凡同原格 `Z/2^T Z` consumer，且原格总化收缩范数为 `2^T-1`、无 Hilbert-rank 乘子；实际 `144x1164` 端点又以 `128` 维单位 Schur 块抽出秩一常数商，证明 `im(M) intersect ZE=3ZE`，标准 Euclidean quotient Gram 为 `32317/46740`，并以权重2反例严格排除其自动等同 T2 metric；全窗口、任意关系、Roy 小值与实际 `S^T G_T2 S` 识别开放 |
| 全格障碍与承重商分账 | 先算完整 evaluation 格的 Smith 障碍，再限制到真正承重的 primitive rank-one constant preimage | closed Smith formula + saturated refinement；kernel/preimage invariance；intrinsic quotient metric | 全格 `det` 或 exponent 不能自动收费到秩一证书；反之秩一代价为1也不消除 returned-face bulk cokernel | 抽象秩一公式与 T4 的 BIR 条件呈示已闭合；任意固定素理想适用性及 T2--T4 同对象、同度量识别开放 |
| 关系复形先消元 | 先在整数自由分解/Koszul 复形中消去关系与高阶 syzygy，再在饱和 `H_0` 上识别 primitive constant class 和秩一证书 | chain-map/augmentation audit；非零 Smith 因子证书；正确交替符号的 face-complex checker；IFA saturation/strictness/common-bulk/consumer 包；WMTT 有限例已把四面复形与关系复形总化为显式整收缩；`(2X-t)` 中 `[t^T]=2^T[X^T]` 把局部 valuation label 恢复为同一总化端点的真实 Smith modulus | 坐标/WMTT/主关系的 strandwise exactness 不能外推到任意素理想；素商 `Z[X,Y]/(Y-2X^2)` 在普通总次数 raw 窗口有指数2；非严格截断可产生新同调；单窗口总化也不能证明相邻实际窗口同一 | 任意坐标序列及两个有限关系/四面原型已闭合；主关系 consumer 已非平凡，但任意固定素理想的实际相邻窗口和 consumer 开放 |
| 非切向关系缺陷 | 区分商前 Roy jet shift 与关系商上的切向导子；把不稳定性保留为余法映射 `p/p^2 -> (S/p)^ell`，在共同 bulk 中显式消去 | differential-core/envelope 失败审计；ambient labelled shift + conormal mapping-cone 接口；principal Leibniz 三列 cell `r-s-c=0`；完整分辨率的 Hasse--Schmidt 块微分 `J_k(d)_(r,b)=binom(r,b)delta^(r-b)d` 及函子性 `J_k(A)J_k(B)=J_k(AB)`；按全局标签做相邻逐列消去，并在同一 signed cone 上评价；把独立关系标签张量嵌入真实 `Phi_q` production 标签，再沿 Spencer 箭头取 forward collar；窗口位置与截断形状分账；固定关系后以有限维算子范数证明 `delta_m^r f` 的额外对数成本为 `O_p(r log(M+1))` | 全轴参数环 differential-simple；core/envelope 均不能保留所需商；遗漏 Hasse binomial cross terms 会破坏 square-zero；最高乘子层非 forward closed；固定 `E` 的 all-`q` collar 稳定不能外推为增长 `E` 时的常数；全阶函子性不证明积分饱和或 BIR/FFR 适用；若分辨率秩、次数或 coherence 阶无控增长，固定维 smallness-transfer 失效 | principal 与二生成元二阶同矩阵接口已闭合；任意固定有限自由分辨率的全 jet 阶 coherence 已由 `J_k` 函子性闭合，且高度为 `exp(o(N^u))`；固定 cutoffs 的 all-`q` collar 与固定关系小值传递已闭合；联合增长 cutoffs、积分饱和及任意素理想 BIR/FFR 适用性开放 |
| 饱和商优先 | 先除 syzygy/扭结，再比较 primitive exterior ratio | saturation-first workflow；Smith/exterior 双证书；rank-one Schur identity 把有限 content 与 minimum-norm leverage 合成同一商 | 原始矩阵满秩不蕴含 primitive 商受控；积分 unimodular 换基不自动控制阿基米德条件数 | M 深，T 已形成，T2--T4 metrized identification 开放 |
| 特征多项式先行的守恒量审计 | 在求解大型 Gram/辛形式线性系统前，先用谱的倒数对称检验非退化共形双线性形式的必要条件 | reciprocal-characteristic-polynomial certificate；精确有理残差 | 只排除非退化单步共形形式；变化形式、退化商配对和长包不在结论内 | M/T 已形成；T2 单步固定形式路线已关闭 |
| 固定因子对象化 | 对持续出现的特征因子分别检验固定子空间与固定商，并用交换关系解释其来源 | primary-kernel/dual-kernel audit；`Q M_e=CQ` 符号证书；兼容时先降到共同核再做度量 | 公共特征因子不自动给公共子空间；固定商也不自动分裂，且 T2 颜色 gauge 已精确显示不保持该商 | M/T 已形成；T2 局部自治二维商已抽出，商束连接/泄漏、八维核与端点接口开放 |
| 平均斜率 | 在全过滤上摊销误差，而不是控制每一步最坏损失 | one-budget filtration | 没有严格进展或总长度界时不能摊销 | M/T 已形成，tower-uniform rate 开放 |
| 近不变商的谐波泄漏 | 把不兼容的相邻 gauge 写成 `I+O(1/j)`，经显式 quotient section 将核↔商耦合计入单一过滤预算 | `Q,R,P=RQ` 块分解；`sum O(1/j)=O(log B)`；frame-defect/average-slope 接口 | 线性泄漏和为对数并不自动控制有扩张对角块的非交换乘积；必须同时控制 quotient expansion、kernel action 与 endpoint 投影 | T2 已得显式常数，完整乘积势能开放 |
| 全商外幂中和 | 当承重状态满射到一个含扩张/收缩互逆特征值的完整商时，以整块最高外幂而非单向量谱半径计费 | invariant section + Grassmann graph；`det C=1`；bottom annihilates quotient 后把闭合问题下推到 kernel transversality | 必须证明 top 对商满射、bottom 杀商及连接泄漏受控；只见一个扩张特征值不能宣称抵消；defect recovery 证书在 `B=20` 变号，故固定 chart 正系数法已排除 | T2 top 满射与 bottom 杀商均已 all-`B`；内部 quotient projection 仅精确核到 `B<=20`，kernel 势能和端点横截性开放 |
| 加权首项与实际平面分层 | 先用坐标权重提取无穷远首项及其幂零/秩结构，再在真正承重的外幂和平面轨道上决定增长 | `Nhat_e=eA_1+A_0+O(e^-1)`；`rank A_1=2`、`A_1^2=0`；精确 `wedge^2` 首项和完整有理 shear 回代 | 幂零首项不等于小范数：这里 `||wedge^2 Nhat_e||=Theta(e^2)`；自然二次 unipotent gauge 产生秩一 `e^3` 共振；只排除当前局部范数与该 shear ansatz，不能外推为所有有理 frame 不可能 | M/T 已形成失败证书；T2 下一步必须控制实际 kernel two-plane/全乘积，或构造并核验完整有理 moving frame |
| 常量 commutant 到差分 extension | 先抽取固定不变子空间，再把大 cocycle 降成少量差分 Sylvester 方程；用 descriptor 共振与极点轨道结式分别审计形式解和有理解；用移动差分 gauge 区分逐点根与 BT 指数；在任何谱降维前先检查真实连接诱导的外幂闭包，并把 mode/color 的联合尺度计入 Newton 阶；对多项式 gauge 优先用 `BG=G_shift H` 逐最高次数比较而不展开逆 | T2 八维核的 `2+2+2+2` 常量上三角旗；三通道唯一全阶形式 Laurent 解及 `Q(e)` 有理解完全非存在定理；真实外幂层维数 `1+16+28=45`；joint-bulk 高层满足 `[H1,H3]=36H3,[H1,H2]=24H2+9H3`；两个首剪切分支均把阶3降到2；稠密二层线性系统相容且 nullity 为44/43；局部 Smith--McMillan 最大指数为 `(2,2)`；仿射切片给出把阶2降到1的秩2平方零剪切；下一阶首项特征多项式 `lambda^9(lambda+12)`；所有平方零第三剪切由迹矛盾排除；所有单系数 `I+eY` 由交织必要系统秩 `50/51` 排除；双系数最高层秩60、nullity 140；固定秩6投影后首像空间为60维，内禀切映射 `delta Y1 -> A1' delta Y1` 的秩为1、核维数59；已有精确三层、全实可逆候选，其逆首项秩1，把最终检查压成 `LR0=0`；完整 inverse-jet 切审计给出 gauge 投影维120、障碍导数余秩16及 Newton 增广秩 `226/227` | 形式解不等于收敛；双有界 rational gauge 无法继续降阶但不排除 polynomial gauge；单系数 no-go 不能外推双系数族；构造中的 `10+50` 只是坐标分块，不是动力学不变量；三层候选虽有 `det G=(e^2+1)^4q(e)/1224` 且 `q` 无实根，但其 `LR0` 非零、仍留一阶项且同 chart 无一阶修正；局部 Newton 不相容不能排除其他分支；完整140维族、中心块、sectorial frame 与 actual weighted Gram 均未解决；`O(e^6)` 外幂端点成本只在最终秩一方程可解时成立 | M/T 已形成非自治谱校准、线性/非线性群作用分账、局部单位 no-go、二层成功剪切、迹 obstruction、无逆交织/像空间递推、“内禀可见商+大核 gauge+逆首项秩压缩”及有限 inverse-jet 增广秩工具；后续搜索其他 `LR0=0` 分支/逆阶 strata，或转向 sectorial/分区 frame，再做45维指数二分、cap matching 及 all-`B` 主束配对 |

## 11. 形式化与计算工具层

| 资产 | 证明角色与机制 | 可迁移范式/工具 | 失败边界 | 当前四轴状态 |
|---|---|---|---|---|
| 契约层/实现层分离 | 顶层 theorem 只依赖稳定接口，底层可替换实现 | provider/adapter audit；接口最小化 | 薄 adapter 仍可能隐藏强假设，必须继续追踪 | M/T 已形成，corpus I 开放 |
| proof-term 闭包 | 从 compiled constant graph 找真实承重依赖 | theorem-specific dependency slice | 文件 import 闭包会严重高估依赖；名称相近不代表被调用 | C 工具已验证，逐定理 reconciliation 开放 |
| 双账本 | 分开记录内核正确性与规格忠实性 | kernel ledger + semantic ledger | `no sorry`、`no axiom` 不证明模型忠实于论文语义 | M/T 已形成，corpus 扫描开放 |
| 语义接口三角 | 对齐声明的正规化类型、实质 supplier 与关键 consumer | `S0--S4` 证据等级；五类扫描；迁移许可 | 静态命中、可疑名称、未使用参数和短证明都不能单独判错 | 方法与代表样本已闭合，全 corpus census 开放 |
| 证书化计算 | 外部搜索候选，内核核对有限证书或一般恒等式 | Smith、Satake、有限计数、数值界 certificate | 浮点证据不能单独证明非消失或整数内容 | C/M/T 已形成，统一工具接口部分 |
| 资源约束复现 | 限制并行度和峰值内存，区分资源失败与数学失败 | low-memory build profile；分批依赖审计 | OOM 不能否定定理，但未复现也不能写成已完成 | 工程方法已形成，本机全量重建开放 |
| 方法论覆盖结构检查 | 强制每个编号分支回填七项资产，防止用单结论、文件数或阅读量替代全证明整理 | `computations/rh_methodology_coverage_audit.py`；编号分支和七列 schema certificate | 只核结构完整，不判断数学证据真假，也不计算完成百分比 | 工具闭合；证据内容仍按各分支独立审计 |

## 12. 当前总体缺口

方法论资产已经覆盖全证明的主要层级，但尚不能标记“全量整理完成”。当前最可能改变总地图的缺口是：

1. II4 已闭合 provider graph、product-one 测度正规化、`LinkS_at` 四字段、rank-charge lint 及 II2/II3/III2 预算接口；`MajPtC/CountC -> OOLintSumC` 只承担 `QUAL-FINITE` 换序。local-density 与 real-covolume 核心已有 source-exact 证据；剩余是 large-gap Bessel/loop、real-object energy 等 `QUANT-RATE` 定量叶、active family/tower 量词绑定及 compiled/axiom closure；
2. III1 已从 I3 的 defect certificate 追到 `CountV` 的实际 consumer，并闭合 framing、构造性 square-zero 关系上界、单一余切预算和 pre-host 指数量词；剩余是 `NumberU3U_s`、PT/Euler/local-duality 深层供应商、compiled closure 与 axiom slice；
3. III2 已确认单层 row/cover/component 统一；剩余是深叶正规化、chain-indexed determinant line、`m(X)` 代入与全塔 joint-descent 摊销；
4. I2 已确认 20 个 compiled 直接候选与源码非循环路线；缺 edge table，传递 constant/axiom slice 和最终 call-site compiled reconciliation 仍开放；
5. 规格忠实性的五类扫描与代表样本已完成；仍须为全部承重声明填充 declaration--consumer--supplier 语义接口账本；
6. 将所有角色型审计与 compiled dependency graph 做无重无漏 reconciliation。

在这六项和跨模块集成轴未闭合前，本表只表示“方法论骨架已建立且多条主干已深入审计”，不表示整个 RH 证明过程已经研究完。

### 12.1 跨文档状态对齐

本表的 `C/M/T/I` 是方法论资产的四条完成轴，不等同于
`RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md` 的 `V/M/L/H` 证据深度，也不
等同于 `RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md` 对 Schanuel 局部
命题使用的 `proved/exact finite evidence/methodological transfer/open`。
三套标签只能通过具体 supplier--consumer 接口对齐，不能按名称互相升级。

截至本次一致性审计，Schanuel 迁移线的规范状态为：

```text
T1 rational filtered surjectivity                         closed;
T2 global balanced inverse / metric assembly              open;
T3 conservative A!(B!)^2 finite-content theorem           closed;
T4 BIR-conditional primitive finite-place presentation    closed conditionally;
T4 arbitrary fixed-prime BIR-1--BIR-7 applicability      open;
T2--T4 same-object CommonRoyCertificate identification    open;
Gate I product-formula assembly                            open.
```

T2 端点状态空间也有新的严格边界：真实底端 21 个 Pluecker 坐标经最后 regular
step 一跳即闭包为完整 45 维，compound 支撑图强连通；实际伴随首步在整个
`B>=9` 区间统一有 44 个坐标非零，第二步打开唯一缺失坐标。这登记为“低维坐标
簇路线失败证书”和完整 45 维 adjoint 初始化工具，不登记为 all-`B` Evans 配对
非零、不可约性或 Gate E/H 闭合。

联合 bulk 的非对角审计进一步区分了两类 Newton 数据：`e^3,e^2` 层是秩一
平方零剪切，`e^1` order-stratum 则有半单根 `12z^2,-24z^2`；坐标3/9的真实
支撑闭包均为全10维，而完整 determinant 阶0、极限1。它登记为“全块
nilpotent/semisimple 分离 + Gamma graded 候选 + determinant 平衡”工具；完整
formal/rational/sectorial frame、解析条件数与 all-`B` 端点仍开放。

这些状态只记录迁移实验，不增加 RH 方法论整理覆盖率。特别是，T4 的
finite-place supplier 目前只在 BIR-1--BIR-7 条件下闭合；任意固定关系素理想
的适用性仍开放。即便条件满足，也不表示其输出已被 Gate I 消费；consumer 仍要求
同一个 `Q_N,a_N`、评价泛函、T2 度量和 Roy 小值列。任意坐标序列的 Koszul
饱和定理只供应关系复形的单位 Smith 因子，不供应 `a_N=1`，也不供应任意
素理想或真实 multiplier/jet 四面的度量控制。

任意固定关系素理想的关系分辨层现有一个严格较强但仍局部的工具：选择一次
有限 `S` 后，monic `t`-饱和 Rees/Schreyer 复形为所有次数层提供显式
`Z[1/D]`-自由标准单项式基，并把每条 reduction path 的负赋值与对数高度控制在
`O_p(T)` 和 `O_p(T+log r_T)`。同一全局分级 deformation retract 还闭合了
纯 relation factor 上的 SL-4 共同标签与 SL-5 积分受控同伦；局部化仍会忘记
`q`-primary 指数，不能替代修正后的 SL-3 商前 ambient Roy 链比较及其
conormal-defect 消去、完整 signed four-face 版
SL-4/SL-5 或 SL-6 同一 cyclic consumer。`(2X-1)` 原型的 `Z/2^T Z` 端点是
这种“局部自由基 + 原格一次收费”范式的精确证书，不是任意素理想 BIR 结论。

本次 Gate I applicability 审计把该边界压缩为一个 augmented based chain
equivalence `U_N`：它须把 residual T4 endpoint 送到 raw Roy/T2 endpoint，
保持常数、关系、四面、Smith 格与 Gram，并满足
`log ||U_N^(+-1)||=o(N^u)`。实际 T4 已供应 primitive rectangle、带符号四面、
关系 totalization、单一 Smith 收费、内禀 Schur 恒等式、形式评价下降、
projector 评价兼容和 raw-column 次临界高度。其通用方法论资产是“局部化定位
支撑，原格端点承担整数收费”：局部化同伦不被误报成 integral homotopy，
所有有限处因子仍在同一个原始基 endpoint matrix 中计算。

`T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md` 又把 `U_N` 压缩为一个
可计算的受控同源扩张类。自然稳定化不是把关系 cells 强塞进原始 T2 行，
而是使用 `Tot(Phi_q tensor C_rel)`；`Theta_X tensor id` 的 `1`-范数不会按
Betti/Hilbert 秩重复。消去共同 based tensor bulk 后，残余矩阵写成
`D_N=[P_N C_N;0 R_N]`。正确的一般目标不是强迫整数分裂，而是构造

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin(N),
```

并满足评价增广与次临界分子高度。原 T4 格上的 `a_N` 保持不变且只由
`D_fin` 收费一次；有理单位三角 shear 只比较实最小范数，分裂稳定化后的
最小范数正好是 raw T2 leverage。因此该范式避免 relation-rank determinant
和分母双重收费。对已经实例化 BIR/FFR 且有理无同调的完整非恒定端点，PID 上的 Smith 分解给出
`dh+hd=D_fin id`，从而 `D_fin` 自动消去扩张类并保持评价增广。当前开放点
精确为：在实际 forward-closed bases 中输出完整扩张块，并给这个 labelled
contraction 一个 polynomial coefficient bound。对带显式固定支撑多项式连接
`theta(d_u)+Gamma_(u-1)d_u=d_u Gamma_u` 的分辨率，这个 supplier 已构造：
one-step stencil 带宽为 `O_p(1)`，列 `1`-范数为
`O_p((A+B+2)^2)`，覆盖坐标原型、切向完全交和任何显式 supplied-connection
resolution，结合 `O_p(A)` 过滤深度即给
`O_p(A log(A+B+2))=o(N^u)`。任意素理想仍未闭合，因为素性不保证环境
Roy 导数切向，例如 `(V-U^2)` 对 `partial_U` 不稳定。

该高度目标已有显式有限扰动公式：若 `d_0h_0+h_0d_0=D_p id` 且 `delta`
严格降长度 `L` 的过滤，则
`H_L=sum (-1)^n D_p^(L-1-n)h_0(delta h_0)^n` 满足
`dH_L+H_Ld=D_p^L id`。因此最终 supplier 只需局部证明
`log(||h_0||_1+1)+log(||delta||_1+1)=O_p(log(A+B))`，不需要全局 Smith
基、Hilbert-rank determinant 或重复 one-copy 因子。

另有一条逻辑隔离：完整 toric 1-motive generalized period conjecture 与
Schanuel 同强度，不能作为外部 supplier；已证明的 affine-line compact
exponential-period 结果只供应关系提升范式，不供应任意复比较点的算术
genericity。该边界记录于
`PERIOD-CONJECTURE-SCHANUEL-APPLICABILITY-AUDIT-2026-11-25.md`。

### 12.2 编号分支的下一项退出证书

下表不是待证明结论清单，而是每个分支下一份必须交付的方法论证书。完成一项后仍须回填七项资产包和端到端集成轴。

| 分支 | 下一项必须交付的证书 | 它要排除的假完成 |
|---|---|---|
| V1 | 本机低内存复现方案，或证明本机资源下不可行的可复核峰值记录 | 把外部内核闭合误写成本机已复现，或把 OOM 写成数学失败 |
| I1 | 编译后的 `formB -> zeroFree_of_rpow_window -> lemmaL -> landau_window` edge/axiom slice 与最小 import 闭包 | 把已核的源码 proof-body 链误写成 compiled proof-term/axiom 闭合 |
| I2 | 20 个直接节点的传递 edge/axiom slice 与最终 call-site 对账 | 把同名源码声明或 import 闭包当作活动 proof-term |
| I3 | 六 supplier 到最终 family call-site 的 compiled edge/axiom slice，以及 generic 基础叶的有界 all-declaration 账本 | 把 record projection、同名 statement 或巨型 import closure 当作活动证明体；把相对 defect 误写成 Selmer/Ob 分别消失 |
| I4 | 从双素数 selector 到最终 `VWin` consumer 的 compiled edge/axiom slice | 分别存在两个素数被误用为同时选择，或把 `UnusedSlot33` Bernoulli 接口接入活动路线 |
| JS | 67-file Rankin--Selberg slice 到目录外 published inputs、SmoothVector 当前第 42 文件及最终 consumers 的 compiled/semantic 对账 | 把目录内全读冒充跨目录传递闭包，或把分析匹配失败、低秩分支和 base-change self-twist 混成同一失败机制 |
| II1 | 强整除主链的对象运输图：period -> lattice -> local valuation -> dual containment -> word facts | 长引理清单被误当成机制理解；有限处对象在中途漂移 |
| II2 | 从饱和 quotient、trace dual、polygon 到 slope inequality 的同一 determinant-line 账本 | 每个协体积恒等式正确但有限处/无限处重复计费 |
| II3 | 活动阿基米德高度路线的唯一 consumer 图和所有非活动分支证书 | 把库中已证明但未使用的强界算入最终指数 |
| II4 | 所有 `QUANT-RATE` provider 的 family-uniform 常数/阈值/active-consumer 图及 compiled/axiom 闭包 | 定性有限常数被误充作统一定量常数；多 provider 被压成单一 global majorant；或 rank/measure/frame defect 重复收费 |
| III1 | I3 suppliers 与 `NumberU3U_s` 的 compiled/axiom 闭包；当前源码语义链已到 `CountV` | 只做维数差、未实现 square-zero lift；或 framing/gauge、single cotangent budget、pre-host 量词任一缺失 |
| III2 | chain-indexed determinant-line 恒等式、`m(X)=O(sqrt X)` 代入与 joint-descent 一次摊销 | 单层统一被误写成长塔无损，或人工多乘 tower length |
| III3 | 更深 `LitLoc/LitAut` published fields 的 field-by-field 数学忠实性及全传递 compiled/axiom 闭包 | 顶层三字段 record 已实例化或 35-file source 已读，被误写成深层文献数学与 kernel/axiom 均闭合 |
| B | 将代表性 active-use 图扩为所有活动共享基础叶的版本锁定 Mathlib/project/source/compiled/axiom 分层账本 | 试图全读背景库，或相反把“标准”当成无需核验；把宽 import 当 active edge |
| corpus | 为所有承重声明填充 normalized type--supplier--consumer semantic interface ledger，优先闭合 whole-record/typeclass/adapter 隐式通道 | 把代表扫描样本或无文本 projection 误写成全 corpus 规格闭合；用 S4 编译替代语义审计 |

编号分支全部获得上述证书后，还不能直接宣告全证明方法论完成；必须再做一次跨分支 reconciliation，确认同一角色、表示、格、测度、局部因子、度量和参数没有在接口处换义，并确认每项损失在全链中只收费一次。

## 13. 八维横向审计入口

七项资产矩阵按分支纵向登记因果主链、正规化、预算、接口、失败、边界与工具；
`RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` 则按全证明横向检查分析机制、
代数/几何结构、局部到整体、定量高度、形式化/Lean 组织、失败模式、可迁移性和
迁移边界。两张矩阵不能互相替代：前者防止某分支只剩结论，后者防止多个分支
各自完整却在对象、常数或迁移量词上无法拼接。

横向矩阵目前把端到端层的局部—整体、定量高度和成熟迁移接口明确记为开放，
并为十个证明层分别给出“已有证据—仍缺什么—退出证书”。其结构由
`computations/rh_whole_methodology_gap_audit.py` 低内存检查；通过只表示文档
口径齐全，不表示任何猜想已经证明，也不表示全证明方法论整理已经结束。

纵向矩阵另由 `computations/rh_methodology_depth_audit.py` 检查内容深度。该检查
把只有 `closed`、`partial` 或 `open` 状态词而没有机制、账本、接口、反例或工具
说明的格子登记为未完成；因此“分支和字段都已出现”不能再被误报为“方法论资产
已经提炼”。

新增的 Groebner--Morse--扰动资产把“构造收缩”细分为正规形、无环单位匹配、
路径账本和有限扰动四个接口。其可迁移输出必须包含
`(d_0,h_0,D_0,delta,F,L)`，预算只按最大路径长度、分支数和权重收费；非单位
匹配边、有向环、非严格降过滤、无界 Hasse halo 或超临界路径权重均是显式退出
证书。详见 `LITERATURE-GROBNER-MORSE-CONTROLLED-CONTRACTION.md`。这一资产
目前状态为 `partial`：模板与精确扰动公式已经闭合，任意固定素理想在实际
forward-closed bases 中的统一匹配和高度界仍开放。

截断塔另新增“投影兼容 / 零扩张兼容 / 字面共同子复形 / 范数一消去”四级接口。
`T4-FFR-HASSE-ADJACENCY-AUDIT.md` 的两个最小非零交叉条目证明这四级不能合并。
以后 RH 的 window、level、cover 或 determinant-line 塔若要使用共同 bulk 摊销，
必须输出相邻层同一 block differential、无 cross blocks、评价/循环 consumer 与
度量限制图；只证明投影可交换只能登记为 `partial`，不能作为 `Cone(id)` 或
无损塔合成的证书。
