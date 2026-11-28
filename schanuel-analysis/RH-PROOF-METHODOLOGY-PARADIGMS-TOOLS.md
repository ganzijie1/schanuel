# RH/GRH Lean 全证明：方法论、范式、新思路与工具综合地图

日期：2026-11-25

## 0. 文档定位与证据标签

本文整理整个 RH/GRH Lean 证明工程所呈现的证明架构、数学方法簇、形式化范式和跨领域工具。它不是上一篇 `RH-TO-SCHANUEL-TRANSFER-2026-11-25.md` 的替代品：上一篇只回答“哪些部件能直接接到当前 Schanuel 瓶颈”；本文回答更宽的问题：“这个超大型证明整体创造、组合和验证了哪些方法”。

这里的“整理证明成果”明确不是只摘录最终结论，也不是只列出若干关键引理。每个证明模块都必须同时记录四件事：它在全证明中的输入输出角色；使该步骤成立的可复用机制；不能推广的边界和已经失败的替代路线；最终沉淀出的引理范式、形式化接口、计算工具或高度账本。只有分析、算术、自守、几何、斜率与形式化验证各层通过显式接口连成整图，才算完成这一模块的方法论整理。

逐层资产与完成缺口另见 `RH-METHODOLOGY-ASSET-REGISTRY.md`；该登记表把结论核验、机制理解、迁移资产和全局集成分成四条独立状态轴。

为避免把不同强度的证据混在一起，全文使用四级标签：

- **V（kernel-verified）**：发布工程的导出对象已经外部完整编译、内核复核，并有精确公理闭包；
- **M（mathematically audited）**：工作区审计已经读到相关证明体，并对主要数学语义、假设使用和关键步骤作了人工核对；
- **L（ledger/interface only）**：已定位在真实 proof-term 或顶层链中，接口和一部分实现已读，但传递依赖的数学审计尚未完成；
- **H（heuristic transfer）**：跨领域迁移启发或拟议的新范式，不是该工程已证明的定理。

一个顶层定理可以同时是 V 而不是完整 M：内核验证说明形式对象成立，M 还要求确认定义与数学叙述的忠实性。反过来，一个局部有限维恒等式可以是 M，即使本机未重新编译整个 175,187 模块工程。

## 1. 全证明的宏观架构

### 1.1 顶层逻辑流

五个 RH/GRH 导出围绕同一个核心对象 `UpperTheory.EveryCharacter` 组装。主数据流可压缩为：

```text
假设存在临界线外零点
  -> 修正 Riesz/素数和的 Mellin-Laplace 变换出现极点
  -> 单侧窗口 Landau 原理给出窗口下界障碍
  -> 对所有角色构造统一窗口上界 VWin
  -> 两者冲突，排除半平面中的零点
  -> 借助函数方程得到 RH 与 Dirichlet GRH
```

其中最难的部分不是最后的复分析反证，而是 `VWin` 的构造。其内部又是一个多层局部—整体系统：

```text
有限角色/素数精确平衡
  -> Count I/II/III/IV/V/Vs/Z 分支估计
  -> SumIn / SumOut
  -> PointHV
  -> ThmHV + ThmBab + ThmBc
  -> VWinAt chi 401
  -> EveryCharacter
```

`EveryCharacter` 最终经 `Formalism.VW.rh_of_every` 进入 `riemannHypothesis`。这条顶层逻辑和五个导出对象属于 V；各分支的语义审计强度不同，需按下文分别标记。

### 1.2 三条承重主干

全证明不是单一技巧，而是三条主干在 `VWin` 汇合。

1. **解析主干**：极点、Laplace 高阶导数、gamma 核窗口集中、零点几何与函数方程。
2. **算术计数主干**：角色正交、素数局部分型、Galois 表示、变形环、Selmer 群、Poitou--Tate、Euler 特征和均匀计数。
3. **自守—几何主干**：theta lift、基变换与自守诱导、迹公式、Satake/Whittaker、period 整除、格斜率与余体积。

证明的新颖性主要来自“让三条主干使用同一个可迭代、可正规化的算术数据包”，而不是把三个独立黑箱结论简单相加。

### 1.3 最终开放文献记录的实际规模

顶层 `OpenLiteratureStatements` 只有三个字段：两个相同的 Galois row 和一个 local Langlands existence。最终构造用工程内部的
`galoisLocalGlobalStrong_recParameter`、`UpperTheory.Zero.LLC.recTExists`
填入，而不是留下一个包含数百条文献公理的记录（M）。

这给出重要工程经验：应追踪“最终实际投影了哪些字段”，不能由记录名称或 import 数量推断开放假设规模。

## 2. 解析方法簇

### 2.1 单侧窗口 Landau 原理（M）

经典 Landau 原理常以全局绝对值控制出现；这里使用更弱而更灵活的单侧窗口条件。对任意足够小损失和任意起始尺度，只要求以后存在窗口 `[U,(1+delta)U]` 以及非负 majorant `R`，满足 `g<=R` 和加权积分上界。

证明结构是：

1. 选择实采样点与高阶导数阶数；
2. 利用 gamma 核的大偏差，把窗口外质量压到指数小；
3. 将窗口 majorant 变成 Laplace 变换高阶导数上界；
4. 在局部有限极点集里避开有限个等距纵坐标，使最近极点唯一；
5. 用主部渐近得到更大的导数指数底数；
6. 比较上下底数产生矛盾。

实极点通过正留数避免抵消，非实极点通过纵向平移隔离主部。其普适范式是：**不追求全域控制，只在可自由选择的稀疏窗口中制造足够强的高阶测试核**。

迁移启发（H）：在小值问题、谱隙、动力系统或生成函数中，可把“所有尺度都好”降为“任意起点后存在一个好窗口”，再用集中核对准该窗口。

### 2.2 极点隔离而非粗略最大模（M/H）

证明显式排除有限个“两极点等距”的参数，从而得到唯一最近奇点。这个步骤看似初等，却解决了主部相消问题。一般范式是：

```text
局部有限障碍集
  + 一维可调参数
  -> 避开有限退化集
  -> 唯一主导项
  -> 定量下界。
```

它可迁移到行列式主项、谱颜色选择、鞍点法和多图表 Pluecker 覆盖，但迁移本身为 H。

### 2.3 截断、核集中与误差的模块化

`landau_tails`、`landau_window_ineq`、`landau_nearest`、`landau_pole_asym` 分别负责核尾、窗口、几何和局部渐近（M）。这种拆分使“分析估计错了”可以精确定位到核质量、变换微分、奇点选择或最终增长比较，而不是埋在一个大反证中。

### 2.4 解析延拓的契约式组织（L/M）

Rankin--Selberg 和 Hecke L 分支把 Mellin 展开、Euler 因子、延拓、非消失与极点备选拆成命名契约。审计已读完 `JacquetShalikaRigidity` 目录的 67 个文件及其主要几何/分析实现（M），目录外 published inputs 与更深传递依赖仍有 L 边界。

### 2.5 Linnik、零密度与例外零的分工（M/L）

Linnik 分支不是把“素数分布”当一个黑箱使用，而是把它拆成：显式公式、零密度均值、零排斥、例外实零分支和最终算术级数中的素数存在性。其方法论价值在于把异常零单独建模：普通零由平均密度吸收，唯一可能的大异常由 Deuring--Heilbronn 型排斥产生额外补偿，最后在同一显式公式里合并。

Hecke L 的 entire/nonzero、partial continuation 与 Dirichlet L 在一处的对数导数也分别形成独立字段。工作区顶层账本已把这些字段的直接语义链标为闭合，但其全部底层通用复分析声明尚未逐常量 reconciliation，因此记作 M/L。

普适范式（H）：不要用一个均匀粗界同时处理正常谱和极少数异常谱；将异常对象分类、证明其唯一性或低维性，再用它对其余对象产生的排斥效应补偿。

## 3. 有限调和分析与精确平衡

### 3.1 `ASK - MAIN = De` 的有限 Fourier 身份（M）

这不是渐近式，而是有限、精确的角色恒等式。方法链为：

1. 在有限阿贝尔群上展开角色平均；
2. 用 Pontryagin 对偶正交性把 Fourier 和变成 Frobenius 陪集指标；
3. 把素数幂分成 split、unramified inert 和 distinguished ramified 三类；
4. 用 von Mangoldt 支撑重排有限和；
5. 单独处理 trivial character 与 colour character；
6. 用 CM half 与其补集的 partner 双射收集对数项。

最敏感的系数二、ramified 项、截断端点、colour mode 符号和 partner 重数均由独立引理承担，并有一套旧实现作为源码交叉核对。

这里至少有三种逻辑独立的 factor-two：全群相对 CM half 的正规化、unramified inert 的局部陪集/惯性重数、distinguished ramified place 的二元惯性群。数值恰好同为二不能互相代替证明。ramified cutoff、colour 符号、partner fibre multiplicity 和对数展开的正性条件也必须作为不同的 typed anomaly 保存。

### 3.2 稀疏 Fourier 支撑作为降维器（M/H）

CM half 补集的 Fourier 变换只支撑在平凡角色和一个 distinguished colour character 上。因此一个本来涉及所有角色的修正项压缩成两个 mode。

普适范式（H）：设计一个具有少数 Fourier mode 的组合对象，比逐个控制所有角色更强。对多颜色系统，复杂度是 `|union_i supp Fourier(c_i)|`，再除去 twist 识别，而不是颜色个数。必须证明 exceptional packet 在允许的 twist 下封闭，并为每个 ramified/endpoint orbit 附加独立修正。它可用于编码对称性、符号分区、谱选择子和组合筛法。

可迁移接口是 sparse Fourier selector contract：给出有限群、颜色权、经认证的 exceptional support、局部类型包和受控 fibre transport；逐项证明 support 外消失、support 内精确系数、群基数正规化、局部异常表及 fibre multiplicity，输出“显式 main packet + 至多支撑并集大小的异常包”。

### 3.3 先局部分型，再全局平均（M）

每个素数类型先被精确计算，之后才做角色平均和渐近估计。这防止局部异常被“平均误差”掩盖。该顺序同样出现在 Satake、局部 Galois 和有限处格指数中。

证据边界：上述有限身份、稀疏两模支撑和局部异常处理已由两条源码实现交叉支持，状态为 M；但 54 模块/883 声明是 import 账本，不是 `ch_balance` 的最小 compiled proof slice。该 theorem-specific constant/axiom closure、旧 `PChain`/Landau/slope 冗余剔除及从 `De` 到后续 family estimate 的 compiled 非循环路线仍未闭合。

compiled 索引现已把 `Deduction.ch_balance` 定位为节点 `1478030`、模块 `13370`，并将 20 个源码直接承重候选逐一匹配到 compiled 节点。源码方向也确认 `ch_balance -> ch_core`，而 `ch_top` 从 raw `ASK/Main` 独立供给上界且不导入 `ChBalance/ChCore`。但发布工作区缺少 128.6 MB edge table；本地虽有 Lean `v4.33.1` 可执行文件和源码，现有缓存却没有 `ChBalance.olean`，在低内存策略下尚未重建其宽 import 闭包。因此这 20 项只是 direct named manifest，不是传递闭包或最小切片，`PChain`、旧 Landau/slope 与旧 Balance 也只能称 import-level 冗余候选。

## 4. 计数、变形环与上同调工具箱

### 4.1 多分支计数而非单一大筛（L/M）

`CountI/II/III/IV/V/Vs/Z` 按残余表示、局部形状、例外角色和变形类型拆分。`SumIn` 与 `SumOut` 再分别处理内外集合，最后由 `PointHV` 合并。其范式是：

- 先为每种退化机制建立最合适的几何或上同调模型；
- 最后只在统一指数层合并；
- 不要求一个估计同时适应所有局部类型。

顶层组合为 M，部分深层供应器仍是 L。

### 4.2 `CountV`：把变形空间变成有限点计数（M/L）

`CountV` 从 host frame 和三维 universal deformation 出发。抽象计数定理选择适应权重的坐标系，控制切空间和原点，把变形环写成加权形式幂级数环的商，构造有限可分的 characteristic-zero 点族，再用 trace-difference 坐标的赋值和 Selmer 长度约束点数。

这里的新范式是：**不直接数表示，而是选择一个能检测不同表示的坐标，把全局点数转成一个坐标的总赋值，再由切空间/阻碍空间控制该赋值。**

迁移启发（H）：适用于模空间中的有效点计数、p-adic 解族、代数统计模型和有限精度可辨识性。

### 4.3 局部 Tate 对偶与局部类域论（M，深层基础仍有账本边界）

审计跟踪了以下完整方法链：

- 把数域分解群与 `Q_p` 有限扩张的绝对 Galois 群作双连续等价；
- 通过共同的本原单位根核对 cyclotomic character；
- 用 Kummer cup、局部 norm group 和局部 invariant 构造完美配对；
- 用 Lubin--Tate 层控制单位过滤，用 unramified 层控制赋值方向；
- 用 Hilbert 90、正常整基与完备单位过滤计算 Herbrand quotient；
- 将一般有限模嵌入 coinduced `Z/n` 模，借 Shapiro 与长正合列做 devissage。

这些不是一句“调用局部 Tate 对偶”，而是把等价、配对、有限性与自然性逐层实现。六个进入 `CountV` 的上同调字段已标记为 source proof chain closed（M），其最底层 Mathlib/代数闭包/拓扑声明的逐常量语义总账仍未完成。

### 4.4 全局 Euler 特征与正规化 Poitou--Tate（M/L）

全局部分组合：限制分歧 Galois 群、局部条件、紧支撑上同调、Sha/Kummer、S-unit 与 S-class group、局部完美配对及交换符号。正规化 Poitou--Tate 不只给抽象长正合列，还核对局部不变量、corestriction、有限基数和配对的非退化性。

