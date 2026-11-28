# RH 方法论发现路径审计：18 个七项资产包

日期：2026-11-26

## 0. 审计口径

本文不把“最后证明了什么”当作方法论整理，也不把后来画出的依赖图倒写成作者当时的灵感史。每包固定回答六个问题：**初始障碍、旧路线为何不足、结构线索、候选到定理的证伪过程、最终沉淀、证据缺口**。

“结构线索”只表示目前材料能复现哪一种有限模型、源码结构或形式实验暴露了机制；除非存在带时间顺序的实验记录、提交历史或作者笔记，否则不声称它就是历史上最初的发现契机。证据分三层：

1. `可重构`：源码中存在明确的失败分支、替代路线、有限反例或消费者链；
2. `方法论可重构，历史顺序不可重构`：可说明为何机制必要，但不能说明谁先想到、按什么顺序想到；
3. `不可重构`：现有资产包只保存最终接口或审计结论，无法可靠恢复候选产生和淘汰过程。

分支与七项资产包的精确映射如下；这张表只提供覆盖索引，不提升任何证据状态：

| 本文分支 | 七项资产包 |
|---|---|
| 1 | `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md` |
| 2 | `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md` |
| 3 | `RH-I1-SEVEN-ASSET-PACKAGE.md` |
| 4 | `RH-I2-SEVEN-ASSET-PACKAGE.md` |
| 5 | `RH-I3-SEVEN-ASSET-PACKAGE.md` |
| 6 | `RH-I4-SEVEN-ASSET-PACKAGE.md` |
| 7 | `RH-II1-SEVEN-ASSET-PACKAGE.md` |
| 8 | `RH-II2-SEVEN-ASSET-PACKAGE.md` |
| 9 | `RH-II3-SEVEN-ASSET-PACKAGE.md` |
| 10 | `RH-II4-SEVEN-ASSET-PACKAGE.md` |
| 11 | `RH-III1-SEVEN-ASSET-PACKAGE.md` |
| 12 | `RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md` |
| 13 | `RH-III3-SEVEN-ASSET-PACKAGE.md` |
| 14 | `RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md` |
| 15 | `RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md` |
| 16 | `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md` |
| 17 | `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md` |
| 18 | `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` |

---

## 1. B：共享基础与标准背景

**初始障碍。** `HeightOneSpectrum`、DVR、模长、Haar 测度、迹与特征多项式等背景对象在多个分支反复出现，宽导入和同名 API 容易被误读成同一条活跃证明边、同一个对象或同一份预算。

**旧路线为何不足。** 按导入文件或定理名列清单，不能说明具体实例化的域、素点、完备化、剩余域、加性特征和测度缩放；也不能区分 Mathlib 所有权、项目内证明和下游实际调用。尤其 Haar 测度“相差常数”不能替代 product-one 所需的精确相等。

**结构线索。** 五类跨分支复用在源码中形成了“背景符号 -> 精确对象键 -> 活跃调用点”的重复形状。固定源码见证的低内存检查表明：只有下游出现不能约掉的具体调用，宽导入才升级为活跃依赖。这暴露出 `FoundationUseCertificate` 和 `NormalizationTransportCertificate` 的必要字段。

**候选到定理的证伪过程。** 逐项拒绝了“导入即依赖”“同名即同对象”“相同 finrank 数值即相同空间”“Haar 唯一性即测度相等”“旧 `.olean` 与当前库声明自动一致”等候选捷径；同时把重复收取理想范数、秩和测度缩放登记为独立失败证书。

**最终沉淀。** 精确对象键、活跃使用证书、正规化运输证书、共享费用唯一所有者，以及 source/compiled/axiom 三层证据分离。这是一种“背景库也必须类型化记账”的范式，而不是背景定理目录。

**证据缺口。** 方法论可重构，历史顺序不可重构。完整承重叶子普查、版本锁定编译图和公理账本仍开放；现有材料不能重构最初为何选择这五类背景对象作为抽取起点。

## 2. Corpus interface fidelity：语料接口忠实性

**初始障碍。** 声明名、文件名和注释可能承诺一种数学角色，而规范化类型、真实供应者和关键消费者实际上是另一回事；`True` 字段、未用参数、整记录传递、隐式实例和薄适配器又使纯文本扫描同时产生假阳性和假阴性。

**旧路线为何不足。** `sorry`/`axiom` 扫描只能排查占位符，不能证明语义忠实；“字段没有被文本投影”不能排除整记录、强制转换、类型类或高阶参数中的使用；能编译也不能证明名字与意图相符。