普适范式：**把“全局维数公式”实现成局部条件的可加预算；每个局部修正必须能在 exact sequence 中被追踪。**

### 4.5 阻碍空间的 framing（M/H）

工程多次通过加入 frame、标记局部数据或规范坐标来消除自同构，使变形问题从 stack-like 对象变成可计数代数对象。迁移启发（H）：在任何具有 gauge symmetry 的有效计数问题中，先 framing，再做 Jacobian/长度/行列式估计。

`CountV` 的深层实现进一步给出一个可复用的边界消元模板。局部条件不是事后附加的不等式，而是直接写进 framed mapping cone：全局 `Z1`、局部 `Z1/ZL`、framed obstruction quotient、全局与局部 `H2` 组成显式六项正合链。Euler 特征使共同 cochain bulk 成对抵消，留下

```text
dim Selmer - dim Ob
  = global H1-H2 + sum(local H2-local Z1+local ZL).
```

这里的“统一 Selmer 界”不能理解为 `dim Selmer(j)` 或 `dim Ob(j)` 各自有 family-independent 绝对界。源码证明的是精确相对恒等式

```text
dim Selmer(j)-dim Ob(j)=defect(j),
defect(-1)=-1,  defect(1)=defect(2)=1,  其余为 0。
```

Selmer 提供切变量，`Ob` 控制关系数；两者都可以随 moduli bulk 增长，但在加权呈示中以相反符号出现并相消。统一性真正依赖的是固定三维权重表、有限异常局部条件和剩余 defect，而不是变形环环境维数本身。

关系数目的上界也不是抽象维数估计。若某一权重关系空间大于 `Ob(j)`，有限域对偶选择一个杀死阻碍类的非零泛函；该泛函被实现为一个真实的平方零小扩张，coboundary 修正把 set-theoretic lift 变成满足全部局部条件的表示，最后与普适环的极小性/截面性质矛盾。可迁移范式是：

```text
关系空间过大
  -> 对偶泛函避开有限 obstruction
  -> 构造实际 square-zero thickening
  -> 修正局部/全局 defect
  -> 用普适性或极小性排除。
```

失效边界：只有维数等式而没有可实现的加厚、没有 functorial local condition，不能推出关系上界；同样，若 obstruction 随 bulk Hilbert rank 增长，mapping-cone 抵消就没有统一性。对 T4 的迁移要求是把相邻 Macaulay 映射放进同一 framed/Rees mapping cone，使所有 transverse monomial cochains 形成公共可缩 bulk，只让 certificate、系数图册、谱内容和窗口交换子进入 `Ob` 型边界。

外层统一幂来自独立 provider：固定二次 CM 场后，`NumberU3U_s` 先给常数 `a,b`，`hostNumberUE_alt` 显式取 `C_host=2a+1+b+3`，`CountV` 再取 `C_host+1`。这些常数的量词位于 host、tower cutoff、素数、系数环、层数和点族之前；主源码接口层的 noncircular uniform exponent 已闭合（M）。仍开放的是 `NumberU3U_s` 下 automorphy/norm/auxiliary-prime 全声明、Poitou--Tate/Euler/local-duality 深层供应商、机器提取的依赖环检查和完整 compiled closure。

## 5. Galois 表示与局部—整体兼容

### 5.1 Galois row 的构造链（M/L）

顶层 Galois row 经几何 weight-one realization、odd finite seed、congruence、crystalline core、closed-phi/base-change/trace-limit 输入，以及 spherical/Iwahori local-global compatibility 组装。最终 row 是源内构造，不是顶层假设（M）；若干庞大传递子树仍在 L。

### 5.2 闭 Frobenius 数据与稠密性传输（M/H）

一条常见模式是：先在稠密的 unramified/Frobenius 点上比较 characteristic polynomial、trace 或 Satake 数据，再利用连续性、闭性、纯性或刚性扩展到全局对象。

迁移启发（H）：当全局对象难以直接比较时，找一个算术稠密的可计算测试集，并证明“测试数据相等 => 对象相等”的刚性定理。

### 5.3 四局部下降与补丁（L/M）

quadratic-CM patching、四个 local descent 分支、spherical/Iwahori compatibility 共同确保 row 同时满足各地条件。其方法不是要求一个模型在所有地方天然良好，而是允许不同局部模型，再用共同全局表示和兼容图拼接。

### 5.4 Selmer 消失作为刚性引擎（M/L）

在 symplectic rigidity 中，切向 Bloch--Kato 类映入辛 Lie algebra，CM 扭曲后由 adjoint Selmer vanishing 杀掉，再通过显式矩阵映射拉回 coboundary。范式是：

```text
无穷小变形
  -> 伴随表示中的上同调类
  -> 全局 Selmer 消失
  -> 刚性/唯一性。
```

这是一种比直接矩阵计算更可扩展的“上同调杀自由度”方法。

## 6. 自守基变换、诱导与 theta 构造

### 6.1 “构造或自扭曲”二分法（M）

quadratic base change 的核心输出是二分：要么得到所需提升，要么原 cusp form 有 quadratic self-twist。后一分支再由 Frobenius 符号、Schur 引理与限制表示不可约性排除。

这是重要范式：**构造失败不作为无信息失败，而被证明等价于一个高度刚性的对称性；随后用独立局部数据排除该对称性。**

### 6.2 Theta lift 的生成式证明（M/L）

直接实现包含：

- Gaussian/Fourier 算子关系和 Weil 表示；
- theta 重排、fundamental domain、Haar 归一化；
- Fock test vector 的非零性；
- cusp 常数项消失；
- 光滑性、moderate growth、有限 K-type；
- split/inert places 的 Satake 计算；
- irreducible cuspidal constituent 的抽取。

这些步骤展示了一个可迁移的构造框架：从显式核函数开始，分别验证群作用、光滑性、增长、非零性、cuspidality 和局部分量，最后才封装成表示。不能只证明一个形式协变公式便宣称构造完成。

### 6.3 Solvable base change 与 automorphic induction（M/L）

工程把 quadratic、cyclic、solvable 层分别处理，再在 `IndAutLP` 汇合。局部附着、无穷型、几乎处处 unramified、character twisting 和 rank-four tensor data 均通过显式运输，而不是只依据对象名称。

### 6.4 强重数一的“共同卷积向量”反证（M/L）

一条实质路线是：若两表示的几乎所有 Satake 数据相同，则构造共同的非零卷积向量；另一方面，Hilbert 空间正交和 orbital integral 运输要求该向量为零，形成矛盾。这里把抽象强重数一拆成：

- Whittaker/Kirillov 非零 seed；
- 有限处 Hecke annihilator；
- 阿基米德平滑卷积；
- 正交性与闭子空间投影；
- 局部到全局的卷积拼接。

这是“局部共同本征数据 => 全局共同向量 => 正交矛盾”的范式。

## 7. 谱、Satake 与局部表示工具箱

### 7.1 用有限生成元控制整个 spherical Hecke algebra（M）

Cartan double coset 由反单调整数指数元组分类。证明用元组总和和平方和的双重强归纳，表明 minuscule `T_j` 生成所有非负元组；严格次项由 tail-sum majorization 和 Abel 求和控制，再用中心平移覆盖全部整数元组。

因此有限个 `T_j` 本征值决定整个 spherical Hecke character。普适启发（H）：寻找带三角序的有限生成操作，使复杂谱对象由少数基本观测量唯一确定。

### 7.2 Satake 值的显式余陪集计算（M）

`T_j` 双陪集用上三角代表显式枚举；不同性由模 uniformizer 的矩阵元验证；完备性化为有限域 parabolic/frame 计数；q-binomial 恒等式把计数化成带 inversion number 的子集和；最终得到 normalized elementary symmetric polynomial。

范式：**把局部表示论的抽象变换拆成有限域组合计数 + 赋值正规化 + 唯一性。**

### 7.3 Smooth vector 的局部—全局运输（M）

全局 open stabilizer 推出几乎处处 `K_v`-fixed；有限子和与不可约性抽取每个局部分量的非零 fixed vector；intertwiner 保持 Satake 参数。光滑性通过开子群、有限商、Lie chart 导数和 compact averaging 多条路线实现。

### 7.4 谱选择与稳定块（L/M）

迹公式分支通过增加有限测试 places 消灭不满足反演对称的非目标谱数据；稳定主项趋于非零常数，非稳定项由局部 test function annihilation 排除。其普适范式（H）是：**用多个便宜局部筛子逐个杀死坏谱块，而不是构造一个高次数全局投影子。**

## 8. Rankin--Selberg、Whittaker 与迹公式

### 8.1 逐列展开与递归测度（M）

mirabolic/block quotient measure 被构造成平移后的 unipotent measure 的可数和；逐列去除 unipotent 坐标，简单根 character 身份用矩阵计算验证。递归在 upper-unitriangular matrix 变成恒等时停止。

这是“高维积分按一列一列可验证地展开”的范式，优于一次性调用形式 unfolding。

### 8.2 Last-row cutoff 的显式构造（M）

cutoff 是阿基米德 smooth bump 与有限 adelic lattice box 指示函数的乘积。证明同时给出紧支撑、局部分量恒等、表示不变性、无限处快速 Fourier 衰减和有限处 annihilator bound。

范式：将一个全局测试函数设计成“无限处负责衰减，有限处负责整性/消失”，并证明乘积分解真正兼容全局测度。

### 8.3 Poisson + weighted L2 + height shell（M）

工程显式构造 adelic bilinear pairing，识别 rational vector lattice 为 annihilator，核对 self-duality 与 determinant Jacobian，再把 Poisson 和分为零频与非零频。小/大 determinant 区域由双边 `min(D,D^-1)` majorant 统一控制，height shell 则由 split centre 搬运到固定 band。

这是局部—整体 Fourier 分析的完整模板：格、对偶格、测度 Jacobian、可和性和频率分裂必须同时出现。

### 8.4 近正交 frame 与相对迹公式（L/M）

证明通过 relative trace formula 产生 near-tight frame：对角/稳定项给主质量，loop/off-diagonal 项形成 defect，Siegel--Weil 与局部 orbital data 提供两侧识别。关键不是“Gram 矩阵近单位”这一句，而是 defect 在迭代和正规化后仍可加、可吸收。

深层调用链表明，真正的 frame 接口是四项同步契约 `LinkS_at`：尺度正规化、off-diagonal Hilbert--Schmidt overlap、diagonal 到恒等的距离、总维数与主尺度的比较。`linkS_concl` 在接口层一次打包这些输出，但这不表示它们来自同一个标量主控量：off-diagonal、diagonal 与 total mass 实际分别取自 `Conclusion1` 的不同字段及 `adm7`。主项走 `RowMainEqP`/Siegel--Weil--Theorem-B，loop 走 large-gap Bessel/rows recursion，real-object energy 则走 `EnergyFin -> energy_prod -> norm_eq -> uniform_restriction_of_energy`，最后才在 `LinkS`/Theorem-S 层汇合。

真正已确认的“一量多用”只在 `OOLintSumC` 范围内：同一个 columnwise pointwise majorant 与 slab point count 同时推出 `OOIntAllC` 和 `AbsConvC`，从而支持展开、可积性和求和换序。不得把这个局部共享 majorant 外推成贯穿主项、loop、off-diagonal、Euler/Bessel 与 energy 的全局单一 majorant。

对角、loop 与 off-diagonal 三支的作用不可互换。off-diagonal 通过相关/不相关轨道分裂、协变性和 Schur 正交消失；diagonal 通过正半定 Gram 和 identity/main-term 饱和给出下界；loop 则依靠大间隙 Bessel 模型、稳定子余体积和局部 `J` 因子的精确乘积抵消。因而“误差都很小”不足以替代逐支接口，尤其不能把 loop 当作普通矩阵扰动。

更深的 Bessel/energy 层采用两阶段预算：先用测度分解和有限乘积把全局能量写成局部质量，再用离散级数衰减、rank-one torus cell factorization 和统一阈值把所有损失压入少数命名指数。`TheoremBConstants` 的价值正在于把解析供应者与数值吸收条件分离，使每个损失只出现一次并可机械检查。

由此提炼出的新工具是 **provider-typed budget graph**。每个定量字段必须标记为 `ZERO`（严格消失）、`SUM`（同一非负和的投影）、`PSD`（Gram/pair 能量）、`EXACT-PROD`（乘积公式/精确正规化）、`THRESHOLD`（eventually 阈值）或 `NUMERIC`（最终数值吸收）。只有 provider 实例和索引集都相同，才允许宣称预算共享。相应的 rank-charge lint 要检查五个高风险位置：`duS/Dstar`、pair `duC`、`Kpl^f`、Euler product-one 和 loop threshold 各只能在所属层计费一次。

失效边界（H）：`FrameNumberBoundFamily` 的 slope/fullness 路线和 `Compl3` 的显式高度消去并不经过这个 trace/Hilbert--Schmidt frame。三者名字相近但不能合并为一个“near-tight frame”黑箱。迁移时必须先核对实际调用链，否则会把独立的算术高度收益错误计入解析 Gram 预算。

迁移启发（H）：在高维小值或逆问题中，与其寻找完全正交基，不如构造可量化 frame，并把 defect 作为独立预算贯穿全链。

当前 Schanuel 接口：T2 不必强求一个标量 majorant 同时证明全部结论；更忠实的迁移是让 bulk、signed endpoint、cap/defect 与度量逆分别拥有可核验 provider，再在统一的状态空间和高度预算中只合并一次。乘子交换子与有限平移 endpoint 也必须像 RH 的 off-diagonal/loop 那样分支处理。

## 9. 几何、theta period 与强整除

### 9.1 几何对象不是装饰，而是整除发生器（M/L）

证明使用 abelian scheme、theta kernel、CM 数据、de Rham/étale 比较、特殊值和有限处模型，把解析 period 映射转成积分格之间的映射。局部 inert-prime 条件迫使 iterated theta-lift period 获得越来越高的赋值。

其结构为：

```text
局部几何退化/对称
  -> period map 的有限处整除
  -> 多次 functorial lift 放大赋值
  -> 阿基米德范数只近线性增长
  -> 乘积公式/斜率矛盾。
```

### 9.2 Functorial iteration 作为 Stepanov 型放大（M/H）

传统 multiplicity method 反复微分一个函数；这里的 theta/covolume 机制实现了相似的摊销效果，但源码并没有把它封装成一个满足 `defect(Fx)>=defect(x)+c`、`height(Fx)<=height(x)+C` 的单一 endofunctor 定理。真实结构是：有限良基 row/cover 链、每个非终端层的严格 weight/cover 进展、终端 `LowDefectCondition`、联合单射 descent maps、共同饱和 determinant line、统一的 `unitE/b` 预算，以及指数小的 bad-rank 比例。

一次或线性支付的精确充分条件是：传播 covolume-per-rank 而非绝对 covolume；相邻层使用同一有理子空间、饱和格与 quotient metric；group-algebra truncation 只支付一次；所有 descent map 的平方范数进入同一个总预算；坏格的相对秩由 `3*exp(-x^(ez/7))` 控制；全部 eventual thresholds 取一次最大值。由此 interior error 固定为 `2*(CF+CU)+9`，`CU=2*(3*C1+C2+4)`，最终得到

```text
lcv/D <= mainT+(C1+C2+1)*unitE.
```

这是 determinant-line 上的摊销放大，而不是每个 theta 算子的逐点线性界。

`EndA/EndB` 还包含另一套独立引擎：移除常数项、沿余维二 tower 下降、比较连续两次迭代，并用范数小于一的 scalar 与唯一性迫使坏分量消失。它是 contraction/uniqueness 机制，不应与 covolume slope engine 合并。

迁移启发（H）：候选超越数论放大器必须给出良基终止、严格进展、共同饱和 determinant line、联合单射与总 Gram 预算；仅观察到 defect 常常增长不够。

### 9.3 特殊性边界

该放大依赖 CM、Hecke、theta、特殊值和具体素理想，不能自动应用到任意复指数点。通用的是“局部 defect 的函子迭代放大”范式；特殊的是实际函子和 defect 来源。

### 9.4 28 字段算术几何 package（M/L）

`published_results_arithmetic` 的 28 个入口已经完成 package-level 路径核对。它们形成一套远超 RH 专题本身的几何工具箱：

- **de Rham/crystalline**：abelian de Rham duality、Picard 比较、Hodge surjection、primitive crystal 与 scheme filtration；
- **变形与提升**：Grothendieck--Messing、square-zero thickening、一般 divided-power nilpotent lifting、同态与群律的提升；
- **p-adic 几何**：semiabelian model、p-divisible group、matrix windows、`A_inf`、prismatic Dieudonne--Hodge datum；
- **代数几何消失**：Kawamata--Viehweg、Nadel vanishing、nef/big 数值、principalisation 与 SNC exceptional divisor；
- **解析几何**：L2 extension、good metric、Chern--Weil、边界 chart 上的多项式增长与可积性；
- **算术交叉与高度**：arithmetic Hilbert--Samuel、Poincare--Lelong、projection formula、cycle heights；
- **消去与代数化**：Chow form、Hilbert leading coefficient、Grothendieck existence、formal scheme/morphism algebraisation；
- **群与逼近**：special unitary group 的 strong approximation、Hasse norm、Landherr、S-unit local-to-global norm；
- **有限群表示**：Green cuspidal labels、Harish--Chandra product、genericity 与 degree formula；
- **abelian variety 数值**：principal polarisation sections、`n^(2g)` torsion count、cube theorem 与有限 étale degree。

这些字段的共同方法不是“引用宏大定理”，而是把几何结果分解为可运输的小接口：base change、有限平坦性、稠密开集延拓、正合性、线束数值、局部度量和比较同构。主 construction paths 属 M；最深的 resolution、L2、比较定理、弱逼近和通用存在性输入仍是 L。

### 9.5 几何中的三种反复出现的证明范式

1. **square-zero 起步，nilpotent 归纳**：先分类一阶提升及 obstruction，再按幂零指数把一般 thickening 分解为 square-zero 步骤。
2. **稠密开集构造，正规性唯一延拓**：先在好 locus 上得到对象或同态，再靠 normality、projectivity 或 formal uniqueness 延拓。
3. **比较同构先核对结构，再运输结论**：不仅需要空间等价，还要核对 cup product、群律、过滤、对偶、character 与 local condition。

三者都可迁移到复杂 moduli、派生变形和形式几何问题（H），但具体比较定理仍是 RH 工程中的特殊几何输入。

## 10. 格斜率、Bost 不等式与行列式

### 10.1 有限处—无限处的统一账本（M/L）

有限处用长度、指数、饱和和 determinant valuation；无限处用 Hermitian norm、Gram determinant 和 covolume；Bost/Harder--Narasimhan 斜率把它们合并为同一个 Arakelov degree。短正合列、对偶和商对象使误差可以局部相加而非全局重算。

### 10.2 饱和商优先（M/H）

工程的通用教训是：在存在大量关系时，应先取饱和商，再讨论 slope 或 shortest vector。完整源格的短向量可能全是 syzygy；完整行列式又会重复支付无关方向。这个原则已在 Schanuel 的秩一证书商中得到精确有限维表达，但它本身来自 RH 斜率架构的广泛使用。

### 10.3 平均斜率而非最坏单步损失（M/H）

iterated lift 的每一步可能有 frame defect、covolume correction 或局部坏 place；证明通过 divisor-chain、有限和和平均 Bost slope 聚合，不要求每一步都最优。范式是：控制总度数或平均 slope，比逐步控制 operator norm 更稳健。

### 10.4 Smith 与 determinant-line 的分工（M/H）

Smith 负责有限处饱和指数，Gram/Pluecker 负责阿基米德商范数，乘积公式负责取消基变换和共同尺度。仅有 Smith 或仅有 Hadamard 都不够。这个三分工是可迁移的通用工具箱。

II2 与 real-place covolume 的深层实现把这句话精确化为一个基无关量：对有理子空间选择格内基，取各复嵌入的 Gram determinant 乘积，再除以该基在饱和格中的相对指数。两组基先提升到共同整基细化；Gram 分子按嵌入行列式的平方缩放，有限指数按绝对域范数缩放，CM norm/product formula 恰好抵消两者。因而 determinant-line 不是记号便利，而是允许有限处和无限处共享一次基变换的必要对象。

同一实现还给出两个可迁移操作：其一，最大非零 minor、PSD determinant monotonicity 与整数矩阵像指数公式把有限相对指数统一压到同一个 Gram minor 上；其二，交与和的适配共同基把相对指数的超乘性和 Gram determinant 的反向不等式配对，得到子空间高度的次模性。这使复杂旗标可以通过短正合列/交并分解，而不必逐层重算绝对 covolume。

失效边界：这个抵消要求相同的有理子空间、饱和格和共同基细化。若相邻 Macaulay 映射使用不同 bulk pivot、不同 Rees 饱和或未控制的系数图册除数，有限指数与 Gram 因子不会自动配对。故 T4 的 primitive Pluecker 商只有在公共 Rees 链图已经建立后，才能合法继承 RH 的 determinant-line 取消；射影无共同零本身不够。

当前状态说明：上述机制来自已审计的 II2/real-place 链，可作为 III2 复核的基准。III2 主供应者的量词次序现已确认：`CoversCondition` 在选择单一 `C,x0` 后，对所有 row、good cover 和 component 同时成立；`twisted_bundle_degree_lower_bound` 可取 `C=120`，short-generator 与 Hilbert--Samuel 包装也先选全局常数再量化组件。这闭合的是单层统一性，不是约 `sqrt(X)` 长塔的无损合成。仍缺深叶正规化 reconciliation、chain-indexed determinant-line 恒等式、显式 `m(X)` 代入和 joint-descent 摊销证明。

## 11. 形式化证明的新范式

### 11.1 契约层与实现层分离

大量 `Statement`、record field、`Inputs` 文件只定义接口；真正定理由后续 constructor 填充。正确审计流程是：

```text
顶层消费者
  -> 实际投影字段
  -> 填充该字段的 constructor
  -> constructor 的直接 theorem calls
  -> proof-term 传递闭包。
```

不能因为接口文件含 proposition 就说它是公理，也不能因为 constructor 存在就跳过其下层实现。

### 11.2 文件 import 闭包不等于 proof-term 闭包（V/M）

`Main` 的文件 import 闭包是全部 175,187 模块，但五个导出的 proof-term 只涉及其中 146,437 个项目模块。一个局部定理的 import 又可能递归拉入大量未使用的旧路线。方法论上应以 compiled constant graph 定位承重依赖，再做源码语义审计。

### 11.3 内核正确与规格忠实分离

审计发现过：

- record 中有被 `trivial` 填充且消费者忽略的 `True` 字段；
- 名称像“由 LLC 推出”的 adapter 实际忽略 LLC 参数，直接返回已有强输入；
- 历史名称包含 `admitted`，但当前证明体是普通 theorem；
- 某些几何 record 允许退化模型，却不一定影响实际消费字段。

这些都不破坏 Lean 内核正确性，却会影响论文叙述的忠实性。大型形式化项目必须同时维护 axiom ledger 与 semantic ledger。

规格忠实性的最小审计单元不是文件，而是 **declaration--consumer--supplier 三角**：正规化声明类型必须包含所宣传的不变量；实质 supplier 必须真正供给该不变量；关键 consumer 必须实际投影或使用它。候选扫描分为空字段、忽略参数、薄 adapter、退化模型、名称/类型或 import/body 错配五类，并采用 `S0` 文本信号、`S1` 源码确认、`S2` 消费者确认、`S3` 关键路线确认、`S4` 聚焦编译五级证据。只有 `S2` 以上才可称死字段或结论错配，涉及最终 RH 路线必须达到 `S3`。

代表样本已经区分出不同情况：`DM` 中的 `True` 是死槽但其他解析子句真实使用；`TransportedAlt.t` 是断线阈值通道；`siegelEisensteinSimplePole` 最终字段实际类型为 `UnusedSlot72=True`，与另存的实质定理分离；未使用 `O` 的 `sw/udbl` 仍由实质 supplier 供给，只是签名过强；`anyGeometry`/`geoDegenerateNoTau` 是活跃退化模型，因而只允许迁移其明确的组合、格与数值后果。名称或静态命中本身不能升级成数学错误。

### 11.4 Hypothesis-use ledger

I1、I2 等审计逐个记录每个假设在哪一步使用。例如正性只用于对数/除法，host facts 只供应局部分型，窗口 majorant 不被偷偷升级为绝对值界。这种 ledger 可以发现：多余假设、量词错序、循环调用和名字夸大。

### 11.5 双实现作为符号与正规化回归

新旧 balance 实现具有相同数学路线，可交叉核对 factor two、符号和重数。形式化工程中的重复实现并不总是坏事：若两条路线依赖不同辅助库，它们可作为高价值回归测试。

### 11.6 薄 adapter 必须继续追踪

一行 theorem 可能只是把 rank-two 参数代入一个更强假设；它不是实质证明终点。审计应把薄 adapter 标成“交通节点”，继续追到 provider。反过来，一个八行 bridge 若重导出已有完整 theorem，也不应因短而被误判为空洞。

### 11.7 证书化计算与资源控制

对于有限群计数、Satake 余陪集、Smith、数值不等式和大型依赖图，最稳健流程是：外部程序找候选/生成证书，Lean 核对有限证书或一般恒等式。大型工程的本地构建还必须限制并行度和内存；本机曾因 Lake 实际启动约 16 个 Lean 子进程而 OOM。工程结论不能由本机构建失败否定，但资源行为应进入可复现报告。

## 12. 通用范式与特殊输入的分界

| 方法 | 通用范式 | RH 特殊输入 | 证据 |
|---|---|---|---|
| 窗口 Landau | 稀疏好窗口 + 集中核 + 唯一奇点 | zeta/prime-sum Mellin 数据 | M / 迁移 H |
| 有限角色平衡 | 稀疏 Fourier 支撑压缩 modes | CM half、Frobenius 陪集 | M |
| 变形计数 | 坐标赋值 + 切/阻碍空间控制点数 | 特定 Galois deformation/Selmer | M/L |
| 上同调刚性 | 把无穷小自由度送入消失的 H1 | adjoint Selmer vanishing | M/L |
| Theta/cover descent | 良基严格进展 + 终端估计 + covolume-per-rank 摊销 | CM/Hecke/theta period、联合单射 descent、指数小 bad rank | M/L；迁移 H；不等同于单函子逐步线性界 |
| 谱筛 | 多个局部测试点杀坏谱块 | Satake 参数和自守表示 | M/L |
| Trace/frame | 主项与 defect 分账 | relative trace formula、Siegel--Weil | L/M |
| Slope | 有限处长度 + 无限处范数 + 商度数 | 特定 period 格和特殊值 | M/L |
| Base-change dichotomy | 构造失败转化为刚性自对称 | quadratic character、自扭曲排除 | M |
| Poisson unfolding | 对偶格、Jacobian、零/非零频分裂 | adelic vector space | M |
| Satake generation | 有限生成元 + 三角归纳控制全谱 | p-adic reductive group | M |
| 形式化审计 | proof-term 图 + 语义账本 + 字段投影 | 超大 Lean corpus | V/M |

## 13. 跨领域可迁移的新思路

以下范式从 RH 向外迁移的许可均为 H，不应写成 RH 工程已经证明的外部
定理。表中某些 Schanuel 侧实现后来已有独立证明；其 `proved/exact
finite/open` 等级以 `RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md` 为准，
不反向升级 RH 方法论资产的证据等级。