**结构线索。** 四个固定样本形成了最小反例集：死 `True` 合取但邻域仍活跃、断开的阈值通道、结论不匹配并伴随实质性忽略参数适配器、文件名/导出名不匹配。它们说明必须同时记录“声明规范型—供应者闭包—消费者后果”三角，并用 S0--S4 证据等级约束结论强度。

**候选到定理的证伪过程。** 检查过程逐一否定了“出现 `True` 则最终定理为空”“binder 未用则结论 vacuous”“一行 wrapper 没有供应者”“无显式 projection 就未使用”“S1 源码阅读即可断言最终路线缺陷”“S4 编译可替代语义检查”等规则。保留下来的候选必须通过三角三边和隐藏运输通道审查。

**最终沉淀。** `SemanticInterfaceLedgerRow`、`TriangleAcceptanceCertificate`、适配器信用等级、S0--S4 证据尺度和 `full/restricted/adapter-only/excluded/open` 迁移权限。新范式是把形式语料审计从“搜可疑字符串”提升为“规范化语义对象上的供应—消费闭环”。

**证据缺口。** 四样本实验可重构，但全语料发现史不可重构。全体承重接口、整记录消费者、类型类合成和跨模块适配器仍未普查，不能从代表性样本推出完整性。

## 3. I1：单侧 Landau 与极点隔离

**初始障碍。** 输入只给稀疏但完整窗口上的单侧上界 `g <= R`，并非 `|g| <= R`；同时局部可能有多个等距极点，复主部会相消。目标却要从这些弱信息推出零自由区域。

**旧路线为何不足。** 一个好点不能替代整个窗口；直接把单侧上界当绝对值上界无效；把多个主部相加并假设不相消也无效；只引用“Landau criterion”或同名导出不能说明活跃机制。对非实极点使用实部正性、或对实极点忽略正留数修正，都会错分支。

**结构线索。** 源码中的 gamma 核 `u^k exp(-sigma u)/k!` 将质量集中到后选窗口，`|g|+g <= 2R` 恰好把单侧界变成可积控制；有限局部极点集又使等距中心只形成有限禁集，移动纵向中心即可得到唯一最近极点。11 文件具体路线与 16 模块抽象路线都落到 `d<e` 的严格指数底比较。

**候选到定理的证伪过程。** 有限禁集排除了多极点相消候选；实/非实两分支分别检验正留数和范数下界；尾部用全局 `exp(2u)` 增长检验，窗口内保留因子 2；再通过乘法窗口到加法窗口的完整 Jacobian/参数运输，最后确认活跃边是 `formB -> zeroFree_of_rpow_window`，而非同名旧准则。

**最终沉淀。** 稀疏完整窗口原则、正 gamma 核集中、唯一最近奇点证书、有限异常参数回避、实/非实主部分支和严格指数底间隙。其新思路不是“Landau”这个标签，而是“单侧窗口 + 消相消几何 + 尾部预算”的可迁移组合。

**证据缺口。** 数学机制和形式证伪可重构；最初灵感顺序不可重构。最终统一 `VWin` 的构造不属于 I1，编译边、公理切片与最小导入闭包仍开放。

## 4. I2：有限 Fourier 平衡

**初始障碍。** 算术计数需被拆成主项与有限误差包，但颜色类、惰性/分裂/分歧局部分支、端点截断和 partner 运输各自带独立的符号、归一化和重数。

**旧路线为何不足。** “颜色有限”不推出 Fourier 支撑稀疏；用 `1/|G|` 代替 `1/|PhiSet|` 会丢因子 2；错误使用 `(1+chC)/2` 会选反颜色；满射 partner 不能控制纤维重数；把异常素项直接删除或把不同来源的多个 2 相互抵销都会破坏恒等式。

**结构线索。** 在 `G=Z/2 x Z/3` 等小有限模型上，补集指示函数的变换只支撑于 `{0,chC}`，且 `chC` 系数为负；边界模型显示 `N<a/w` 时截断之外仍可有正项。源码链 `orthogonality -> local classification -> colour_sum -> sum_cut -> inner_eq` 进一步表明核心是精确有限代数，而非渐近分析。

**候选到定理的证伪过程。** 小模型证伪错误归一化和错误符号；显式 inverse 证实 partner 纤维为 1；分别检查分裂、未分歧惰性和指定分歧素数，并在 `N<D.d` 与 `N>=D.d` 两支保留正确项；最后把五个数值为 2 但类型不同的费用逐项隔离，避免伪抵销。

**最终沉淀。** “稀疏有限 Fourier 选择器”接口：先证颜色权的稀疏对偶支撑，再做完整局部分型、精确端点运输和纤维校正。多颜色复杂度应按允许扭曲后对偶支撑并集的大小/高度衡量，而非按颜色名称数量衡量。