### 13.1 缺陷放大器范式

理想化的充分模型可以写成

```text
v(F(x)) >= v(x)+c,
global_cost(F(x)) <= global_cost(x)+C.
```

但 RH 源码中经审计成立的是更一般的有限良基摊销版本：严格进展把每个非终端状态送到受控 cover，终端层有独立估计，所有层共享饱和 determinant line 与总误差预算，坏方向只占指数小的秩比例。它允许个别算子或个别坏方向很大，只要求归一化总斜率可吸收。

失败边界同样必须条件化。停滞、共同 kernel 或未付 metric cost 本身不产生额外对称性；只有当 kernel 具有等变性，并另有 classification/uniqueness/irreducibility 二分时，失败才能转成 invariant subobject、自扭曲或额外 endomorphism。否则它只是一个未闭合的定量缺口。

### 13.2 谱杀灭器而非全局逆

RH 稳定块方法提示：使用多个低复杂度局部观测逐步排除坏分量，通常优于构造一个高次数全局 projector。对多指数选择子、张量分解和控制理论，可寻找“多传感器局部 annihilator”。

### 13.3 Frame-defect 预算

完全正交往往过强。只要 frame operator 的主项有正下界、defect 可加且在最终尺度被吸收，就足以做稳定反演或矛盾。这为数值—算术混合证明提供比单个行列式更稳健的接口。

### 13.4 Framing 后计数

模空间有自同构时，直接计数会重复或产生奇异切空间。先引入 frame/level structure，把 stabilizer 固定，再在 framed ring 上做坐标和长度估计，最后除去可控群作用。

### 13.5 “失败 => 对称性”设计

构造算法若失败，应尽量证明失败迫使对象具有额外自同构、自扭曲、低秩或谱碰撞；再用独立数据排除它。这样失败分支也产生数学信息。

### 13.6 证明对象的双账本

任何大规模机器证明项目都应维护：

- **逻辑账本**：公理、proof-term 依赖、内核哈希；
- **语义账本**：定义是否忠实、字段是否消费、假设用途、退化模型是否进入主链。

只有两者同时闭合，才能把“形式 theorem”升级为“所宣称数学 theorem 已被完整形式化”。

### 13.7 三轴迁移检验：可解性、度量稳定性、整数饱和性

RH 全证明反复表明，同一个构造必须经过三个彼此独立的检验，不能用其中一个替代另外两个：

1. **代数/解析可解性**：目标是否落在算子像中，坏谱块、边界项和 obstruction 是否被真正消去；
2. **阿基米德度量稳定性**：所选解、frame 或商映射的范数是否在最终高度预算内，而不只是存在一个有理解；
3. **有限处整数饱和性**：原像是否来自规定的整数格，Smith 指数、分母和小素数扭曲是否只支付允许的次数。

在 RH 工程中，这三轴分别由谱/上同调消失、Gram--frame--slope 控制和局部长度/整除/Smith 账本承担；在当前 Schanuel 接口中，它们分别对应 T1、T2、T3。由此得到一条新的方法论验收规则：**任何跨领域“工具已经成熟”的判断，都必须给出同一有限窗口上三轴兼容的构造，而不能把满秩、条件数或 Smith 界单独当作闭合。**

这也解释了若干常见假阳性：有理 Vandermonde 逆可证明满秩，却破坏小素数整数性；Smith 上界可控制有限处，却不给最小范数右逆；稳定 frame 可给度量界，却不能证明目标属于原始整数像。三者最后只能在饱和商或 determinant line 上汇合。

### 13.8 从 RH 组合架构到 Schanuel 工具链的严格对应

| RH 证明机制 | 抽象资产 | Schanuel 中的当前实现 | 当前边界 |
|---|---|---|---|
| 稀疏窗口 + 集中核 | 只在可选窗口支付高阶消失成本 | Roy 参数窗与有限 jet rectangle | 不能用直接 `O(AB)` killer；全参数域均超预算 |
| 多局部谱杀灭器 | 多个低复杂度观测代替高次全局 projector | 多颜色、多 mode 的 Hermite--Pade selector | filtered spill 的相对端点兼容仍未闭合 |
| 有理满秩/本原格分层 | 先证明所有参数上的有理 rank，再在饱和商中单独核算固定 factorial/node-difference 内容 | T1 的 Newton--Padé spill 满射与四节点合流 Vandermonde | raw `Q=2` primitive minor 在 `A=3` 已由 gcd `6` 反例排除；不得把归一化 unit minor 回写成原始矩阵本原性 |
| 工作格一次缩放 | 用一个 adjugate denominator 把所有局部 lifting relation 同时变成整的，并证明所有转移保持同一缩放格 | T1 的 `D_A L_C subset E_A(L_K)` | 若逐 edge 或逐 grade 重新选逆，会把固定指数错误累乘；必须使用 direct-sum simultaneous lift 与 fiber-product 归纳 |
| near-tight frame + defect | 主项与低秩误差分账 | bulk 与 endpoint 的相对 Feshbach 复形 | 需要目标子空间上的平衡右逆，而非普通 Woodbury |
| 多截断交换子分账 | 分别记录每个截断产生的支撑、次数、内容与目标作用；只有存在显式链同伦时才合并 | T2 的 `a=1` Riordan--Möbius 交换子与有限平移 endpoint 层 | 两者虽均为固定局部边界，但支撑和 `mj` 次数不同；“统一成一个 endpoint defect”的路线已被精确反例排除 |
| 正 core + 有符号边界状态 | 先由 TP/LGV 控制公共 bulk，再把不可正化的局部通道放入显式 boundary Schur 补 | T2 endpoint 表的最小负状态 `-10` 与 Riordan 交换子 | 所有行列重排仍有负子式；修正通道重复 `O(B)`，不能误用固定秩 Woodbury，必须证明 Schur 补的带状/低 displacement 结构 |
| 增长秩 CUR 压缩 | 当边界 Schur 不带状且 displacement rank 增长时，先找 transfer 的真实秩并无损缩到其 pivot core | T2 的 `rank T_B=B+1` 与中心核 `K_B` | 压缩核仍全带宽且不属于朴素多项式/Hermite/几何模型；CUR 只缩小问题，不自动给条件数 |
| 有限处/无限处 slope | Smith 内容与 Gram 范数统一进入商度数 | T2 范数账本 + 已证的保守 T3 `A!(B!)^2` 内容定理 | T2 仍须在同一原始窗口给出平衡逆 |
| 饱和商优先 | 先除 syzygy，再看 primitive Pluecker 比 | 任意关系素理想上的 rank-one saturated certificate quotient、axis--Koszul 有理覆盖与 BIR 条件下的 T4 本原有限处相邻呈示 | 维数无关线性代数与 BIR 条件定理已闭合；任意固定素理想的 BIR-1--BIR-7 构造、T2 同一具体格与度量及 CommonRoyCertificate 识别开放 |
| 关系复形先消元 | 把 generators、syzygies 与高阶 syzygies 保留在带符号的整数自由复形中，先证明饱和同调，再压到 constant-class certificate | 任意坐标序列的矩形 Koszul 饱和；进一步对兼容正权、首一三角且完整 Roy 算子显式切向的 WMTT 类，逐权 strand 的整数正合、显式 exterior connection、相邻同基限制与零关系端点给出 IFA-1--5 的相对稳定构造；非坐标例 `(V-X^2,W-XV)` 有精确 Smith/chain checker | 这不是任意正则序列或素理想定理；任意素理想首先缺逐实际 Roy 窗的 `F_raw,F_sat` 基、包含矩阵和 Smith ledger；关系端点为零也不制造关系自由 T4/T2 四面 consumer，且不推出证书生成元 `a_N=1` |
| 普适窗口/结构缺陷分离 | 把随截断增长的 Koszul 宽度与固定几何对象的 resolution excess 分开计费 | T4 中 `ell(a-1)+1` 与固定关系的 `beta_p` | 固定素理想不蕴含总 `z^O_p(1)` 饱和；只有扣除普适窗口后，关系额外缺陷才是 `O_p(1)` |
| 指数而非全行列式 | rank-one certificate 只支付有限 cokernel 的 annihilating exponent，并在公共 based cone 中先消去重复块 | Euler selector 的 `SNF=diag(0!,...,b!)`，成本 `log b!` | 先取整行列式会产生虚假的 `O(B^2 log B)`；正确一份 Smith 指数仅为 `O(B log B)` |
| prolongation gauge + Spencer 边界 | 先在保留 jet 指标的模块上做整单位三角变换，再用交换子同伦把 fold/truncation 误差推到边界；相邻窗口先取 changed layer 的 forward Spencer collar，再取消剩余 literal common bulk | `D^k` 与 `J^k` 由 `T(z partial_Z)` 互换；localized Spencer telescoping 已把有限窗口误差限制到四面；actual `Phi_q` mode-colour packet 中新增 `s=q+1` 层以 `-ks` 返回旧窗口，返回矩阵和 `|ks|<=(q+1)(K-1)` 已精确核验 | `P=Z` 排除朴素替换；changed layer 本身不是子复形，忽略 forward collar 会错误取消公共列；单个 production packet 仍不自动给任意素理想的 Smith 幂次、T2 度量或 Gate I 评价下降 |
| 支撑与指数分账 | 局部化/同伦扰动先证明坏素数支撑不扩大，再由独立 Smith 命题控制这些素数的幂次 | T4 localized Spencer contraction 控制四面支撑；BIR-6 条件下关系过滤谱序列给出 `D_p^{L_p}`，其中 `L_p<=ell(a-1)+beta_p+O_p(1)` | “没有新坏素数”仍不等于“一份结构除数足够”；任意固定素理想尚须构造实际 BIR-6 过滤与 BIR-7 cyclic consumer，同一 endpoint 的阿基米德 Gram 与评价接口也开放 |
| 固定 S-局部标准基 + 原格赋值标签 | 对固定关系只局部化一次，使 Rees/Schreyer 基首一并统一控制所有次数层；每条 reduction path 记录负赋值，最终由一个积分常数端点收费 | 任意固定有理素理想的 SL-1/SL-2；同一全局分级基还闭合 relation-factor 版 SL-4/SL-5；`(2X-1)` 中 `[e_0]=2^T[e_T]` 与端点 `Z/2^T Z`，成本 `T log 2`；`p=(A-Y)` 的 principal conormal cone 闭合 toy adjacent boxes；`p=(V-U^2,W-UV)` 进一步以真实 Roy 导子闭合一个二生成元 Koszul、一阶 jet 的 syzygy-coherent toy cone | 局部化把 `[q^M]` 与 `[1]` 变成同构，不能单独推出 BIR-7；实际非零反设素理想不可能同时对所有 Roy 轴方向切向；一个 Koszul 原型不自动给任意自由分辨率的高阶 coherence，也不把 toy boxes 升级为实际 production windows，完整 signed four-face 与同一 cyclic consumer 仍开放 |
| 分级片段/扩张指数分账 | 每个 graded piece 被 `D_p` 杀掉不代表整个过滤对象也被一份 `D_p` 杀掉；必须控制 Bockstein/扩张深度 | 固定关系 `Y=q` 给出 endpoint `q^a`，一般关系损失为 `O_p(A)` | 一份除数只在 DVR 上过滤分裂或 Bockstein 消失时成立；一般线性深度仍次临界，但不能写成常数 |
| 缺陷函子放大 | 局部收益线性增长、全局成本次临界 | endpoint 两层滤过与连续节点 `Xi` 同伦 | T1 有理 filtered surjectivity 与保守 T3 已闭合；同一整数窗口上的 T2 平衡逆和三轴兼容仍缺失 |
| 失败分支刚性化 | 失败产生额外对称性/低秩信息 | anti-Monge 初始块、cokernel compatibility | 还需把局部秩信息转成统一闭合定理 |
| 有限 theta/cover descent + covolume-per-rank | 共同饱和格上的摊销放大与一次 determinant-line 成本 | Schanuel 侧需共同 quotient、严格 grade 进展、总 Gram 预算和终端估计 | 停滞/共同核只有在等变性与独立刚性分类存在时才成为对称性 |
| 双账本审计 | 逻辑正确与数学规格忠实分离 | 证明门槛、反例脚本、禁止捷径清单 | 最终主推导尚未开始 |

这个对应表不声称 RH 推出 Schanuel。它说明可以迁移的是证明组织原则和可量化接口；CM、theta、Hecke、Selmer 等为 RH 提供的特殊算术能量，必须在超越数论中由新的指数--代数缺陷来源替代。若没有这个替代源，即使 T1--T3 局部工具闭合，也不能越过任意维关系簇的全局化门槛。

### 13.9 局部化发现支撑，原格端点承担收费

T4 四面审计提炼出一个比“先局部化再清分母”更稳健的双层范式：

```text
localized contraction
  -> 证明截断误差只落在四个指定 face
  -> 回到原始整数基，对 face 与全部微分做 forward closure
  -> 相邻 presentation 得到同一个 primitive based quotient
  -> common bulk 作为 Cone(id) 消去
  -> 只在一个 endpoint matrix 上计算 Smith 与 Gram。
```

这里局部化层只负责 support theorem，不负责 integral theorem。这样既不把
`h_infty` 的分母带入 Smith 账本，也不会把 face determinant、关系 bulk 和
constant row 重复收费。该范式可迁移到任何“无限复形易收缩、有限窗口需整数
证书”的问题，但必须另证评价下降和同对象 metric comparison。

T2 同时暴露出对应的度量原则：当唯一双曲部分是一个行列式接近 1 的不变
二平面时，逐步控制单个扩张根会严重高估；应先证明实际目标平面对整个双曲块
的投影/包含关系，再控制完整二维面积的行列式乘积。当前精确旗分解已验证这个
候选机制，但尚未证明 cap-generated 四平面满足所需投影，因此它是方法论资产，
不是 Gate E 的闭合定理。