**证据缺口。** 小模型和源码机制可重构；候选产生的真实时间线不可重构。最终 `ch_top -> ch_core` 编译调用图、传递边和公理切片仍开放。

## 5. I3：上同调与局部条件消去

**初始障碍。** Selmer 与 obstruction 维数都可能很大，逐个求绝对上界既不真实也不够强；局部条件、全局 2-余圈和局部比较余链还必须处在同一个复形里。

**旧路线为何不足。** 把 `Ob` 换成裸全局 `H2` 会丢失局部比较缺陷；在取上同调后再附加 `ZL` 破坏 exact cone；缺少 Poitou--Tate 末端满射会多出 dual-Selmer 修正；不同系数指数、扭曲、地方集或群之间拼接 Euler 公式没有意义。

**结构线索。** 六项 mapping cone 的符号账本直接给出 `dim Selmer - dim Ob`，而不是两个独立维数。将 tame、指定地方的正/负/零权三类局部条件代入后，绝大多数权重精确消去，只剩 `{-1,1,2}` 的有限缺陷表。这一有限表以及逐个删除六供应者的形式实验，揭示了“大块不需要小，只需要进入同一精确复形”的结构。

**候选到定理的证伪过程。** 分别删除 `lf,lt,le,gf,ge,pt`，检查器都产出特定残差；删除终端满射时显式出现修正项。又逐项排除把三字段开放文献记录误当六字段构造、把命题性 PT 文件误作供应者、改变局部条件或权重表等候选。

**最终沉淀。** 局部条件子复形、framed obstruction pair、六项锥证书和有限 defect table 四接口。新范式是“先把切空间与障碍的大块放进同一 exact cone 消去，再评价有限边界缺陷”，而非追求每个群消失。

**证据缺口。** 机制与供应者遗漏实验可重构；原始构思顺序不可重构。深层一般上同调基础、编译依赖和公理切片仍开放。

## 6. I4：同时辅助素数选择

**初始障碍。** 后续宿主同时需要两个互异辅助素数，并要求二者避开同一坏乘积、低于同一个宿主的两个尺度；量词顺序要求素数在宿主出现前统一选择。

**旧路线为何不足。** `forall host, exists r1 r2` 不能提供跨宿主统一性；两个独立 `exists prime` 不保证互异或共享阈值；先看到系数素数集或宿主后再选择，会形成循环依赖。Bernoulli 二阶矩选择器解决的是另一个问题，不能供应 `r1,r2`。

**结构线索。** 顺序阈值 `T=30*N*pK+1`, `r1>=T`, `r2>=r1+1` 一次同时给出共同下界和互异性。源码 `PropGK -> U3.corGK -> U3.countI` 显示两素数用于互相回避“系数素数恰等于辅助素数”的分支；有限模型检验共同阈值和严格次序。

**候选到定理的证伪过程。** 将坏乘积拆为 `30,N,pK` 三因子逐项排除；通过 `abs(disc Kstar)=pK` 和 `hostIndex` 封闭非整除；检查四个 host admission 不等式；对照旧 `CorG -> HV.countI` 路线和未使用的 `UnusedSlot33`，排除同名/相邻机制替换。

**最终沉淀。** `SimultaneousAuxPrimeSelector + HostAdmission` 双接口、pre-host 量词纪律、顺序构造互异见证和双见证 valuation bound。其方法论价值在于把“存在若干辅助对象”升级为可消费的同步见证包。

**证据缺口。** 阈值结构和负例可重构；最初为何选恰好两素数及常数 30 的发现史不可重构。编译闭包和公理账本开放。

## 7. II1：迭代 theta 强制整除

**初始障碍。** theta 输入 `adm2` 只控制周期生成元的零或高 valuation，目标却是整个坐标格的全向量控制、一个全局分数理想平移、对偶格包含以及最终 word facts。

**旧路线为何不足。** 生成元结论不能直接冒充全格结论；逐素点任取局部标量不构成唯一全局平移格；实值 `sg` 不能直接作为整除子；阿基米德范数界不等于有限素点的对偶包含；wordwise 一致也不能自动摊销外层 `O(sqrt x)` 塔。

**结构线索。** `CutUp + Pt tie + span_induction` 把生成元 valuation 编译到 `Nu`；有限支撑的 `floor(sg)` 产生 `shiftIdeal/shiftLat`；同一 pairing identity 和 height-one 分解把所有局部非负 valuation 合成为全局 `dualLat` 包含。源码活跃链明确为 `adm2 -> val2AllAtRF -> divClausesR_of -> wordFacts -> linkDIVt`。

**候选到定理的证伪过程。** 逐项删除 `CutUp`、tie、有限支撑、局部目标描述或 pairing identity 都使桥断裂；保留 `Bk=0` 独立分支避免 `log 0`；将 floor 舍入误差留在格对象之外；区分两次常数 28 和四类供应者收费，排除重复记账及未使用 `third_descent_inequality` 的伪改进。

**最终沉淀。** 生成元 valuation 编译器、有限除子平移、valuation-to-dual-containment、exact-mean majorant、coordinate-to-word compiler 和按供应者类型收费的预算。新工具是把解析 theta 增益编译成同一 Dedekind 格上的离散整除证书。

**证据缺口。** 编译器链可重构；`adm2` 本身的发明、theta/base-change 供应和外层塔摊销不可由本包重构。编译与深层供应闭包开放。

## 8. II2：平均 Bost 斜率与 frame defect

**初始障碍。** 有限素点指数、共轭无限地方 Gram 损失、trace-dual 域平移和 frame defect 必须进入同一商度量与 determinant line；目标是平均斜率，而逐 HN 步最坏界会吞掉增益。

**旧路线为何不足。** 非饱和商会把 torsion 收两次；有限处 Smith 基与无限处 Hadamard 基若无共同 determinant line 就不能抵销；把 `v` 和 `star(v)` 分开估计丢失乘积公式；把 trace dual 当 Euclidean dual 丢掉 different/discriminant；逐方向重复收 HS energy 得不到平均改进。

**结构线索。** `lemmaRb` 强制在共轭地方对上做 quotient determinant Cauchy--Schwarz，并用同一参考 Gram 的乘积公式消掉基变换；有限 HN 极值证书使阈值子对象真实达到；corank 分布再经 layer cake 把一个 frame-energy 预算摊到所有坏方向。

**候选到定理的证伪过程。** 非 primitive 全秩像暴露有限指数，非饱和商暴露 torsion 重收费；分离共轭地方和分离基均产生 determinant mismatch；将 affine shift 置零破坏 dual polygon；将 frame defect 插入 base slope identity 或每步重复收费，均被 charge ledger 拒绝。

**最终沉淀。** saturation-first 商度量、paired quotient covolume、affine trace-dual polygon、有限 HN 极值器和 threshold/corank/layer-cake 平均法。核心范式是“先保持同一 determinant object，再用分布函数控制平均值”，不是累加最坏斜率。

**证据缺口。** II2 垂直路线可重构；II1 平移格、II2 determinant line 与 II4 frame metric 的同对象桥仍开放。最初如何发现 `lemmaRb` 的历史过程不可重构。

## 9. II3：阿基米德高度预算

**初始障碍。** 21 类局部、终端、covolume、例外地方、frame 和全局均值条件必须在一个共同阈值下作用于同一 metric frame；若先逐项取绝对值，主有限/无限贡献无法消去。

**旧路线为何不足。** 分别存在的 `KerSide` 与 `LastSide` 阈值不能直接合并；embedding 平均与无限地方平均不是无因子相等；逐地方独立缩放会改变目标均值；把终端 pairing 当内部边再收一次、或把主项藏进误差包，都会扩大最终指数。

**结构线索。** `exists_htNums_of_kerSide_lastSide` 是共同阈值合并门；totally-complex 情形的 `meanEmb_eq_meanLog` 暴露复地方因子 2；`exists_cu` 用一个公共标量同时保留所有点态 majorant 并强制精确对数均值。最终装配中 `pq*w*logOm` 主项先代数抵销，之后才进入误差吸收。

**候选到定理的证伪过程。** 检查器排除独立阈值拼接、漏复因子 2、逐地方 correction、不同 frame 上的同均值替换、未调用 `third_descent_inequality` 的伪信用和 cancellation 前取绝对值。每类费用只保留一个 owner，并检查最终 `60*ce` 缩放没有第二安全因子。

**最终沉淀。** 共同阈值高度记录、metric frame transport、embedding/place 精确平均、共同 exact-mean correction、cancellation-first budget 和唯一收费点。新范式是“先局部支配，再全家族共移以恢复精确均值；先消主项，再估残差”。

**证据缺口。** 活跃消费者与正规化机制可重构；21 个深层供应者尚未全部对账，编译/公理闭包开放。机制最初形成的历史顺序不可重构。

## 10. II4：相对迹与 frame

**初始障碍。** 轨道积分的绝对收敛/有限性、相对迹主项、有限处局部密度、无限处 frame energy 和家族级衰减属于不同证据等级；固定对象常数不能偷偷进入家族指数。