固定有限局部化又把这条原则推进了一层。对任意固定有理素理想，可选一个
与次数无关的 `D`，在 `Z[1/D]` 上把 `t`-饱和 Rees Gröbner 基和有限
Schreyer 分辨率同时首一化。标准单项式因而给出所有 graded strands 的显式
自由基，正权 reduction 的每条路径长度及 S 处负赋值均为 `O_p(T)`，矩阵对数
高度为 `O_p(T+log r_T)`。但这只是关系分辨层的统一工具：局部化会忘记
`q`-primary 端点。`(2X-1)` 的精确原型说明，正确消费者是
`0 -> Z[e_0] -> Z[e_T] -> Z/2^T Z -> 0`，收费是一次 `T log 2`，而不是
把每个环境基向量分别清分母得到的二次成本。一般关系因子上的相邻 literal
labels 与积分受控同伦已由全局分级 deformation retract 给出。全轴切向提升对
非零实际反设素理想已由 differential simplicity 排除；一般化真正要求的是商前
ambient labelled Roy shift 中 conormal-defect 的精确消去、把这两项扩到完整
signed four-face 对象，并构造同一个 cyclic snake consumer。

非切向 principal 原型进一步给出一个可复用但必须限域的范式。若 `p=(f)`，
不要尝试让 Roy 导子下降到 `S/(f)`；对每个 multiplier `h` 和 jet `k` 保留

```text
r=delta^k(hf),
s=f delta^k(h),
c=sum_(j<k) binom(k,j) delta^j(h) delta^(k-j)(f),
r-s-c=0.
```

把 `(r,-s,-c)` 做成一个带 `shifted/static/returned` 三种角色标签的 cone
cell。相邻窗口只能按全局 `(role,m,k)` 标签逐列比较；评价也必须作用在同一
signed cell 上，因为 `ev(c)` 通常不为零。`p=(A-Y)` 与真实 Roy 导子
`partial_Y+A partial_A` 的 exact checker 已在两个 toy multiplier boxes 和
两个 toy jet boxes 上各消去18个公共列。这证明 principal Leibniz 机制和有限
标签验收方法，不证明实际 production windows：后者仍需 mode-colour、四面
forward closure、任意自由分辨率的高阶 syzygy coherence、次临界高度与 Roy
小值。二生成元 Koszul 一阶原型的有限推进见 13.15。

### 13.10 结构化行列式的发现流程

T2 的当前归约沉淀出一条不依赖本题结论的探索范式：先精确求 assignment dual 并对 tight graph 商化，用商图识别固定状态维数和唯一缺陷；再因子化局部两-mode Pluecker 行列式，选择合法且有定向的 graph chart；随后在非零条目的二部图上解加法指数方程，自动发现参数 grading 和对角 gauge；最后把能望远镜的参数方向与真正残余的 cross-ratio family 分开。

生成代数维数、共同 commutant、Krylov 维数和符号可切换性在此不是证明终点，而是 **错误范式排除器**：它们可快速否定固定块分解、低阶常系数递推或朴素 total positivity，防止在错误坐标中继续搜索。无论 bulk 多么规则，cap、维数 defect 和最终 closure 都必须保持显式并统一控制；有限参数的精确扫描只算证据，不能替代一般非消失与 reciprocal-height 定理。

谱障碍和 compound-matrix 检验仍是有效的一般工具，但本轮 T2 应用暴露出一个更优先的验收门：**任何 gauge、cross-ratio 或 mode pencil 必须先与 raw local solve 在同一输入/输出 mode 索引上逐项相等。** 旧计算把 `Delta_(e-2)^(-1)Delta_(e-1)` 错写成 `Delta_e^(-1)Delta_(e+1)`，故旧四个移动谱因子与外幂符号均不能迁移回真实链。修正版先在三个参数点与原始 `20 x 20` 解精确相等，再做一般符号消元；结果显示固定因子 `x^2+10x+1` 真正存活，而其余四因子改变。由修正因子可严格证明负的唯一谱半径根、一步 proper cone 不可能，并以 Cramer/次数账本得到单步逆的多项式高度。这里沉淀出的范式不是“旧计算全部丢弃”或“相同结论自动恢复”，而是 **校准层、结构层、定理层分离**：先核坐标等式，再发现因子，最后逐项重证可迁移结论。

修正后的真实两步传递又给出第二类高效失败证书：取任意两行两列，四个非零条目符号的乘积在左右对角 sign gauge 下不变；只要出现一个负 `2 x 2` sign-cycle，就能排除所有固定或参数依赖的左右符号规整。T2 在真正避开中央缺陷的实际链参数 `(j,e,B)=(2,12,7)` 已有精确有理负环。因此“先用 entrywise positive 两步矩阵再升到外幂”的路线无需继续。三步审计进一步显示出“阶数匹配”门槛：25 个合法样本虽有稳定的 order-one 外积符号，但首个合法块的 `C2` 与 `C4` 都严格混号，左右 gauge 不同且 defect 两侧三步分组有余数。故 entrywise positivity 不能冒充 Grassmannian positivity；全参数二维多项式检查超时也只能登记为开放候选，不能以“未发现负项”升级为定理。

八维 kernel block 又补充了一条度量失败证书。加权次数首先是**结构探测器**，不是增长定理：权重 `p=(2,0,2,3,3,3,2,3)` 精确识别出 `Nhat_e=eA_1+A_0+O(e^(-1))`，其中 `rank A_1=2`、`A_1^2=0`，说明首项是幂零坐标 shear；但 `wedge^2 A_1` 非零，故局部二外幂范数仍为 `Theta(e^2)`。相邻两步只消掉 `e^2` 项，仍留下非零 `Theta(e)` shear。进一步只解首两层 Laurent 差分方程的自然二次 unipotent gauge，在完整有理块上产生秩一 `e^3` 共振。因此新的验收顺序是：**加权次数识别首项 -> 检查承重外幂 -> 检查完整有理 gauge -> 若局部范数失败，转向实际 Grassmann 平面或全乘积势能。** 该证书只排除当前权重的局部范数和两生成元自然 shear；它不排除其他完整有理 moving frame。

底端伴随传播给出另一条通用的“先做支撑闭包、再做实际取消”审计流程。底端
21 个非零 Pluecker 坐标在最后真实 regular step 的 compound 支撑图上一跳即覆盖
45 个坐标，且该图强连通；随后直接计算实际伴随状态，证明首切片对所有
`B>=9` 有 44 个坐标非零，第二切片统一打开唯一结构零点。因此小
coordinate-minor cluster 路线被严格排除，后续 Evans/Birkhoff 证明必须处理完整
45 维状态，或显式构造非坐标移动子丛/非线性 chart 并证明分母横截。这里“两个
切片支撑并集全满”仍不等于最终配对非零；支撑闭包工具只用于排除错误状态空间，
不能替代幅值、符号或横截定理。

联合 bulk 的 Laurent 分层又把“幂零剪切”和“真正半单增长”分开：最高
`e^3,e^2` 层都是秩一平方零，而 `e^1` order-stratum 的非零半单根为
`12z^2,-24z^2`，且承载它们的坐标3/9在真实有理支撑下都闭包为完整10维。
因此不能继续用坐标子块或 rational scalar power shear；标量 graded 方程恰由
Gamma 比解出，提示完整块上的 Birkhoff/扇区化归一化。与此同时完整步的
determinant Laurent 阶为0、极限为1，说明正方向必由负方向平衡，局部自环不能
直接升级为全 determinant 或端点 factorial 增长。这形成新的验收序列：先分离
nilpotent 与 semisimple Newton 层，再构造全块 homological gauge，证明形式级
可解与解析收敛/扇区匹配，最后才与 cap 和 endpoint 配对。

对真实输入/输出 frame 校准后的完整回代进一步说明，首层 homological 方程不能
只线性化：虽然 `[H1,H3]=36H3`，取 `G_c=I+c e^2H3` 后，负阶项经双侧剪切反馈，
实际 `e^3` 残差是 `H3(12c+1)(24c+1)`。因此 `c=-1/12,-1/24` 给出两个精确
非对角分支，并都把全十维矩阵最大阶从3降到2。下一层也必须遵守“完整回代优先”：
在 `c=-1/24` 分支上，最小六参数同支撑延续的两个方程相差 `4/45`，故该 ansatz
关闭；这不排除稠密全块剪切。由此新增的方法论工具是 **非线性 Moser 分支树**：
每层先在完整有理算子上因式分解残差、保留全部分支，再把失败限定到明确 gauge
支撑，不能把线性伴随谱或单一失败分支冒充完整 Birkhoff 阻碍。

最终闭合标量还给出第三类失败证书：对精确样本建立 polynomial-coefficient recurrence 的线性系统，并在多个素数上证明满列秩，可以严格排除一个**指定有限窗口、指定阶数和次数**的 P-recursive 类。这比“猜递推失败”更强，但绝不等于非 holonomic 或统一非零。primitive Plucker 配对在 `4<=B<=22` 上的三素数证书已排除低阶低次数递推和低次数有理比值；因此新的发现流程应先决定 primitive content 是否破坏了原始递推，再寻找闭合的 boundary-minor cluster 或直接做子空间分离。方法论边界是：模素数满秩是精确的有限类排除器，不是从有限数据外推无限命题的许可证。

六通道审计补充了第四个校准门：非自治差分系统的逐点特征根不是 BT 指数
不变量，必须先在移动基中计算 `S_(e-2)^(-1)M_eS_e`。本例把错误候选
`-2+-sqrt(3)` 修正为 `-5+-2sqrt(6)`。同时，“冻结颜色后的闭合外幂商”
不能自动代表真实链；应把颜色连接在同一 quotient-section/kernel frame 中
分块，检查双向秩、参数阶数和 exterior degree。这里双向秩都为二，且一向
耦合在乘 `1/j` 前最高达 `e^3`，所以冻结系统的可求和余项不能转移到实际
系统。可迁移的规则是：**先正规化非自治传递，再证明候选主束对所有真实
连接闭合，最后才计算主振幅。**

联合 mode-colour 审计把这条规则推进到真实外幂层。实际二平面状态满足
`Lambda^2(Q+K)=Lambda^2 Q+(Q wedge K)+Lambda^2 K`，三层维数为
`1+16+28=45`；真实颜色生成元在 `0<->1<->2` 四个相邻方向上均有对所有
整数 `e>=6` 非零的精确代表。因此，冻结颜色的 12 维对象不能作为真实链
闭包，而整层并集意义下的最小闭包是完整 45 维。另一方面，旧裸生成元的
二边阶 `(2,0)` 在实际 `1/j` 因子和联合射线 `e/j` 下变为 `(1,-1)`，可由
权差一的 Newton shear 平衡；所以旧 diagonal-power 禁阻本身不能迁移到联合
问题。但对完整 joint-bulk 步逐边重检后，向量坐标3与外积坐标 `(3,9)`
各有阶 `+1`、领先系数 `12z^2` 的正自环，因而任何坐标对角 power shear
仍被一个新的、真实连接上的证书排除。这里形成第五个校准门：**闭包失败与
gauge 失败都必须在同一联合尺度和同一真实连接上重检；旧证书失效不等于
路线自动可行。** 45 维整层闭包不等于任意移动子丛不可约，新自环也不排除
非对角、sectorial 或 piecewise frame；下一步必须分 top cap、joint bulk、
defect/recovery、bottom cap 构造并匹配这类主束。

### 13.11 形式解、解析解与有理解必须分层

T2 的差分 Sylvester 审计给出一条通用的三层工作流。先通过无穷远
shearing 把奇异系统化为 descriptor recurrence；再用延迟兼容条件计算真正
的有效共振，而不是只看逐点谱。这里一级共振消失，但二级有效系数恒为
`-12`，从而得到唯一全阶形式 Laurent 解及零齐次形式空间。

形式存在仍不推出收敛，更不推出有理性。有理解须单独向两个方向审计：有限
处用 shift-pole orbit 的首尾端点和 endpoint determinant resultant 排除极点；
无穷远用形式估值给出多项式次数上界，再以精确增广秩排除剩余多项式。三通道
由此得到“形式唯一但 `Q(e)` 解不存在”的完整证书。

可迁移的验收顺序是：

```text
descriptor 正规化
  -> 全阶兼容/共振递推
  -> 齐次形式空间
  -> 有限极点轨道 resultant
  -> 无穷远次数界
  -> 精确有限维增广秩。
```

这条范式同时给出失败边界：有限阶展开不能声称全阶形式解；全阶形式解不能
声称收敛；有限分母搜索不能声称有理解不存在；有理 gauge 不存在也不排除
sectorial、meromorphic 或直接 Grassmann/Plucker 控制。

### 13.12 受控同源替代强整数分裂

当共同 bulk 消去后留下块上三角端点

```text
D=[[P,C],[0,R]],
```

要求整数方程 `C=PX+YR` 往往过强。足够的对象是带有限标签的同源消去

```text
d C=P X'+Y' R,       d | D_fin.
```

正确定价方式是保留原积分矩阵上的秩一生成元 `a_N`，让 `D_fin` 只在有限处
支付一次；分母为 `d` 的有理 unitriangular shear 只比较实仿射解集，并固定
distinguished constant coordinate，所以无穷处只支付 shear condition number，
不再乘 relation rank 或重复支付分母。

对有理无同调的有限自由复形，若整数同调 exponent 整除 `D_fin`，Smith/PID
分解给出 labelled contraction `dh+hd=D_fin id`，自动杀死相应 Hom-complex
扩张类。若 graded contraction 为 `d_0h_0+h_0d_0=D_p id`，扰动 `delta`
严格降深度 `L`，则有限和