**旧路线为何不足。** `QUAL-FINITE` 不能升级为 `QUANT-RATE`；不同 word 的消去不能推出相同 word 的正半定主项；独立 Haar 重缩放会留下全局标量；Euler density 与能量归一化不能合并；一个 `linkS_concl` 也不是同时控制所有 projection 的单一 majorant。

**结构线索。** provider graph 将 `MajPtC + CountC` 只送到绝对收敛，而量化率还需 family/tower 参数绑定。相同 word 的 PSD pair、不同 word 的 cancellation、product-one 测度运输和平方根能量缺陷形成四种不可互换的 provider。有限 rescaling 模型与 rank-charge lint 暴露重复收取 `duS/Dstar`、pair degree、`Kpl` 和局部密度的错误。

**候选到定理的证伪过程。** 逐项拒绝从固定对象 `M` 推家族指数、从有限 Levi 计数推 uniform rate、从异 word 消去推同 word 主项、无 product-one 的测度重缩放、把 II2/II3/III2 frame 按名字合并，以及把 open-input transformer 报告为无条件定理。

**最终沉淀。** provider typing、`QUAL_FINITE/QUANT_RATE` 双层接口、一个局部 majorant 对多 projection、同步多供应者记录、product-one measure certificate、平方根 frame-energy 缺陷和 rank-charge lint。它把相对迹方法整理为“定性合法性与家族定量率分层”的框架。

**证据缺口。** 供应类型和直接链可重构；family-rate leaves、active family binding 与编译闭包明确开放。原始数学发现过程不可重构。

## 11. III1：Selmer—obstruction 家族计数

**初始障碍。** I3 只给 `dim Selmer - dim Ob = defect`，还没有把维数差变成实际方程、有限特征零点和统一的 `CountV`；抽象维数计数也不自动产生可消费的关系。

**旧路线为何不足。** 裸维数泛函若不实现为 square-zero lifting problem，就不能约束 kernel ideal；不加 frame/marking 会保留共轭和 torus gauge；用两个无关数分别控制模长与迹分离 valuation，无法进入同一个最终预算；宿主出现后再选指数失去家族统一性。

**结构线索。** `exists_relations` 的反证路线把非注入 obstruction functional 因子化为 graded small extension，分别解 tame、`d`、`u` 三种局部 lift，再由 universality 给 section、由最小坐标迫使原非注入映射注入。`Abs.coord_count` 同时返回一个 `V` 控制模长和迹 valuation，显示“同一见证”是最终消费者真正需要的结构。

**候选到定理的证伪过程。** 排除只做维数计数而不造 lift、造了 square-zero quotient 却不导出 injectivity 冲突、混并三个局部分支、丢 marking/gauge quotient、使用两个预算见证、越过固定 defect 权窗和 post-host 选指数等候选。有限 defect 模型逐值验证 bulk cancellation。

**最终沉淀。** `FramedDefectCertificate`、构造性关系界、functional-to-square-zero-lift 反证、固定 defect 窗、orbit-normalized 点选择、`OneCotangentBudget` 和 pre-host 统一指数。新范式是把 Euler 维数差编译为实际代数关系和共享算术预算。

**证据缺口。** 消费链与反证骨架可重构；更深局部 lift 和 I3 供应者不在本包重做，编译闭包开放。原始灵感的时间线不可重构。

## 12. III2：几何—余体积塔

**初始障碍。** component 几何估计、row/cover 比例、饱和格、Petersson/Gram 度量和跨 cover descent 必须在同一链索引 determinant line 上组合；固定 cover 有界不等于整个塔统一有界。

**旧路线为何不足。** 不同 compactification/model 的 top-Chern 或 volume 不能直接相等；componentwise 度、秩、高度和平均归一化不能裸相加；每层独立 determinant line 会破坏共同核/联合注入；把局部损失乘塔长或忽略 bad-rank polynomial loss 会重复收费或失去吸收。

**结构线索。** 现有因果链反复出现“component estimate -> finite-component mean -> row/cover -> covolume consumer”，而失败表显示所有错误都落在四类对象键漂移或量词后置。对比固定 `CovolumeBoundOfX` 与缺失的跨链实例，直接暴露 `ChainCompositionCertificate` 是闭合所缺的对象，而不是再加一个逐层不等式。

**候选到定理的证伪过程。** 逐项登记 model identity mismatch、`dg/binT/lenT/component-average` mismatch、格/metric 漂移、共同核、停滞和 absorption failure；拒绝用乘积公式消掉不同 determinant object 的换基，也拒绝把这些失败自动解释成 symmetry。