```text
H_L=sum_(n=0)^(L-1)(-1)^n D_p^(L-1-n)h_0(delta h_0)^n
```

满足 `dH_L+H_Ld=D_p^L id`。因此真正的定量供应商不是一个全局 Smith 换基，
而是局部 `h_0,delta` 的多项式范数界；配合 `L=O_p(A)` 即给
`log||H_L||=O_p(A log(A+B))`。

这条范式只有在 `D_fin` 杀的是实际扩张类、shear 固定最终承重线、且原始
cyclic consumer 未被替换时才合法。一个只杀无关 ambient cokernel 的指数，
不能用于最终乘积公式。

T4 的任意素理想审计还给出一个通用的整数过滤反例。对素理想
`(Y-2X^2)`，总商同构于无扭整环 `Z[X]`，但一次 raw 窗口
`<1,X,2X^2>` 在饱和窗口 `<1,X,X^2>` 中指数为 `2`，associated graded
出现 `Z/2Z`。因此 **总商无扭、素性和 generic freeness 都不推出有限窗口
本原性或 Rees 的 `Z`-flatness**。严格性本身还须由逐级恒等式
`d(F_sC)=im(d) intersect F_sC` 检验；独立的 split-exact 复形反例表明，
非严格截断可以凭空产生 `H_1=Z`。这把 saturation ledger、degreewise exact
Rees resolution、functorial adjacent window 和 snake consumer 提升为一般
验收工具，而不是 T4 专用技术细节。

### 13.13 非切向关系必须保留为余法缺陷

Roy 的 jet shift 与反设关系素理想上的切向导子不是同一对象。对轴节点，商前
参数导子为 `delta_j=partial_(Y_j)+A_j partial_(A_j)`；完整轴包要求全部
`delta_j`。Laurent 参数环对这组导子是 differential-simple，因此任何非零
实际关系素理想都不可能同时稳定。取 differential core 会把商维数从
`d<ell` 放回 `2ell`，取 differential envelope 则得到单位理想；两种“修复”
都抹掉了反证所需的维数缺陷。

由此形成一条可迁移的非切向范式：导数先作用于商前 labelled jet；关系分辨率
只作静态系数复形；非切向性由余法映射
`kappa:p/p^2 -> (S/p)^ell` 显式记录；只有当这些 defect blocks 在共同 bulk
逐项消去，或被送到已有小值估计的同一列时，才能进入端点。这个范式同时给出
严格失败证书：理想素性、自由分辨率、局部化或首一 Groebner 基都不能制造
商上的 Roy connection。真实导子下的主关系三列 Leibniz cone 已在两类 toy
相邻窗口中逐标签消去并通过评价检查；这验证了替代接口的有限原型，但多生成元
情形也必须把每层 resolution differential 的 commutator defect 一起总化。
二生成元 Koszul 原型已完成第一项有限检查；任意自由分辨率的高阶 coherence、
实际 production windows 和 returned-column 高度仍开放。

### 13.14 先总化所有面，再签发同对象证书

`p=(V-U^2)` 的有限 WMTT 原型把四个截断面复形与关系复形先作带 Koszul
符号的总化，再加入 Roy 列和常数增广。所得单一整数复形
`Z^8 -> Z^60 -> Z^126 -> Z^81` 有显式整收缩，所有非零 Smith 因子为
`1`；同一个 `81x134` 端点矩阵同时承担评价、定向常数源、Smith 生成元与
prototype Gram。由此沉淀出的组装顺序是：

```text
补全所有 lower/upper faces
  -> 与关系分辨率带符号总化
  -> 证明整收缩和相邻标签契约
  -> 加入评价与 Roy 列形成唯一 endpoint matrix
  -> 在该矩阵上同时计算 Smith、定向类和 Gram
  -> 最后检查消费者是否非退化、度量是否为实际度量。
```

这个顺序能防止把关系同构、边界消去、有限处生成元和无限处余体积从不同对象
拼接。WMTT 的 `Z/1Z` snake 本身只证明图交换；后续主关系 `(2X-t)` 已在同一
四面总化原格中以实际标记常数 `t^T` 得到 `Z/2^T Z`，从而关闭了非平凡
primary consumer 的有限测试，而不是事后人工附加循环群。边界仍然重要：
单窗口内部标签兼容不等于相邻实际窗口 literally identical；prototype Euclidean
Gram 不等于真实 T2 加权度量；列评价恒等也不等于 Roy 全盒小值。故它是成熟
的有限组装工具，而不是 Gate I 或 Schanuel 的证明。

同一主关系族还给出定量校准：在原始单项式基中，关系收缩矩阵为下三角几何
级数 `h(i,j)=-2^(i-j)`，因此 `||h_rel||_1=2^T-1`；与四面复形总化后仍有
`||h_tot,0||_1=2^T-1`，其余两层范数为1。于是有限端点模数 `2^T` 与无穷处
收缩成本都只有线性对数尺度 `T log 2`，且不乘 ambient Hilbert rank。这里有限
处和无穷处是两个合法局部项，不应混成“完全只付一次”；真正的一次收费原则是
每个局部项不再按基向量、关系秩或 face 数重复。任意多生成元素理想仍须独立
构造有限 stencil 并证明同类列范数界。

### 13.15 缺陷必须沿整个分辨率传播

多生成元关系商中，逐生成元验证 Leibniz 恒等式并不足够。若 `d` 是关系理想的
自由分辨率微分，真实 Roy 导子一般不与 `d` 交换；应在每个同调次数显式记录

```text
C=[delta,d],       dC+Cd=0,
```

并先把 `d` 与 `C` 总化，再取商或评价。对
`(V-U^2,W-UV)`，一阶总化给出长度三复形
`S -> S^4 -> S^6 -> S`：两个 principal Leibniz cells 之上还有 shifted/static
Koszul cells，且必须再加入 `g p_f-f p_g-q_R-q_S=0` 的 coherence cell。
toy 相邻窗口已在三个链次数分别逐标签消去 `18/12/3` 列，同时两个 conormal
缺陷在商中保持非零。二阶延拓进一步表明，正确对象不是逐生成元反复套用一阶
cone，而是完整分辨率的 Hasse--Schmidt 块微分

```text
J_k(d)_(r,b)=binom(r,b) delta^(r-b)(d).
```

固定二生成元 Koszul 例的 `k=2` 检查精确给出
`J_2(d)=[d,0,0;d',d,0;d'',2d',d]`，其中
`d1 d2''+2d1' d2'+d1'' d2=0` 是不可省略的二阶 coherence。评价后静态对角
消失但 returned 块仍组成复形；张量到真实 `Phi_q` 标签并嵌入共同全局基后，
forward collar 外可逐列消去 36 个 endpoint 列和 18 个 higher-coherence 列。
对 `U^m` multiplier，二阶 returned 高度是 `O(m)`；一般固定阶 `r` 的保守账为
`O((m+1)^r-m^r)`，所以固定阶对 `m` 为多项式，但不能把变阶成本误报成多项式。

这个模板把“bulk 相消、固定 defect 表、边界一次收费”的 RH 方法论推进到真正的
derived relation object：缺陷不是只挂在生成元上，而要沿全部 syzygies 传播。
它也给出四项失败证书：只查生成元会遗漏 syzygy coherence；二阶若遗漏
`2d1'd2'` 会直接破坏 square-zero；只查 `H_0` 会抹掉非切向信息；只在商后查
等式无法区分链同伦与被理想强制为零。当前验证仍只是一个二生成元 Koszul
分辨率、到二阶 jet 和一个有限 actual production packet，不能替代任意
Schreyer 分辨率或全窗口统一定理。

相邻窗口的第二个可迁移原则是把“窗口位置”和“截断形状”分账。固定 mode 数
`M` 与 Euler levels `E` 时，新增 `s=q+1` 层沿真实 Spencer 箭头的闭包精确为

```text
{(q+1-a,mu,k-a):0<=k<E, 0<=a<=min(k,q+1)}.
```

因此 collar 大小为 `M(E+sum_(k<E)min(k,q+1))`，在 `q>=E-2` 后稳定为
`ME(E+1)/2`；公共 bulk 却继续线性增长。实际 `Phi` 系数只随 `t-s` 变化，故
固定截断下移动窗口不会增加 endpoint 列高度，新增成本仅是 Spencer 返回系数
`(q+1)(E-1)`。这形成“平移不收费、边界导数一次线性收费”的窗口方法论。
失败边界同样重要：若 `E` 随主参数增长，collar 为 `O(ME^2)`，不能继续称为
常数；小 `q` 也必须保留 `min(k,q+1)`，不能提前使用稳定区间公式。

更高阶 coherence 不需要逐阶猜测。对任意固定自由分辨率微分矩阵 `d`，定义

```text
J_k(d)_(r,b)=binom(r,b)delta^(r-b)(d).
```

Leibniz 公式直接给出函子性 `J_k(A)J_k(B)=J_k(AB)`，所以原复形的全部
syzygy 恒等式在任意 jet 阶自动延拓。固定关系模型下，其列高度对数为
`O_p(k log(M+1)+k)`；当前 `k<=N^(32/25)<N^u`，仍是次临界成本。这把
“任意分辨率高阶 coherence”从选择 preimage 的问题改写为一个规范块矩阵工具。
严格边界是：函子性不证明积分饱和，也不自动处理 production/four-face cutoffs
联合增长；非切向 defect 仍必须保留在 off-diagonal blocks 中，不能在 `H_0`
上假装成切向导子。

全阶工具还必须与窗口总化分层使用。`J_k` 的函子性只负责“微分仍平方为零”；
若 `P` 是 production 复形、`C` 是关系复形，则真正的组合对象是

```text
Tot(P tensor J_k(C)),
D=d_P tensor 1+(-1)^deg 1 tensor J_k(d_C).
```

Koszul 符号使交叉项抵消，删去符号会留下非零残差。相邻窗口若先证明共同部分
是**字面同基子复形** `B`，则装饰后的共同 bulk 是 `B tensor J_k(C)`，并以
`Cone(id)` 的显式同伦 `H(a,b)=(b,0)` 在整数上范数1收缩。这才是“不乘
Hilbert rank”的机制；同秩、有理同构或相同 Smith 支撑都不能替代字面同基。

由 `s-k` 不变量得到的 all-`q` collar/bulk 前向闭合目前只是支撑证书，因为单个
Spencer successor 并非完整平方为零的四面微分。下一步必须分别交付：

1. `BIR-Hasse strictness`：同一局部化和 monic 全局分辨率在所有相邻截断上给出
   shift-correct、导数支撑闭合的受控链收缩，有限 `J_k(C_rel)` 的饱和 `H_0`、
   评价增广和 `D_p^L_p` 端点在原格中兼容；
2. `FFR-Hasse adjacency`：完整四面带符号微分在 simultaneous forward collar 后
   真正分裂出共同 based subcomplex，并在剩余面上保持 cyclic consumer 与实际
   T2 pullback metric。

因此方法论顺序固定为：完整分辨率 Hasse 化、独立证明严格截断、带符号总化、
识别共同同基复形、先收缩 `Cone(id)`，最后才做 Smith/Gram。任何交换此顺序的
做法都会把形式 coherence、积分饱和或阿基米德度量错误地互相替代。

这里“严格截断”的可迁移证书不是“每个导数矩阵仍是 Groebner 基”，而是窗口内
一个清分母后的链级恒等式

```text
dH+Hd=D^L(id-i pi).
```

对它整体应用 `J_k`，右端仍只有同一个常数 `D^L`，所以 jet 阶和 Betti 数都不
重复增加有限处指数。反之，只知道每个 associated-graded jet 层被 `D^L` 消去，
最坏允许总指数 `D^(L(k+1))`；`Z/D^(L(k+1))Z` 的 `D^L`-进过滤表明此损失在逻辑
上是尖锐的。按当前尺度该乘积指数超临界，因此必须构造上述一份链收缩或等价的
Bockstein splitting，不能靠分层消去拼接。

三个最小失败模型同时规定了附加假设：`x^2 d/dx` 使 `delta^a(x)=a!x^(a+1)`，
故正过滤次数导子需要随 jet 阶增长的 halo；忽略 `S(-1)->S` 的源移位会在零阶
窗口制造假 kernel；对非切向 `(x),delta=d/dx`，`J_1(x)` 在零点的完整逐分量
评价不消失，只能取最低 jet 增广或构造真正 conormal target。主理想 `(x)` 的
shift-correct 有限窗口已通过单位 Smith 因子检查，但任意固定 prime 的统一受控
收缩仍未构造，不能把这个有限正例升级为 Gate G 闭合。

进一步的存在性分析修正了这里最后一句的范围：对已经给出的固定局部化 monic
`t`-饱和 Rees/Schreyer 包，standard-monomial division 与 Schreyer division
确实逐分次给出 deformation retract，清分母指数沿最长 reduction path 计费，故
`L(T)=O_p(T)`。但这个同伦只是系数底环线性的，不是多项式模线性的；直接对它的
“多项式矩阵系数”求导没有定义。可迁移的新工具是在每个有限格上保留 Roy
connection，并对任意底环线性映射使用 Hom 导子

```text
Delta(A)=nabla_out A-A nabla_in.
```

其 Leibniz 恒等式保证 connection-Hasse 块仍满足 `J_h(AB)=J_h(A)J_h(B)`，所以
整个已清分母收缩延拓后仍只付同一个 `D^L`。过滤次数不增的 connection 保持
shift-correct 窗口，并给出
`log ||J_h(H_T)||=O_p(T+h log(T+h+2))`。这闭合的是任意固定 prime 在既定
localized monic 输入下的 relation-factor contraction existence；完整四面 bulk
识别、坏素数处 primitive descent 和 BIR-7 consumer 仍未闭合。