**最终沉淀。** `NormalizedGeometryLevel`、量词先行的 cover estimate、`OneBudgetCovolumeAssembler`、链索引 determinant-line 纪律和开放的 `ChainCompositionCertificate`。其范式是“跨层组合本身必须有定理级证书”，不能由逐层正确性拼接代替。

**证据缺口。** 方法论缺口可重构，但候选发明史不可重构。`ChainCompositionCertificate` 尚无实例，cross-cover 同一 determinant line、`m(X)/L3` 联合摊销、深层 published leaves 与编译闭包开放。

## 13. III3：Galois/局部输入忠实性

**初始障碍。** 全局 cusp、局部表示、`algNorm sigma`、局部 Langlands 参数、away-`l` WD、above-`l` p-adic Hodge 对象和 spherical/Iwahori 分支必须在同一个对象键上运输；顶层三字段记录可能掩盖深层文献边界。

**旧路线为何不足。** wrapper 名称不能证明它投影了某字段；raw `sigma` 不能替代 `rc(algNorm sigma)`；spherical 与 Iwahori、`wdOf` 与 `wdAt` 不能互换；有限条 Frobenius trace 或去掉 `mono0` 后的等式不能无条件升级为完整表示相等。

**结构线索。** 35 文件 closed-Frobenius 子树呈现稳定链：联合迹逼近 -> 闭 crystalline/de Rham 模型 -> 有限 Breuil--Kisin 坐标 -> Acris/Bcris 算子 -> 所有 Weil 幂迹 -> `ClosedPhi`。逐 wrapper 源码检查还发现有的参数只被接收而返回既有 strong row，说明“字段投影”必须由实际 body/consumer 证明。

**候选到定理的证伪过程。** 对每个 local-global square 锁定 `LocalObjectKey`，分别检查 away/above、spherical/Iwahori、normalization、coefficient place、decomposition bridge、`mono0` 和 purity shift；排除把顶层 record 实例化等同于所有 `LitLoc/LitAut` 已内部证明，以及把 source read 等同 compiled/axiom closure。

**最终沉淀。** 发布输入证书、正规化键控的局部对象、分支化 local-global compatibility、所有幂迹的稠密测试对象恢复，以及逐字段 hypothesis-use ledger。新工具是“每个运输方块都携带同一对象键和实际假设使用表”。

**证据缺口。** 内部 closed-Frobenius 与直接适配器可重构；深层 Clozel/Caraiani/LLC 等数学输入、逐字段传递依赖、编译证明项和公理账本开放。真实发现时间线不可重构。

## 14. Jacquet—Shalika 与自守刚性

**初始障碍。** 严格低秩与等秩需要不同解析机制；共同见证必须共享测度、加性特征、cutoff 和归一化；局部 Satake 界、Euler 分解、极点、所有幂和与 base-change self-twist 还要保持分层。

**旧路线为何不足。** 两个独立 kernel 不能冒充 common witness；低秩正 kernel 与等秩正交性分支不可交换；未先 unitary normalization 不能用局部界；Euler 分解若无 regular factor 非消失不能传极点；有限多个幂和不足以推出 permutation matching；解析 mismatch 也不是 self-twist。

**结构线索。** 源码把 `k<m` 送入 `KLt1/KLt2`，把 `k=m` 送入 `KEq1/KEq2+ORT+KY`，两支最终汇入 `rspole_of`。另一条 `Common0 -> absolute_rigidity_of_common` 使用所有局部幂和及逐点移除，显示极点机制与有限集合刚性是相接但不同的两层。

**候选到定理的证伪过程。** 逐项检验 measure/Whittaker 同步重缩放、分支 rank guard、unitary Satake bound、regular factor、all-power relation 和 base-change alternative；拒绝把 common matching 失败改名 self-twist，也拒绝用 67 文件目录计数覆盖外部 SmoothVector、local bound 或 absolute rigidity 供应者。可疑历史命名经 proof body 检查被判为假阳性。

**最终沉淀。** `NormalizedAutomorphicPair`、`CommonKernelWitness`、rank-branch certificate、`RankinSelbergPoleCertificate`、`FinitePowerSumRigidity` 和显式 `BaseChangeAlternative`。范式是“严格分支、共同见证、极点与正交性、有限幂和刚性、失败替代项”五层分离。

**证据缺口。** 直接源码分支可重构；外部 published 输入、41/42 smooth-vector 账本、编译和公理闭包开放。原始解析构思的发现史不可重构。

## 15. Theta—base change—induction

**初始障碍。** theta 构造不仅要有协变性，还必须同时给 smooth、moderate growth、nonzero、cuspidal 和 local component；可解扩张又需分解为 prime-degree steps，并在每步运输附着、无穷型、character、局部支撑和坏地方集。

**旧路线为何不足。** 只有形式 theta kernel 不能自动产生非零 cusp 表示；直接跨越整个可解扩张会丢失局部正规化和严格进度；若 failure alternative 不保留显式 self-twist/symmetry，诱导会循环；只检查一个 Hecke 特征值不足以认证局部匹配。

**结构线索。** 源码自然分成二次链与 prime tower：前者要求六类 theta constructor 义务，后者在 prime-index normal subgroup 上严格降低剩余度数。`FailureImpliesSymmetry` 把构造失败变成有类型的 twist/symmetry，再由独立排除证书推进，而不是把失败吞掉。

**候选到定理的证伪过程。** 对 theta 候选逐项检查 action、光滑、增长、非零、尖性、局部成分，任一缺失都不升级为自守对象；对 tower 候选检查 degree 严格下降、rank/weights/bad-set/character/local support 运输；对 failure 分支检查 symmetry 类型与排除证书，避免循环和伪成功。

**最终沉淀。** `ThetaKernelConstructor` 六义务接口、`PrimeTowerStep` 状态运输、strict-decrease invariant 和 `FailureImpliesSymmetry`。新范式是把函子性证明写成“构造器合同 + 单调塔状态机 + 显式失败替代项”。

**证据缺口。** 接口和直接链可重构；published theta/SMO/LLC/CM induction 供应者、全塔单表、深层解析常数与编译闭包开放。有限/形式检查器能确认锚点，不能重构原创数学发现过程。

## 16. 跨层 determinant—slope 包

**初始障碍。** II2、III2 和实地方 covolume 链各自正确并不保证它们作用于同一个饱和格、商度量、primitive exterior line 和 cover filtration；跨层组合最容易重复收有限指数、Gram、域平移、frame defect 与 descent energy。

**旧路线为何不足。** 抽象向量空间同构不保度量；每 cover 单独 determinant line 不能支持联合注入；有限处与无限处用不同基无法做乘积公式抵销；逐层乘局部损失会把一次费用放大为塔长费用。

**结构线索。** 横向比较 II2/III2 ledgers 后，所有合法运输都能压到同一链：饱和子模 -> 正交商 -> primitive determinant line -> finite index/Gram -> arithmetic degree/HN -> row/cover covolume。失败案例也统一成“对象不 primitive、不 saturated、metric 漂移、quantifier 后置或费用重复”。这是跨包比较暴露的结构，而非单一原证明中的有限实验。

**候选到定理的证伪过程。** 非 primitive 像、非饱和商、分离基、零中心 trace dual、row-dependent 常数、漂移 metric 和层数乘法分别作为反例类型；只有满足一个 rational subspace、一个 saturated lattice、一个 based determinant line 和唯一收费点的候选才进入统一接口。

**最终沉淀。** `SaturatedDeterminantSlopeTower`、once-paid budget graph、affine duality、联合能量摊销和跨层 same-object 纪律。它是从多个证明提炼出的新框架：证明组合前先证明“这些收益和损失确实属于同一 determinant object”。

**证据缺口。** 这是回顾性抽取，历史发现路径不可重构，也不存在唯一的“揭示实验”。tower-length substitution、chain identity、compiled/axiom closure 和 Schanuel 候选复形上的同对象实例均开放。

## 17. V1：kernel、陈述与导出验证

**初始障碍。** 编译成功、kernel 接受、定理名匹配、规范化陈述匹配、公理闭包和可复现导出是不同命题；大构建还可能因调度/内存失败而无输出。

**旧路线为何不足。** `sorry` 扫描不能替代 kernel；无顶层 `axiom` 文本不能替代传递公理切片；单一 checker 不是独立 replay；源码 hash 不是 `.olean`/export hash；OOM 不是数学反例；外部成功也不等于本地复现。

**结构线索。** 外部导出记录将同一 artifact key 绑定到 175,187 模块、61.57GB export、五个精确陈述、统一三公理闭包及四个独立 checker；本地两次 broad build 只产生资源失败证书。扫描器曾把结构字段 `axioms` 误报为公理声明，提供了具体 parser false positive。

**候选到定理的证伪过程。** 逐层加入 commit/file hashes、工具链/Mathlib revision、全编译、导出 identity、规范化陈述、精确公理、reference checker、多 kernel replay 和 byte identity；任一缺层都只保留较弱结论。资源失败单独记录 command、并发宽度、峰值、进度、退出和缺失输出。

**最终沉淀。** 六类可复用证书和 `KernelSemanticSeparation`：可复现源码、导出同一性、公理闭包、多 kernel replay、资源失败、kernel/陈述/语义/方法论四层分离。新工具链把“证明结论已核验”与“证明机制已理解”明确拆开。