同调扰动还有一个不可省略的账本条件。`eta` 严格降过滤只能保证 Neumann 和有限，
不能保证线性清分母：若第 `s` 层一次同伦花费 `D^s`，连续下降可累积
`D^(T(T+1)/2)`。要用 perturbation 保持 `L=O(T)`，必须另证每条交替
rewrite/perturbation path 的总负赋值为 `O(T)`；一个被所有局部边严格降低的统一
potential 是充分证书。纯 Hasse 延拓应直接使用 connection-Hasse，从而避开这项
二次风险。

### 13.16 先剥离可见单位块，再抽取原始常数秩一商

大型整数端点的自由余核不必阻断常数方向的 Roy 证书，但也不能仅凭一个扭结
因子猜测常数类。实际可复用的审计顺序是：

```text
在原端点中识别可见 unimodular block
  -> 以整行、整列消元得到保持常数行的 Schur complement
  -> 用左核检验 primitive constant 是否落在有理像中
  -> 比较完整矩阵与删常数行矩阵的 determinantal divisor
  -> 构造 aE 的显式整数原像
  -> 构造杀死全部边界而不杀 E 的模素数消费者
  -> 最后核对旧 torsion witness 是否真是常数类。
```

在实际 `144x1164` 四面端点上，`128` 维单位块把问题严格缩到同一对象的
`16x108` Schur complement；两个自由余核泛函都杀死原始常数 `E`，而
`Delta_142/Delta_141=3`。六列显式原像满足 `Mz=3E`，`E` 坐标模 `3`
又证明 `im(M) intersect Z E=3Z E`。这三类证据各司其职：秩比较给出有理
秩一商，determinantal ratio 给出正生成元，模 `3` 消费者排除更小的整数像。

该流程还提供一个重要失败检测：旧三阶类虽然被同一消费者检出，却不等于
常数类；必须显式比较二者之差，而不能把“同阶、同消费者”当作同一个余核类。
因此这是从大矩阵稳定抽取 primitive constant certificate 的通用工具，并非
Roy 全盒小值或乘积公式本身。当前只在一个有限实际端点上闭合；相邻全窗口、
任意关系素理想、高阶 jet 的统一性和同一对象上的 T2 加权度量仍然开放。

同一端点还精确显示了“整数证书不决定度量”的边界。标准 displayed-source
欧氏度量给出 `leverage(E)=32317/420660` 与秩一商
`Gram(Q)=32317/46740`；最小常数增广 `[M|-E]` 把该商实现为
`ker[M|-E]/(ker M direct-sum 0)`。但仅把常数源块权重乘2，`M`、Smith、
常数消费者和正生成元全部不变，leverage 却精确乘2。因此真实 T2 比较必须
显式给出 based maps `S,T` 以及 `G_pull=S^T G_T2 S`；有限处同构、同 Smith
形或同消费者均不能替代 metric pullback。

在实际有限端点上，这个最小接口已经首次实例化：常数 `K` 分块使耦合块
`C=0`，每个 production label 的 `6x6` 源变换块行列式为3、逆分母为3，
而算子范数只为固定常数。它严格给出有限 raw T2 coefficient metric 的
pullback Gram `96951/779`。全源行列式虽为 `3^18`，秩一常数商上的指数仍
只有3；这是“横向 index 不得收费到承重商”的精确示例。全局 weighted/
Birkhoff Gram、evaluation row 和 all-window coupling 仍须另行构造。

联合增长高度账又显示：实际 `Phi_q` 的最大列高度对数主指数为 `32/25`，
小于 `u=27/20`；但 raw Hadamard 与逐 collar-cell determinant 的指数分别为
`107/25` 和 `157/50`，均超临界。故“逐列小值安全”与“全矩阵行列式安全”
是两个互不蕴含的命题；必须先做 based bulk cancellation，再进入 primitive
rank-one leverage，不能把 Hilbert rank 乘回高度账。

### 13.17 固定关系的导数增长只按 Roy 阶数收费

固定关系素理想后，关系生成元和自由分辨率矩阵的多项式次数不再随 `N` 增长。
对 Roy 节点方向 `delta_m`，有限维系数空间上的算子范数为 `O_p(M+1)`，故

```text
|ev(delta_m^r f)| <= C_p(C_p(M+1))^r(r+1)^d.
```

把它代入 Leibniz、conormal 和 Hasse--Schmidt coherence 公式，所有 returned
columns 相对原 Roy jet 的额外对数成本只有 `O_p(K log(M+1)+K)`。在当前参数
`K<=N^(32/25)`、`M<=N^(33/50)`、`u=27/20` 下，该成本是 `o(N^u)`。

这一范式把 RH 中“固定局部数据只产生次主项”的账本迁移到超越数论：先固定
反设关系模型，再让辅助参数趋于无穷；绝不能反过来要求常数对所有关系素理想
一致。它同时给出失败边界：若分辨率秩、次数或 jet coherence 阶数本身随 `N`
无控增长，则上述固定维算子范数论证失效。当前结果关闭小值保持规则，但仍需
全窗口逐列识别才能成为 CRC-6，且完全不提供 CRC-7 的 T2 度量。

## 14. 尚未完成的审计边界

这一节不再用“某结论已经证明”代替“整个方法论已经整理”。从现在起，每条证明主干同时维护四个互不蕴含的状态：

| 状态轴 | 要回答的问题 | 完成证据 |
|---|---|---|
| 结论轴 | 顶层命题是否有可核验 proof term，语句与公理闭包是否正确 | 构建、内核复核、语句与 axiom audit |
| 机制轴 | 结论为何成立，承重引理之间的因果结构是什么 | 源码语义审计、正规化与常数传递重构 |
| 迁移轴 | 哪些部分可抽象为新范式、新思路或工具，哪些依赖 RH 特殊输入 | 可复用接口、证书、反例和失败边界 |
| 集成轴 | 各模块能否在同一参数、格、度量和高度账本上无循环地组合 | 全局依赖图、共同预算与端到端组装 |

只有四轴均闭合，才称该证明分支“整理完成”。因此下列 V/M/L 标签只陈述证据深度，不自动代表方法论完成度。

四轴还必须落实为逐分支的七项资产包，而不能只给概括性评价：

| 资产字段 | 必须保存的内容 | 不合格的替代物 |
|---|---|---|
| 因果主链 | 承重引理的有向链、分支与反馈回路 | 只列定理名或最终结论 |
| 正规化账本 | 对象、测度、格、导数、局部因子、度量和参数的跨模块一致性 | “由标准约定可知”而无逐接口核对 |
| 预算与常数流 | 每个秩、维数、阈值、有限赋值和阿基米德损失的唯一 provider 与计费点 | 用一个未证明共享的全局大常数覆盖全部误差 |
| 可复用接口 | 抽象输入/输出契约、证书、算法和检查器 | 仅复述 RH 专用实现 |
| 失败证书 | 被反例、秩、符号、共同核或复杂度障碍排除的路线 | 只写“尝试失败” |
| 适用边界 | 通用结构与 CM/theta/Hecke/Selmer/自守专用输入的分界 | 把专用能量来源包装成通用黑箱 |
| 形式化与计算工具 | proof-term/compiled slice、语义三角、证书生成与低内存复现 | 文件已读、搜索命中或一次数值实验 |

后续“全量研究”按这七项逐分支补齐。T1--T4 或 Schanuel 迁移实验只用于检验这些资产是否真正可运输，不计入 RH 方法论整理覆盖率；反过来，RH 顶层结论的内核验证也不计作某个迁移工具已经成熟。

七项资产采用四级、不可互相替代的审计：

```text
coverage audit
  -> 七个字段是否存在；
typed-depth audit
  -> 字段是否真的记录了相应类型的机制、账本、接口或失败见证；
branch evidence audit
  -> 这些记录是否锚定到实际 source/formal 对象及可复现检查器；
end-to-end integration audit
  -> 各分支是否在同一对象、量词、常数、格和度量上无循环组合。
```

`computations/rh_seven_asset_package_audit.py` 只验证包结构与三类证据边界，
`computations/rh_methodology_depth_audit.py` 报告登记表中按资产类型可识别的内容；
二者都明确输出 `mathematical_completion_claim=NONE` 或等价的未完成标记。
某分支只有结论、只有足够长的摘要、只有七个标题、只有源码搜索命中，均不能越级
计为方法论完成。最终验收仍要求四轴和端到端对象/预算图同时闭合。

### 14.1 四轴覆盖到什么程度

- 五个导出定理的外部完整构建、语句匹配、公理闭包和多内核复核：V；
- 全工程机械依赖图：外部已提取，V 层事实；
- I1 的 16 模块/44 声明和非正式证明重构：M；
- I2 核心平衡、host facts 主链、旧实现和 20 个 compiled 直接候选已对齐：M；edge table 缺失，传递 constant/axiom slice 与 883 声明去冗余未闭合；
- I3 六个 cohomological suppliers 的源码主证明链：已标记 source proof chain closed，M；最底层通用库逐常量账本未闭合；
- `JacquetShalikaRigidity` 67 文件：全读，M；目录外 published inputs 仍有 L；
- smooth vectors、Satake `T_j`、大量 base-change/theta/induction 子树：重要直接层和多层传递实现已读，M/L 混合；
- slope、division kernel、theta/covolume、trace/frame：最终组装与大量组件已读，部分最深共享叶和精确 compiled descendant reconciliation 仍开放。

### 14.2 明确未完成

1. 1,478,243 个 proof-term 常量的逐声明数学语义说明；
2. 每个大型共享基础库声明与 published claim 的逐项对应；
3. 本机在固定 Lean/Mathlib 版本下的完整低内存重建；
4. III1 的 bulk-cancellation 与 noncircular uniform exponent 已在主源码接口层闭合；仍须审计深层供应商和 compiled closure。III2 已确认单一常数/阈值对所有 row/cover/component 的单层统一性；最终 `CovolumeBoundOfX` assembler 在 `i` 外只选一次 `C1+C2+1`，没有显式行数乘子。仍缺在 `L3` 语义及其实际 consumer 中证明跨约 `sqrt(X)` 长塔的正规化、determinant-line 合成和 joint-descent 摊销；
5. II4 的 provider 分域、接口合并和重复秩风险已复核；`MajPtC` 已确认精确常数 `1`，`CountC` 已确认由有限 Levi 代表集基数供给，且二者只服务 `OOLintSum < top` 的定性换序。后续源码下降已把 local-density 的 rank recursion、Euler transport、一般 `O(absNorm(v)^-2)`、rank-one 上下界和实点 finite-covolume 核心推进到 source-exact；仍开放 QUAL-FINITE 传递闭包、large-gap Bessel/loop 与 real-object energy 定量叶、核心定理到 active family/tower 的量词绑定及 compiled closure；
6. 规格忠实性的三角审计、五类扫描和 `S0--S4` 证据等级已建立并核实代表样本；仍须为所有承重声明填充 semantic interface ledger；
7. 把外部 compiled dependency graph 与本工作区各 role-based 审计批次做无重复、无遗漏的最终 reconciliation。

因此，准确表述是：**顶层 Lean 定理已获强内核验证；大量核心数学链已获深入语义审计；整个百万常量证明的逐声明数学解释仍未完成。**

### 14.3 剩余整理按方法论价值排序

“全量整理”不能退化为按文件名顺序抄写。剩余分支按它们可能改变现有方法论地图的能力排序如下：

| 优先级 | 尚需统一复核的分支 | 必须提取的问题 | 对当前工具链的接口 |
|---:|---|---|---|
| 1 | II4 relative trace/frame 最深叶 | provider-typed 预算图与 rank-charge lint 已建立；`MajPtC/CountC` 是 `QUAL-FINITE`；local-density/covolume 核心已 source-exact；仍须闭合 large-gap Bessel/loop、energy decay、active family/tower 量词绑定和 compiled dependency graph | T2 应让 bulk、signed endpoint、cap/defect 和 metric provider 分立，最后只在共同状态/高度账本合并一次；同时给每个 provider 标注 purpose 与 evidence stage，避免把核心定理误当实例化消费者 |
| 2 | III2 full-tower composition | compactification/top-Chern/nef/短截面/Hilbert--Samuel 已确认单层 row/cover/component 统一；仍须证明跨层正规化、chain-indexed determinant line、`m(X)=O(sqrt X)` 代入和一次摊销 | T4 除 primitive exterior ratio 外，还必须证明 chart/degree/metric 正规化和总过滤长度不重复乘损失 |
| 3 | III1 深层 supplier / compiled closure | bulk 相消、固定 defect 表和外层统一幂的主源码方法论已闭合；仍须核对 `NumberU3U_s` 下 automorphy/norm/auxiliary-prime 及 PT/Euler/local-duality 全声明 | 任意维关系簇中的“bulk 可同时增长、精确复形先相消、边界 defect 再由一次预算控制”范式 |
| 4 | theta/covolume 迭代的最深共享叶 | 方法论 orchestration/direct-supplier 层已闭合：良基进展、一次预算、坏秩稀释、条件刚性；最深几何/Hodge 与 compiled 总账仍待全局 reconciliation | 新的指数--代数缺陷放大器验收标准 |
| 5 | I2 theorem-specific compiled reconciliation | 20 个 direct named compiled 候选与源码级 `ch_balance -> ch_core`、独立 `ch_top` 已确认；仍缺 edge table、精确 constant/axiom slice、883 声明去冗余和最终 compiled call-site composition | 多颜色成本按 Fourier 支撑并集而非颜色数；建立四层 source/member/edge/axiom manifest |
| 6 | corpus-wide semantic interface census | declaration--consumer--supplier 三角、五类扫描与代表高风险样本已闭合；仍须覆盖所有承重 whole-record/typeclass/adapter 通道 | 迁移只接受 normalized contract；permission 分 `full/restricted/adapter-only/excluded/open` |
| 7 | 共享基础库逐常量闭包 | 是否出现改变上述六类机制的新 provider；否则只补逻辑/语义 provenance | 完整性，不自动产生新 Schanuel 工具 |