**证据缺口。** 验证层的实验路径可重构；这五个定理的数学发现史不可由 V1 重构。本地完整复现、精确证明项边表以及 1,478,243 常数的人类语义解释均不可重构或仍开放。

## 18. End-to-end assembly：端到端装配

**初始障碍。** 分支局部闭合不推出全局 RH 路线闭合：同名对象可能正规化不同，阈值量词可能依赖未来宿主，费用可能跨分支重复，顶层 theorem 也可能只把开放假设包装起来。

**旧路线为何不足。** 画一个模块 DAG 不能证明 supplier body、同对象运输或公理闭包；把所有分支输出接到记录字段不能证明字段已实现；分支各自选择常数后再取最大值，若缺少统一有限性和依赖顺序，仍然是量词错误。

**结构线索。** 汇总 17 包时，反复出现四种装配断裂：缺 supplier edge、object-key mismatch、charge duplication、quantifier inversion。将这些断裂写成 typed provider graph 后，才可区分“结构上已有顶层接口”与“传递供应、编译、公理仍开放”。这里的线索来自跨包对账，不是单一有限数学实验。

**候选到定理的证伪过程。** 逐项拒绝：顶层 theorem 只消费 assumption record、隐含 adapter 无语义账本、同一损失由多个分支收取、局部阈值在宿主之后选择、source wiring 报作 compiled closure、开放 branch 被当成 closed。所有开放边必须保持显式 `open`，不能用“已有名字”填平。

**最终沉淀。** 全局 causal graph、global object-normalization graph、quantifier/constant flow、typed assembly interface、分支失败证书与统一开放叶清单。其新范式是“端到端证明是一份同对象、同量词、同预算、同证据等级的组合证书”，而非定理清单的串联。

**证据缺口。** 这是事后装配审计，原创发现顺序不可重构，也没有唯一揭示实验。全部传递 supplier、external compiled dependency graph、exact axiom slices 和若干 analytic/geometric integration edges 仍开放，因此本包不构成独立 RH/GRH 完成声明。

## 19. 不能重构的发现分支清单

以下内容不能从现有 18 个资产包可靠恢复，必须有提交历史、研究日志、失败草稿或作者说明才能补写：

1. 18 个机制各自最初的灵感来源、先后顺序和被放弃候选的完整集合；
2. B、跨层 determinant—slope、端到端装配三包本质上是回顾性抽取，不能伪装成原证明的发现史；
3. I1 的 gamma 核阶数与常数最初如何试出，I4 常数 30 与“两素数”设计的最早来源；
4. II2 `lemmaRb`、II3 exact-mean correction、III1 square-zero 反证首次形成时的中间失败版本；
5. Jacquet--Shalika、theta/base-change、III3 深层 published 数学供应者的原创发现过程；
6. 外部编译导出成功环境中未随资产包保存的完整命令、资源曲线和逐 checker 运行日志；
7. 尚未闭合的 compiled edge、exact axiom、deep supplier、same-object、family-rate、tower-amortization 和 chain-composition 分支；
8. 任何把现有方法直接升级为 Schanuel 证明工具链成熟性的结论。现有资产说明了可迁移候选与拒绝条件，但没有给出 Schanuel 专用的同对象实例和闭合定理链。

## 20. 跨包提炼：不是一个结论，而是六类方法论资产

18 包共同沉淀的不是单一 RH 结论，而是六类可复用研究能力：

1. **弱输入的结构化放大**：I1 的单侧窗口、I2 的稀疏 Fourier 支撑、I3 的 bulk cancellation；
2. **局部到全局的编译器**：II1 的生成元 valuation 到全格对偶包含、III1 的 Euler defect 到实际关系与点计数；
3. **同对象正规化**：II2/III2/III3 和 determinant—slope 包要求所有收益与损失留在同一格、度量、局部参数或 determinant line；
4. **先消去后估计、一次收费**：II3 的主项抵销、II2 的 layer cake、II4 的 provider typing 和全局 charge ownership；
5. **有进度量的构造状态机**：I4 的 pre-host simultaneous witness、theta/base-change 的 prime tower 与 failure-implies-symmetry；
6. **形式可信度分层**：B/corpus/V1/end-to-end 将 source、consumer semantics、compiled term、axiom closure、statement identity 和 methodology integration 分开。

对超越数论真正可测试的下一步，不是继续罗列类比，而是为候选 Schanuel 复形逐项构造：同一饱和整数对象、同一阿基米德度量、有限缺陷表、一次收费预算、严格进度量，以及可被有限反例和形式检查器主动证伪的接口。