每个优先分支只有在上述七项资产包全部填充、并通过四轴检查后才算整理完成。早期的“证明角色、可复用机制、失败边界、迁移资产”四项记录保留为摘要，但不能替代正规化、预算/常数流和形式化/计算工具三项明细。文件已读或依赖图已闭合只提供证据状态，不能代替方法论提炼。

## 15. 综合评价

这项 RH/GRH Lean 工作最值得提炼的不是“某个神奇引理”，而是五个组合创新。

1. **窗口化解析**：把全局零点问题压缩到可选择的局部窗口和高阶集中核。
2. **算术缺陷的函子放大**：用 iterated theta lift 替代传统反复微分，使有限处赋值增长而正规化成本保持可控。
3. **多语言局部—整体账本**：有限 Fourier、Galois cohomology、自动表示、几何 period 和 Arakelov slope 被转换成可相加的同一预算。
4. **失败分支刚性化**：提升失败、自守匹配失败或谱不匹配不会被丢弃，而被转成自扭曲、低秩、额外 endomorphism 等可排除对称性。
5. **双层形式化可信度**：内核闭包解决逻辑正确，语义/规格账本解决“证明的是否真是所声称对象”。

这些范式远比“RH 能否直接推出某猜想”更具普适价值。对 Schanuel、周期猜想或其他超越问题，最有希望迁移的是缺陷放大、商格斜率、稀疏谱杀灭器、frame-defect 和双账本验证；最不能直接迁移的是依赖 CM、theta、Hecke、Selmer 和自守 L 函数的特殊算术能量来源。

### 15.6 无逆展开的多项式 gauge 交织法

T2 的第三层表明，直接展开 shifted inverse 会随幂零指数迅速增加非交换
单词。更稳定的范式是先写

```text
B(e)G(e)=G(e-2)H(e),
```

再逐最高次数比较，并用 `A1'` 左乘消去未知的目标系数。它把所有单系数
`I+eY` 统一压缩为秩 `50/51` 的不相容有理系统，而不会误伤双系数情形：
后者的最高层系统秩60、零空间维数140，规范正定行列式候选只在下一像空间
条件失败。该工具的迁移规则是“先交织、再像空间、最后非线性残差”；边界是
不能从一个规范候选失败外推整个多系数族，也不能由形式可解性外推 sectorial
或 weighted-metric 控制。

### 15.7 动力学可见分解与逆首项秩压缩

双系数 gauge 的140维最高层解空间不宜直接交给全变量消元。固定秩6的
`Y2` 投影后，第一像空间条件给出60维 `Y1` 仿射空间；其切向映射
`deltaY1 -> A1' deltaY1` 的秩为1、核维数为59。实际构造采用的 `10+50`
只是参数坐标分块，不是内禀动力学分解。下一残差可在固定少量坐标后对其余
gauge 和目标补空间坐标作线性求解。这给出一条低内存范式：先计算首项算子
的真实可见商，再把坐标分块只当求解策略，不能混同为结构定理。

所得精确有理候选消去 `e^3,e^2,e^1` 三层，且行列式在整个实轴无零点；但
其逆仍是一阶，逆的 Laurent 首项只有秩1。于是“是否真正降到零阶”不再需要
检查完整矩阵函数，而压缩为十个标量组成的秩一方程 `LR0=0`。当前候选的
`LR0` 非零，因此这是近解和终局坐标，不是闭门证书。若完整140维族中能解该
方程，则 `||G||=O(e^2)`、`||G^-1||=O(e)`，真实 `wedge^2` 层的窗口乘积只付
`O(e^6)` 的端点代价；在此之前该范数界仅是条件接口，不能登记为 actual
weighted/Birkhoff Gram。

完整140维最高层族的后续审计进一步给出“逆阶分层的有限 jet 化”：保留
`G^-1=eL+M+e^-1N+e^-2P+...` 的四个首系数，逆阶一条件的切空间约束只需
比较 `e^4,e^3,e^2` 三层，`delta L` 再由下一层显式恢复。当前候选处的扩展
切空间维数190、gauge 投影维数120；终局障碍导数贡献16个独立条件，但仿射
Newton 系统秩为 `226/227`，故这个 chart 中不存在一阶修正。可迁移规则是：
先选逆阶 strata，再用有限 inverse jet 做切空间和增广秩证书；该局部不相容
不能外推为其他分支或完整多项式 gauge 的全局 no-go。

## 16. 主要依据

- `RH-METHODOLOGY-ASSET-REGISTRY.md`
- `RH-LEAN-FULL-AUDIT.md`
- `RH-LEAN-TOP-CHAIN.md`
- `RH-LEAN-I1-LANDAU.md`
- `RH-LEAN-I2-BALANCE.md`
- `RH-LEAN-I3-COHOMOLOGY.md`
- `RH-LEAN-III3-GALOIS-DESCENT.md`
- `RH-LEAN-III4-SMOOTH-VECTORS.md`
- `RH-LEAN-INDUCTION-AUTOMORPHY.md`
- `RH-LEAN-SW-UDBL-RECONCILIATION.md`
- `RH-LEAN-FILE-RECONCILIATION.md`
- `RH-LEAN-FINAL-PACKAGE-FIELDS.md`
- `RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md`
- `RH-HEIGHT-TO-EAJLB-AUDIT.md`
- `RH-TO-SCHANUEL-TRANSFER-2026-11-25.md`
- `RH-THETA-COVOLUME-METHODOLOGY-AUDIT.md`
- `RH-II1-WHOLE-METHODOLOGY-AUDIT.md`
- `RH-I2-METHODOLOGY-RECONCILIATION.md`
- `RH-III2-METHODOLOGY-STATUS.md`
- `RH-III1-UNIFORM-SELMER-METHODOLOGY.md`
- `RH-II4-DEEP-BUDGET-METHODOLOGY.md`
- `RH-INTERFACE-FIDELITY-METHODOLOGY.md`
- `RH-I2-COMPILED-SLICE-STATUS.md`
- `RH-III2-DEEP-SUPPLIER-AUDIT.md`

## 17. 非线性差分 gauge 的双层验收

T2 的第二层计算补出一条可迁移到 RH frame/determinant-line 工具链的
严格规则。设首层正规化后 `B=e^2A2+eA1+O(1)`，稠密 Newton 方程

```text
[A2,X]=0,   A2+[A1,X]+2XA2=0
```

的相容性只证明切空间中存在下降方向。真实差分 gauge 还必须另外核对：

1. `I+eX` 与 shifted gauge 的精确可逆性；
2. 幂零/谱条件及二次反馈 `-e(e-2)XBX` 不重新制造高阶项；
3. 完整有理算子回代，而不是只回代 Laurent 线性化；
4. 后续形式递推、解析/扇区收敛和实际链上的条件数。

当前两个 T2 分支的线性系统分别有 `44`、`43` 维解空间。`c=-1/12` 的规范
特解虽满足秩3、`X^2=0`、`det(I+eX)=1` 与最高两层二次反馈为零，但精确
提取的常数层给出非零秩1 `X A0 X`，所以该点仍会重新制造 `e^2`。这不是整个
仿射空间的 obstruction：在 RREF 方向 `0,1,7` 张成的三参数切片上，全部二次
反馈恰在二维平面 `t7=-48` 消失。最稀疏点给出秩2、平方零的精确剪切；利用
shifted 恒等式和 `XBX` 实际读取的四个有理条目，其阶分别为
`(-2,-1,-1,-1)`，从而严格把最大 Laurent 阶从2降到1。该证书核对了完整
负 Laurent 尾对最高阶的贡献，但没有把冗余的100个最终矩阵条目逐一作 CAS
化简，也没有分类全部44参数二次解族。

另一方面局部
Smith--McMillan determinantal degrees `delta_1=2,delta_2=4` 证明任何无穷远
双有界 rational gauge 都不能把阶降到2以下；后续只能在受控的 polynomial/
非双真 gauge 中搜索。因此新增范式是 **切空间相容性 / 精确群作用 / 局部单位
不变量三账分离**：rank equality 排除线性 obstruction，单个规范截面的失败
不能替代仿射空间上的二次求解，幂零检查仍不替代全层反馈，双有界 no-go 也不
排除允许多项式增长的 frame。详见
`T2-JOINT-DENSE-SECOND-SHEAR-AUDIT.md`、
`T2-JOINT-NONLINEAR-SECOND-SHEAR-AUDIT.md` 与
`T2-JOINT-SMITH-MCMILLAN-BOUNDED-GAUGE-DIAGNOSTIC.md`、
`T2-JOINT-AFFINE-QUADRATIC-SECOND-SHEAR-AUDIT.md`。下一形式层、扇区实现、
cap matching 与 all-`B` 端点估计仍开放。

下一层审计又给出可迁移的“相容但不可用”证书：第二剪切后的阶一首项有
特征多项式 `lambda^9(lambda+12)`，所以常量 gauge 不可能消去它；下一
`I+eY` 线性同调系统虽有4维仿射解族，但每个解都固定
`Y[0,0]=-1/2`，从而在真实格点 `e=2` 或 shifted 格点 `e=4` 奇异。故
线性系统 rank 相容、甚至存在大解族，都不代表得到全局可逆 difference gauge。
更强的完整非线性审计对任意 `Y^2=0` 给出迹障碍：阶一方程左端 `E` 满足
`tr(E)=tr(A)+2tr(YA)` 与 `tr(YE)=tr(YA)`；若 `E=0`，必有 `tr(A)=0`，
但实际阶一首项的迹为 `-12`。因此所有平方零非线性第三剪切均被排除，不依赖
支撑、秩或上一线性族。失败边界仍须保留：幂零指数至少3、多系数 polynomial
gauge、一般 rational/sectorial frame 尚未排除。

## 18. 八维全证明方法论缺口审计

为了避免把“已经提取若干新范式”误写成“整个证明的方法论已经整理完”，现将
全证明按八个互不替代的维度验收：分析机制、代数/几何结构、局部到整体、定量
高度、形式化/Lean 组织、失败模式、可迁移性和迁移边界。完整状态矩阵、每层已有
证据、真实缺口及退出证书见 `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md`。

这次横向审计确认，本文已经覆盖 Landau/Fourier/上同调/Galois/自守/迹公式/
几何/行列式/形式化的主要机制，因此不是结论清单；但端到端层的局部—整体对象
同一性、全链定量常数流和成熟迁移接口仍为开放。尤其不能以已读文件数、Lean
声明数或局部 `closed` 单元格折算总完成率，也不能从这些方法论资产推出 RH、GRH
或 Schanuel 的完成宣称。低内存结构检查由
`computations/rh_whole_methodology_gap_audit.py` 执行；它只检查八维覆盖和缺口
契约，不判断数学真伪。

## 19. 正规形--Morse--扰动的受控收缩范式

`LITERATURE-GROBNER-MORSE-CONTROLLED-CONTRACTION.md` 把 Schreyer/Groebner
正规形、自由复形上的代数离散 Morse 约化和有限同调扰动拆成三个不得混同的
supplier。第一层给 associated-graded based contraction，第二层用单位匹配边的
梯度路径显式写出同伦，第三层只在扰动严格降低有限过滤时作有限求和。由此得到
新的预算规则：分母与阿基米德高度按最大路径长度、分支数和路径权重收费，不能
按 cell 数、Betti 数或全块行列式收费。

该范式的标准输出为 `(d_0,h_0,D_0,delta,F,L)`；consumer 必须逐项核验
`d_0h_0+h_0d_0=D_0 id`、严格降过滤、路径总负赋值、扰动后恒等式、评价与
四面兼容。固定 monic、`t`-饱和局部化 Rees/Schreyer relation-factor 已由
standard-monomial/Schreyer division 和 connection-Hasse 闭合，清分母长度
`L(T)=O_p(T)`；但没有 emitted monic package 的任意素理想及完整积分四面对象仍
开放。尤其严格降过滤只保证 Neumann 和有限，不保证线性分母：逐层成本可累积成
`D^(T(T+1)/2)`，必须另证 path-summability，或在纯 Hasse 情形直接使用
connection-Hasse 避免重复清分母。因此这是 RH 工具链中“形式存在性必须连同
同基常数流一起输出”的新范式，也是 T4 的条件供应器，不是 Gate G 闭门证书。

## 20. 投影兼容与字面共同子复形分账

`T4-FFR-HASSE-ADJACENCY-AUDIT.md` 给出一个可迁移的截断塔失败证书。固定
普通 jet 和 colour cutoff 时，扩大乘子次数 `q` 的旧矩阵确实由新矩阵投影得到；
但 joint growth 中扩大 `B` 或 `R` 会让旧源列在新增目标行出现非零条目。最小
实例的交叉条目都等于 `1`。因此

```text
projection compatibility
  != zero-extension compatibility
  != literal common based subcomplex
  != norm-one Cone(id) cancellation.
```

这四层必须分别验收。只有在相邻实际基中出现同一个微分对角块，且共同块与两侧
residual face 都没有交叉微分，才能按字面消去；否则必须构造 simultaneous
forward collar，或给出显式受控整数换基并把其逆分母、Smith 与 Gram 损失入账。
四面支撑、平方零、同秩或有理同构都不能替代这些条件。

该范式可直接迁移到 RH 的 level/window/cover 塔：逆向投影能证明兼容 family，
却不能单独证明某个共同 determinant line、共同格或共同 based complex 在所有层
以范数一嵌入。退出证书应包含相邻层完整 block differential、无交叉块检查、同一
评价/循环 consumer 和度量限制图。当前 T4 只闭合固定 `B,R` 的 `q` 邻接；完整
signed four-face incidence 与 joint-growth consumer 仍开放。
