# 黎曼猜想证明成果：全量方法论第一遍索引

## 0. 定位与结论边界

本文整理的是当前工作区内 RH 相关材料所包含的**证明方法、局部命题、关键引理族、发现启发式、接口规范、失败模式、形式化工具和可迁移抽象**，不是只摘录一个最终结论。

本文不宣称黎曼猜想已经证明。工作区内存在大量局部证明资产、接口审计、自动检查器和 Lean 导出/重放记录，但这些不等价于一个已经独立核验、无条件、端到端闭合的 RH 证明。尤其要区分：

- `文档化`：命题或方法在文档中被明确陈述；
- `检查器支持`：结构、字段、依赖或接口经过脚本检查；
- `形式化资产支持`：存在 Lean 声明、编译记录或内核重放记录；
- `局部闭合`：某个有限机制或切片达到其自身验收条件；
- `端到端闭合`：从无条件输入到 RH 结论的全部数学链条闭合。当前索引**不记录此状态**。

第一遍覆盖基线：52 份既有的、以 `RH-` 开头的 Markdown 文档，以及当时已有的 28 个 RH 专用检查器；本文件是第 53 份 RH 命名文档，不计入被盘点源。完成契约检查器加入后，第 6 节登记数为 29；后续专题审计器另计。超大 Lean 声明图、外部论文逐页核验、非 `RH-` 命名但被引用的背景材料，列入第 7 节遗漏清单。

## 1. 总体证明架构与方法论主线

当前材料不是一条单线证明，而是五类资产的组合：

1. **解析隔离层**：从对称化、正性或一侧估计中隔离假想异常零点/极点，并把结论压缩成可消费的窗口命题。
2. **有限算术消去层**：用有限 Fourier 选择器、伴随 involution、局部条件和上同调计数，把大部分局部贡献成对消去，只留下显式缺陷。
3. **几何—行列式—高度层**：把 theta、格、余体积、平均斜率、行列式线和高度预算组织成“只收费一次”的定量链条。
4. **自守—Galois 层**：通过局部兼容、base change、automorphic induction/descent、Rankin–Selberg/Whittaker 与刚性输入搬运对象。
5. **可信计算与形式化层**：用对象键、供应者—消费者图、假设账本、源文件哈希、固定工具链、Lean 编译和多内核重放验证工件及接口。

反复出现的新范式不是“某个结论成立”，而是：

- **先固定量词，再构造对象**：先声明统一常数、窗口、素数或覆盖的量词顺序，再进入构造，阻止把依赖偷偷移入选择对象。
- **基于对象身份的接口**：相同秩、相同 Smith 数据或同构类型不代表同一对象；对象键必须贯穿供应者和消费者。
- **大块消去 + 有限缺陷**：通过 involution、mapping cone、Euler characteristic 或 determinant cancellation 消去主体，只核算有限缺陷格。
- **一次收费预算**：秩、分歧、度量异常、除子、分母和 Archimedean 误差分别指定唯一收费点，禁止重复放大。
- **定性输入不得冒充定量供应者**：只有带显式速率、阈值、常数依赖的供应者才能喂给定量消费者。
- **证明工件分层验收**：语句、证明体、供应者、消费者、允许公理、编译切片、内核导出分别审计。
- **失败证书也是成果**：对象不一致、归一化不一致、缺少速率、只存在适配器或循环依赖，都要形成可机器检查的 no-go 条目。

## 2. 逐证明层方法论索引

### B. 共享基础：陈述、对象和接口规范化

- **命题/任务**：把分散的解析、算术、几何、自守和形式化资产整理为可组合的对象—命题—供应者—消费者图。
- **证明机制**：对象键规范化；背景复用图；常数与假设使用账本；权限类别（完整、受限、仅适配器、排除、开放）；接口保真检查。
- **发现启发式**：若两个文档“看起来说同一件事”但对象键、归一化或量词不同，先视为不同命题，直到显式构造桥接引理。
- **依赖**：各层公开接口、源文件/版本信息、消费者字段、假设清单。
- **可迁移抽象**：typed supplier、object identity manifest、hypothesis-use ledger、permission lattice。
- **RH 特有部分**：L-函数、自守表示、Selmer/局部条件等具体对象类型。
- **Schanuel 候选用途**：统一指数点、对数向量、代数关系格、周期格和行列式消费者的身份，防止“同维度即同对象”。
- **验证状态**：文档化并有多份 seven-asset/interface checker 支持；数学端到端组合仍未闭合。

### I1. 单侧 Landau / 极点—零点隔离

- **命题/关键引理族**：由 `formB`、窗口假设和 Landau 型不等式导出指定窗口内的零点隔离或 `zeroFreeOn` 消费接口。
- **证明机制**：对称化函数；选取最近异常对象；把其他项控制为一侧符号；显式追踪窗口宽度、阈值和极点贡献；区分实零点与非实零点分支。
- **发现启发式**：不必同时精确估计所有零点；先把“最危险对象”隔离，再让其余谱贡献只通过符号或粗界进入。
- **依赖**：解析延拓/函数方程类输入、零点或极点数据、窗口归一化、一侧估计的常数账本。
- **可迁移抽象**：nearest-exceptional-object isolation；windowed contradiction；one-sided positivity certificate。
- **RH 特有部分**：具体 L-函数零点、极点和临界带几何。
- **Schanuel 候选用途**：隔离最小代数关系或最小线性形式，再用其余关系的单侧能量/高度界逼出矛盾。
- **验证状态**：局部文档、接口审计和 Lean 切片有支持；完整解析输入和最终消费链为部分状态。

### I2. 有限 Fourier 平衡与伴随消去

- **命题/关键引理族**：有限字符和局部项满足主平衡式；惰性/分歧支撑、伴随配对和 factor-two 账目精确一致。
- **证明机制**：稀疏 Fourier 选择器挑出目标分量；partner involution 成对消去；显式 floor/cutoff；有限群字符正交性；例外固定点单独计费。
- **发现启发式**：先寻找让绝大多数项自动为零的选择器，再估计剩余项，比逐项给界更稳定。
- **依赖**：有限交换群、字符表、局部支撑分类、involution 与固定点清单。
- **可迁移抽象**：sparse harmonic selector；pairing cancellation；finite-support certificate；exact factor ledger。
- **RH 特有部分**：素位、局部字符、分歧/惰性分类。
- **Schanuel 候选用途**：在有限商上的指数/对数关系中筛出特定关系类，成对消除非目标贡献。
- **验证状态**：机制是当前材料中最完整的局部层之一；编译边界和跨层对象桥仍为部分状态。

### I3. 上同调、局部条件与 mapping-cone 缺陷

- **命题/关键引理族**：带框架的 Selmer/obstruction 计数由全局 Euler 项、局部条件和有限缺陷决定；mapping cone 的微分平方为零。
- **证明机制**：以局部条件映射构造 mapping cone；Poitou–Tate/Euler characteristic 消去主体；六类局部分支逐项分类；只保留 defect table 中的例外格。
- **发现启发式**：把“局部条件不完全匹配”编码为链复形而不是散乱误差；同调消去后，复杂性集中到有限缺陷群。
- **依赖**：局部/全局上同调、对偶性、局部条件映射、有限性和基点/框架选择。
- **可迁移抽象**：based mapping cone；bulk cancellation plus bounded defect；local-condition compiler。
- **RH 特有部分**：Selmer 群、Galois 上同调和 Poitou–Tate 输入。
- **Schanuel 候选用途**：将局部对数选择、分支选择或嵌入兼容性的失败组织成缺陷复形，而非直接估计所有不兼容项。
- **验证状态**：构造和若干源路由已文档化；深层对偶性供应者及全编译闭合仍为部分状态。

### I4. 同时辅助素数选择

- **命题/关键引理族**：一次选择一组辅助素数，使有限多个局部、Frobenius、独立性和大小条件同时成立。
- **证明机制**：先固定所有量词和宿主条件；对坏事件做二阶矩/密度预算；给出显式阈值；最后执行 simultaneous selection。
- **发现启发式**：不要为每个条件依次选素数并破坏前面条件；把所有失败条件并入一个坏事件预算。
- **依赖**：素数分布或 Chebotarev 型供应者、独立性/相关性估计、显式阈值。
- **可迁移抽象**：quantifier-first selector；finite bad-event accounting；host-admission certificate。
- **RH 特有部分**：Frobenius 类与具体局部表示条件。
- **Schanuel 候选用途**：同时选择多个赋值/嵌入或辅助代数点，使独立性、非消失和高度条件共同满足。
- **验证状态**：seven-asset 文档与检查器存在；解析分布供应者和跨层消费仍需独立核验。

### II1. 迭代 theta 与强制整除

- **命题/关键引理族**：theta 迭代使有限除子或格的余体积产生可计算位移，并通过 `linkDIVt`、floor/slope 预算进入消费者。
- **证明机制**：反复施加 theta 变换；在对偶格/行列式线中记录整除增量；有限除子只收费一次；把离散 floor 误差与连续斜率分离。
- **发现启发式**：迭代变换的价值不只是渐近平滑，还可累积出整数性或整除性，形成比纯解析界更刚性的证书。
- **依赖**：theta 构造、对偶格、除子和格的兼容、斜率/余体积桥。
- **可迁移抽象**：iterated transform forcing divisibility；discrete/continuous budget split。
- **RH 特有部分**：theta/CM/自守格的具体来源。
- **Schanuel 候选用途**：对指数矩阵或周期矩阵迭代正规化，尝试把小行列式转成不可能的高整除度。
- **验证状态**：文档化和结构检查支持；关键几何供应者与最终定量链为部分状态。

### II2. 平均 Bost 斜率、框架缺陷与行列式线

- **命题/关键引理族**：平均斜率由 trace-dual quotient metric、框架缺陷和有限项共同控制，且不会重复乘 Hilbert rank。
- **证明机制**：将误差拆为四类 charge；使用饱和/本原子格和 determinant of cohomology；余体积转为平均斜率；每类度量异常指定唯一收费点。
- **发现启发式**：先问“误差在哪个几何对象上产生”，再问“界多大”；这能阻止同一秩或度量缺陷在多层重复放大。
- **依赖**：范数格、商度量、饱和性、行列式线、Bost/Arakelov 斜率公式。
- **可迁移抽象**：frame-defect certificate；primitive quotient lattice；once-paid metric anomaly。
- **RH 特有部分**：具体自守/算术几何塔中的 Bost 斜率。
- **Schanuel 候选用途**：对对数关系格取本原饱和，比较 Gram 行列式、指数映射核和高度行列式，避免非本原指数造成虚假小量。
- **验证状态**：多份 slope/determinant 文档和检查器支持结构；从几何输入到目标下界仍未全闭合。

### II3. Archimedean 高度预算

- **命题/关键引理族**：在 product-one 归一化下，Archimedean 各位贡献的精确均值和总高度满足统一预算。
- **证明机制**：逐位账本；exact mean；归一化后消去公共漂移；对大/小嵌入分别收费；记录误差唯一来源。
- **发现启发式**：高度不应先压成一个粗标量；保留位级向量到最后，才能看见乘积公式和均值消去。
- **依赖**：嵌入集合、局部范数、乘积公式、Archimedean 估计。
- **可迁移抽象**：place ledger；exact-mean normalization；no-double-counting height compiler。
- **RH 特有部分**：自守度量和相关 Archimedean 局部因子。
- **Schanuel 候选用途**：直接适用于对数向量的嵌入分解与高度—行列式比较。
- **验证状态**：方法和预算字段已文档化；深层 Archimedean 供应者为部分状态。

### II4. 相对迹、frame 估计与定量供应者

- **命题/关键引理族**：相对迹/Rankin–Selberg/Whittaker 输入给出带显式速率和 cutoff 的 frame 估计，可被后续定量层消费。
- **证明机制**：Poisson/迹公式展开；Bessel 或能量界；last-row cutoff；将定性非消失和定量速率分为不同 provider 类型；秩只在指定节点收费。
- **发现启发式**：文献中的“存在”“趋于零”“非消失”不能直接接到需要数值阈值的消费者；必须补成速率提供者或拒绝连接。
- **依赖**：局部测试函数、测度归一化、Whittaker 模型、迹公式、误差速率。
- **可迁移抽象**：qualitative-to-quantitative gate；provider-typed rate；rank-charge lint。
- **RH 特有部分**：Rankin–Selberg、Jacquet–Shalika 和具体自守谱。
- **Schanuel 候选用途**：任何通过均值/能量证明存在良好指数点的方案，都应显式输出速率和可执行阈值。
- **验证状态**：provider reconciliation 和 deep-budget 文档存在；速率供应者的数学充分性仍需逐源核验。

### III1. Selmer—障碍族计数

- **命题/关键引理族**：由带框架的 obstruction relation、共享局部预算和有限 lift 分支控制一族对象的数量。
- **证明机制**：把族成员送入共同 mapping cone；复用一次局部预算；按 lift 类型分支；用有限缺陷群控制纤维。
- **发现启发式**：族计数的关键是共享约束，而不是给每个成员独立估计；公共复形能把指数级重复成本压成一个缺陷维数。
- **依赖**：I3 上同调层、局部 lift 分类、有限性、统一常数。
- **可迁移抽象**：shared-defect family counting；uniform obstruction compiler。
- **RH 特有部分**：Selmer/Galois 族。
- **Schanuel 候选用途**：计数具有相同局部对数约束或相同指数像的关系格/代数点族。
- **验证状态**：方法包与审计存在；统一深层供应者为部分状态。

### III2. 几何覆盖—余体积塔

- **命题/关键引理族**：各层几何覆盖估计按正确量词和归一化组合，最终输出单一余体积界。
- **证明机制**：层级正规化；cover estimate；链组合证书；所有局部体积因子先转成共同尺度；全塔只执行一次 covolume assembly。
- **发现启发式**：每层看似正确的界不保证可组合；必须检查常数是否统一、对象是否同一、方向是否匹配、覆盖次数是否重复收费。
- **依赖**：theta/CM 几何、覆盖度、度量归一化、II2 行列式桥。
- **可迁移抽象**：quantifier-first cover estimate；chain-composition certificate；one-budget covolume assembler。
- **RH 特有部分**：具体 theta/CM 几何塔。
- **Schanuel 候选用途**：把局部对数图、周期格和指数像的覆盖估计组合成统一余体积下界。
- **验证状态**：seven-asset 与 supplier audit 存在；链组合被材料本身标为开放/部分。

### III3. Galois/局部输入保真

- **命题/关键引理族**：Frobenius、Weil–Deligne、spherical/Iwahori 等局部数据以同一对象身份进入全局消费者，闭合极限和分支条件不丢失。
- **证明机制**：published/internal/consumer 三层图；对象键；closed Frobenius limit；假设使用账本；逐字段适配器。
- **发现启发式**：最危险的错误往往不是局部定理错，而是把正确定理接到错误对象或错误归一化上。
- **依赖**：局部 Langlands/Galois 对应、表示的模型、源文献和适配器声明。
- **可迁移抽象**：literature supplier fidelity；closed-limit manifest；field-level adapter audit。
- **RH 特有部分**：局部 Galois 表示、自守局部分量。
- **Schanuel 候选用途**：外部超越数论下界必须逐字段核对数域、嵌入、对数分支、归一化高度和线性形式。
- **验证状态**：专门文档、Lean 审计和脚本存在；完整外部文献复核不在本轮完成范围。

### III4. 光滑向量、局部—整体自守性与归纳/下降

- **命题/关键引理族**：局部光滑向量和兼容数据可进入 automorphic induction/base change/descent 消费者；自扭与下降障碍被显式分支。
- **证明机制**：局部—整体兼容；二次/可解塔归纳；自扭检测；下降障碍；自守刚性辨认全局对象。
- **发现启发式**：构造和下降是两个不同方向的接口；“能上推”不意味着“能唯一降回”，障碍应独立成证书。
- **依赖**：光滑表示、base change、automorphic induction、multiplicity/rigidity 输入。
- **可迁移抽象**：constructor/descent split；self-twist obstruction；local-global identity certificate。
- **RH 特有部分**：自守表示及其局部分量。
- **Schanuel 候选用途**：可能对应从有限扩张上获得线性独立，再下降到基域时记录共轭和扭曲障碍；目前只是类比。
- **验证状态**：层级文档与 Lean 审计存在；深层自守供应者未在本轮逐文献闭合。

### R. Jacquet–Shalika / Rankin–Selberg 非消失与刚性

- **命题/关键引理族**：按低秩/等秩分支建立卷积、测度归一化、非消失和全局对象刚性。
- **证明机制**：分支化积分表示；局部模型选择；卷积与测度常数账本；由相等的局部数据推出全局辨认。
- **发现启发式**：不同秩分支若共享同一伪接口，容易隐藏额外极点或归一化因子；应保留分支而不是过早统一。
- **依赖**：Whittaker 模型、局部积分、乘积公式、强 multiplicity one/刚性。
- **可迁移抽象**：branch-separated nonvanishing；normalization manifest；rigidity consumer。
- **RH 特有部分**：自守 L-函数和 Jacquet–Shalika 理论。
- **Schanuel 候选用途**：设计非消失证书时保留退化/非退化秩分支，并用刚性区分真实关系和坐标伪影。
- **验证状态**：seven-asset 包存在；外部解析定理未在第一遍逐页核验。

### U. Theta、base change 与 automorphic induction

- **命题/关键引理族**：theta 构造、base-change 塔、automorphic induction 和 descent 共同提供所需全局对象，同时显式处理 self-twist。
- **证明机制**：构造器—适配器—消费者链；逐层 base change；归纳与下降分开；自扭和不可降障碍单列。
- **发现启发式**：把“对象存在”拆成构造、兼容、身份和可下降四张证书，避免一个黑箱 existence 覆盖全部义务。
- **依赖**：III3/III4、theta 对应、自守刚性。
- **可迁移抽象**：four-certificate object construction；tower induction with descent obstruction。
- **RH 特有部分**：自守/CM/theta 对象。
- **Schanuel 候选用途**：构造特殊指数点后，分别证明存在、域兼容、对象身份和从扩域下降。
- **验证状态**：方法包、Lean induction 审计存在；外部供应者仍为部分状态。

### D. 行列式—斜率跨层桥

- **命题/关键引理族**：饱和 determinant line、平均斜率和余体积之间可转换，且秩、指数和局部缺陷不会在不同公式中重复收费。
- **证明机制**：primitive/saturated sublattice；exterior power；determinant of cohomology；Smith 数据只作为证书之一，不能代替对象身份；统一 charge ledger。
- **发现启发式**：行列式小量问题先分离“非本原指数”与“真正几何退化”；否则容易把有限指数误判为超越逼近。
- **依赖**：II2、III2、有限生成格、范数和行列式线。
- **可迁移抽象**：primitive quotient lattice；exterior-content certificate；determinant-line ratio；rank-charge lint。
- **RH 特有部分**：相关几何塔和自守对象提供的格。
- **Schanuel 候选用途**：这是最直接的候选核心：把代数线性关系、对数矩阵、周期格和高度统一到本原行列式线上。
- **验证状态**：专门 seven-asset 包与审计脚本存在；无限维/极限桥和目标下界仍未闭合。

### D∞. 有限维到无限行列式的传递

- **命题/关键引理族**：有限维截断的行列式/斜率预算在适当一致性下传递到无限对象或极限对象。
- **证明机制**：截断系统、相容映射、误差统一性、极限交换条件和 determinant normalization。
- **发现启发式**：所有有限维截断都成立，不自动推出无限极限成立；必须单列紧性、一致可积或尾项控制。
- **依赖**：有限维 D 层、极限拓扑、统一尾界、归一化兼容。
- **可迁移抽象**：finite-to-infinite transfer checklist；uniform-tail certificate。
- **RH 特有部分**：谱/自守无限对象的具体拓扑。
- **Schanuel 候选用途**：若使用无限指数族或无限 Toeplitz 矩阵，必须先建立统一尾项证书。
- **验证状态**：存在专门 audit 文档；第一遍只确认其为未完全闭合的接口层。

### H. 高度到 EAJLB/目标下界的桥

- **命题/关键引理族**：将 Archimedean/算术高度预算转成最终消费者需要的有效联合下界。
- **证明机制**：统一归一化；核对高度定义；把定性高度结论升级为带常数的 lower-bound provider；检查目标消费者的量词方向。
- **发现启发式**：高度上界、下界和非消失三者方向不同，不能靠同名字段互换。
- **依赖**：II3、D、目标 lower-bound 语句及其常数。
- **可迁移抽象**：height-provider type system；directionality check。
- **RH 特有部分**：EAJLB 的具体目标对象。
- **Schanuel 候选用途**：连接 Baker 型线性形式下界、点高与行列式下界。
- **验证状态**：有专门 audit；供应者—消费者闭合为部分状态。

### E. 端到端装配

- **命题/任务**：把 I1–I4、II1–II4、III1–III4、R/U/Y/D/H 和形式化层按对象、量词和预算顺序装配。
- **证明机制**：因果图；全局 object manifest；统一常数注册；charge ledger；开放义务不得被 adapter 默认值吞掉。
- **发现启发式**：端到端失败通常发生在层间：对象不同、量词倒置、定量速率缺失、归一化不一致或同一误差重复收费。
- **依赖**：所有前述层以及每条桥接引理。
- **可迁移抽象**：proof DAG；global object/quantifier/budget manifest；open-obligation gate。
- **RH 特有部分**：最终从这些对象导向 RH 的解析消费语句。
- **Schanuel 候选用途**：建立独立的 Schanuel proof DAG，而不是把 RH 的具体对象机械替换成指数对象。
- **验证状态**：end-to-end seven-asset 文档和 gap matrix 存在；开放/部分项仍在，因此不得宣称 RH 已证明。

### L. Lean 工件、内核导出与规格完整性

- **命题/任务**：确认声明来自指定语料版本，使用固定工具链可构建、可导出、可被多个内核重放，并追踪供应者和允许公理。
- **证明机制**：source commit/hash；pinned toolchain；外部构建；statement/body/supplier/consumer/axiom/export 多层检查；top-chain 图；kernel replay。
- **发现启发式**：定理名、类型签名通过和内核接受，只说明形式对象在给定公理/定义下成立；仍须审计定义是否空洞、字段是否 vacuous、适配器是否偷渡结论。
- **依赖**：Lean 源、构建环境、导出格式、内核、声明依赖图。
- **可迁移抽象**：artifact provenance；specification-integrity audit；multi-kernel replay；declaration-to-consumer census。
- **RH 特有部分**：RH 语料中的具体声明和对象。
- **Schanuel 候选用途**：未来把每个 Schanuel 候选引理的陈述、证明体、外部公理和消费者分别审计。
- **验证状态**：工作区记录了大规模语料索引、顶层链、编译/导出/重放审计；第一遍未逐一阅读全部声明，且形式化验收不构成端到端数学真实性证明。

## 3. 十八个七项资产包的固定字段台账

本节专供自动覆盖审计。每个现有七项资产包单独成项；八个字段标签不省略、不合并。这里的“七项资产包”是文档类型名称，不表示其数学义务已经闭合。

### A01. `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：统一对象、陈述、供应者、消费者和假设账本的共享底座。
- **承重机制**：对象键、接口保真、权限类别和背景复用图。
- **发现路径**：由跨文档同名对象不一定同一、接口字段漂移等失败模式反推。
- **依赖与正规化**：依赖各层公开接口；对象身份和正规化必须显式登记。
- **预算流**：本层不制造解析预算；负责登记常数和收费点的所有权。
- **可迁移抽象**：object manifest、typed supplier、hypothesis-use ledger。
- **RH 特有边界**：具体 L-函数、自守、Galois 和 Selmer 对象不迁移。
- **验证状态**：有资产包及专用检查器；端到端对象同一性仍开放。

### A02. `RH-I1-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：把 Landau 型解析输入压缩成窗口化异常零点隔离接口。
- **承重机制**：对称化、最近异常对象、一侧符号和窗口常数。
- **发现路径**：先隔离最危险零点，再粗控其余谱贡献。
- **依赖与正规化**：依赖 pole/zero 数据、窗口假设和函数正规化；具体全局来源部分开放。
- **预算流**：窗口宽度、极点项和非目标零点贡献各自收费。
- **可迁移抽象**：nearest-exceptional-object isolation、windowed contradiction。
- **RH 特有边界**：L-函数零点、极点和临界带几何。
- **验证状态**：有资产包、具体接口审计和 Lean 层文档；完整解析消费链部分开放。

### A03. `RH-I2-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：建立有限字符平衡、局部支撑和伴随配对的精确消去。
- **承重机制**：稀疏 Fourier 选择器、字符正交、partner involution、固定点分类。
- **发现路径**：优先构造自动消零选择器，再核算有限例外项。
- **依赖与正规化**：依赖有限群、字符表、惰性/分歧分类和 cutoff 约定。
- **预算流**：factor-two、floor/cutoff 和 involution 固定点只各收费一次。
- **可迁移抽象**：sparse harmonic selector、pairing cancellation、finite-support certificate。
- **RH 特有边界**：素位及局部字符数据。
- **验证状态**：局部机制较完整且有专用检查器；跨层编译边界仍为部分状态。

### A04. `RH-I3-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：把局部条件和全局上同调组织成可计数的有限缺陷。
- **承重机制**：based mapping cone、平方零微分、Euler/Poitou–Tate 消去、局部分支表。
- **发现路径**：将局部不匹配编码为复形，令主体同调消去后只留 defect cells。
- **依赖与正规化**：依赖局部/全局上同调、对偶性和基点选择；深层供应者部分开放。
- **预算流**：全局 Euler 主体消去；只对有限局部缺陷和框架项收费。
- **可迁移抽象**：bulk cancellation plus bounded defect、local-condition compiler。
- **RH 特有边界**：Selmer、Galois cohomology 和 Poitou–Tate 输入。
- **验证状态**：有资产包、Lean 审计和检查器；完整对偶性供应者链未全核。

### A05. `RH-I4-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：同时选择满足多组局部和独立性约束的辅助素数。
- **承重机制**：量词优先、坏事件合并、二阶矩/密度预算和显式阈值。
- **发现路径**：由逐次选择会破坏既有条件的问题改为一次 simultaneous selection。
- **依赖与正规化**：依赖素数分布/Chebotarev 类供应者及统一宿主条件；精确来源需复核。
- **预算流**：每类坏事件进入一个总失败概率/密度预算。
- **可迁移抽象**：quantifier-first selector、finite bad-event accounting。
- **RH 特有边界**：Frobenius 类和局部表示条件。
- **验证状态**：有资产包和专用检查器；外部分布供应者及最终消费仍开放/部分。

### A06. `RH-II1-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：把迭代 theta 变换转成整除、除子位移和余体积信息。
- **承重机制**：theta 迭代、对偶格、`linkDIVt`、离散 floor 与连续 slope 分离。
- **发现路径**：利用重复变换累积整数性，而不只提取渐近平滑。
- **依赖与正规化**：依赖 theta/CM 构造、格与除子的兼容及度量归一化。
- **预算流**：有限除子只收费一次；floor 误差与 slope 误差分账。
- **可迁移抽象**：iterated transform forcing divisibility、discrete/continuous split。
- **RH 特有边界**：theta/CM/自守格的来源。
- **验证状态**：有资产包、总体方法审计和检查器；几何供应者到消费者链部分开放。

### A07. `RH-II2-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：将框架缺陷、商度量和平均 Bost 斜率接到行列式/余体积。
- **承重机制**：trace-dual quotient metric、饱和格、determinant line 和四类 charge。
- **发现路径**：先定位误差所在几何对象，再界定大小，阻止秩重复放大。
- **依赖与正规化**：依赖范数格、商度量、饱和性和 Bost/Arakelov 公式。
- **预算流**：框架、度量、有限指数和秩各指定唯一收费点。
- **可迁移抽象**：frame-defect certificate、primitive quotient lattice、rank-charge lint。
- **RH 特有边界**：具体算术几何塔中的 Bost 斜率。
- **验证状态**：有资产包、专门方法文档和检查器；目标下界连接仍部分开放。

### A08. `RH-II3-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：给出 Archimedean 位级高度和精确均值预算。
- **承重机制**：product-one 正规化、place ledger、exact mean 和局部大小分支。
- **发现路径**：保留位级向量直到乘积公式完成消去，避免过早压成粗标量。
- **依赖与正规化**：依赖嵌入、局部范数、乘积公式和 Archimedean 度量。
- **预算流**：各 place 贡献和公共漂移分账；每项误差只在来源处收费。
- **可迁移抽象**：place ledger、exact-mean normalization、height compiler。
- **RH 特有边界**：自守 Archimedean 局部因子。
- **验证状态**：有资产包、预算方法文档和检查器；深层局部估计仍需逐源核验。

### A09. `RH-II4-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：由相对迹/Whittaker 输入提供可被定量消费者使用的 frame 估计。
- **承重机制**：迹公式/Poisson、能量或 Bessel 界、last-row cutoff、速率 provider 类型。
- **发现路径**：识别“趋零/非消失”不能供应显式阈值，因而分开定性和定量接口。
- **依赖与正规化**：依赖测试函数、测度、Whittaker 模型和迹公式正规化。
- **预算流**：谱误差、cutoff 尾项和秩费用分账；秩只在指定节点收费。
- **可迁移抽象**：qualitative-to-quantitative gate、provider-typed rate。
- **RH 特有边界**：Rankin–Selberg/Jacquet–Shalika 自守谱。
- **验证状态**：有资产包、速率调和/深预算文档和检查器；速率充分性部分开放。

### A10. `RH-III1-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：用共享障碍关系和局部预算控制 Selmer 型对象族的数量。
- **承重机制**：共同 mapping cone、有限纤维、local lift 分支和 uniform obstruction。
- **发现路径**：把每个族成员的重复约束提取成共享复形和统一缺陷维数。
- **依赖与正规化**：依赖 I3、局部 lift 分类和统一常数；深层统一性输入部分开放。
- **预算流**：局部预算全族复用一次，剩余按有限缺陷/纤维收费。
- **可迁移抽象**：shared-defect family counting、uniform obstruction compiler。
- **RH 特有边界**：Selmer/Galois 族。
- **验证状态**：有资产包、uniform methodology 和检查器；深层供应者仍为部分状态。

### A11. `RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：将多层几何覆盖估计组合为单一余体积消费者。
- **承重机制**：层级正规化、cover estimate、chain-composition certificate、one-budget assembler。
- **发现路径**：由逐层正确却无法组合的常数/对象/方向错配问题反推。
- **依赖与正规化**：依赖 theta/CM 几何、覆盖度和共同度量尺度。
- **预算流**：覆盖次数、局部体积和全局余体积必须避免重复收费。
- **可迁移抽象**：quantifier-first cover estimate、chain-composition certificate。
- **RH 特有边界**：具体 theta/CM 几何塔。
- **验证状态**：有资产包、状态/供应者审计和检查器；链组合明确开放/部分。

### A12. `RH-III3-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：保证局部 Galois/表示数据以正确对象和字段进入全局消费者。
- **承重机制**：published/internal/consumer 图、对象键、closed Frobenius limit、字段适配器。
- **发现路径**：由“局部定理正确但接错对象/正规化”的接口失败反推。
- **依赖与正规化**：依赖局部 Langlands/Galois、模型选择和源文献正规化。
- **预算流**：本层主要传递身份和假设；任何局部误差必须保留原供应者收费点。
- **可迁移抽象**：literature supplier fidelity、field-level adapter audit。
- **RH 特有边界**：Frobenius、Weil–Deligne、spherical/Iwahori 数据。
- **验证状态**：有资产包、Lean descent 审计和检查器；外部文献逐页核验未完成。

### A13. `RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：提供分秩的自守积分、非消失和全局刚性接口。
- **承重机制**：低秩/等秩分支、Whittaker 卷积、测度正规化和 rigidity consumer。
- **发现路径**：识别过早合并秩分支会隐藏极点、测度因子或退化情形。
- **依赖与正规化**：依赖局部积分、Whittaker 模型、乘积测度和强刚性输入。
- **预算流**：局部测度常数、分支例外和谱误差分别登记。
- **可迁移抽象**：branch-separated nonvanishing、normalization manifest。
- **RH 特有边界**：Jacquet–Shalika/Rankin–Selberg 自守理论。
- **验证状态**：有资产包和专用检查器；原始外部解析定理未逐页复核。

### A14. `RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：经 theta、base change、automorphic induction/descent 构造并辨认全局对象。
- **承重机制**：构造器—适配器—消费者链、塔式归纳、自扭检测和下降障碍。
- **发现路径**：把黑箱“存在”拆成构造、兼容、身份、可下降四张证书。
- **依赖与正规化**：依赖 III3/III4、theta 对应、base change 和自守刚性。
- **预算流**：主要是对象/障碍流；若有次数或导子增长，需在塔中逐层登记，精确数值开放。
- **可迁移抽象**：four-certificate construction、tower induction with descent obstruction。
- **RH 特有边界**：theta/CM/自守表示和自扭。
- **验证状态**：有资产包、Lean induction 文档和检查器；外部供应者部分开放。

### A15. `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：把饱和格、行列式线、平均斜率和余体积组成跨层桥。
- **承重机制**：primitive/saturated lattice、exterior power、determinant of cohomology、Smith/对象身份分离。
- **发现路径**：先分离非本原有限指数与真正几何退化，避免虚假小行列式。
- **依赖与正规化**：依赖 II2、III2、范数格和一致 determinant normalization。
- **预算流**：秩、有限指数、局部缺陷和度量异常各只收费一次。
- **可迁移抽象**：primitive quotient lattice、exterior content、determinant-line ratio。
- **RH 特有边界**：提供这些格的 RH 自守/几何对象。
- **验证状态**：有资产包和专用检查器；无限极限及目标下界仍开放/部分。

### A16. `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：审计语料声明、供应者、消费者和适配器是否忠实对齐。
- **承重机制**：声明—消费者 census、权限类别、对象键和假设使用清单。
- **发现路径**：由“有同名声明”被误当作“消费者义务已满足”的规格漏洞反推。
- **依赖与正规化**：依赖完整语料索引、源哈希、字段定义和声明依赖图。
- **预算流**：不产生数学误差预算；负责阻止未知/开放供应者被零成本接入。
- **可迁移抽象**：corpus-interface manifest、permission lattice、adapter audit。
- **RH 特有边界**：RH 语料的具体声明和字段。
- **验证状态**：有资产包和专用检查器；超大语料逐声明语义复核未完成。

### A17. `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：装配所有层的对象、量词、供应者、消费者和开放义务。
- **承重机制**：proof DAG、global object manifest、quantifier registry、charge ledger、open gate。
- **发现路径**：由层内局部正确但层间对象/量词/速率不匹配的失败反推。
- **依赖与正规化**：依赖所有 I/II/III、R/U/Y/D/H/L 层；全局正规化尚未全核。
- **预算流**：汇总所有常数和误差，检查重复收费与遗漏收费。
- **可迁移抽象**：global proof manifest、open-obligation gate、end-to-end dependency audit。
- **RH 特有边界**：最终指向 RH 的解析消费者和具体对象链。
- **验证状态**：有资产包和专用检查器；gap matrix 仍含开放/部分项，不构成 RH 证明。

### A18. `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md`

- **证明角色**：验证形式化工件的来源、声明导出、构建和多内核重放。
- **承重机制**：source hash、固定工具链、statement/body/axiom/export 分层、kernel replay。
- **发现路径**：由“定理名存在/类型通过”不足以证明规格非空洞的问题反推多层验收。
- **依赖与正规化**：依赖 Lean 源、语料版本、导出格式和内核；数学定义语义仍需规格审计。
- **预算流**：无数学误差预算；追踪信任基、允许公理和未验证适配器。
- **可迁移抽象**：artifact provenance、specification-integrity audit、multi-kernel replay。
- **RH 特有边界**：RH V1 语料及其声明图。
- **验证状态**：有资产包和专用检查器，工作区记录构建/导出/重放；逐声明语义及端到端数学真实性开放。

## 4. 可迁移到 Schanuel 的候选工具箱

以下仅是候选用途，不是已经导出 Schanuel 证明：

| 工具 | 从 RH 材料提炼出的抽象 | Schanuel 中可能承载的对象 | 当前瓶颈 |
|---|---|---|---|
| 本原商格 | 先饱和再比较指数和余体积 | 代数关系格、对数关系格 | 缺少足够强的无条件行列式下界 |
| 外幂 content | 用 minors/Smith 数据分离有限指数 | 对数矩阵的最大秩 minors | 对象身份和高度归一化需统一 |
| 行列式线比值 | 把多种局部量装进一维范数对象 | 指数像、周期格、对数格 | 需建立真正的超越输入 |
| mapping cone 缺陷 | 主体同调消去，只留有限 defect | 对数分支、局部嵌入兼容失败 | 尚无自然且有效的复形模型 |
| 稀疏 Fourier 选择器 | 选择目标关系类并成对消去 | 有限商上的指数关系 | 连续/无限部分如何接入未明 |
| 同时选择器 | 一次满足多组局部非消失条件 | 辅助赋值、嵌入、代数点 | 需要适用的分布/独立性定理 |
| 精确 Gram/余体积 | 保留完整矩阵而非粗范数乘积 | 对数向量、周期向量 | 需避免把数值非退化当作证明 |
| 一次收费账本 | 防止度、秩、高度和分母重复放大 | Baker 型估计组合 | 各供应者常数依赖需重建 |
| 定量 provider 类型 | 拒绝“存在/趋零”喂给有效阈值 | 线性形式下界、非消失 | 现有输入可能只有定性版本 |
| 规格完整性审计 | 定义—定理—消费者同时核验 | Schanuel Lean 形式化 | 尚未建立专门语料和端到端规格 |

迁移边界：RH 中的零点正性、theta/CM 几何、Selmer 对偶、自守 base change 和 Rankin–Selberg 输入都不会仅凭形式相似自动变成 Schanuel 所需的超越数论下界。应迁移的是组织结构和证明工具，不是未经证明的算术供应者。

## 5. 文件级覆盖映射（52 份既有 RH 文档）

### 5.1 主注册、总体方法和迁移

| 文件 | 第一遍提取内容 | 覆盖状态 |
|---|---|---|
| `RH-METHODOLOGY-ASSET-REGISTRY.md` | 资产层、接口、状态与迁移注册 | 已纳入 |
| `RH-METHODOLOGY-CROSS-DOCUMENT-CONSISTENCY-AUDIT.md` | 跨文档对象/术语/状态一致性 | 已纳入 |
| `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md` | 范式、工具和启发式总表 | 已纳入 |
| `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` | 八维状态矩阵与开放边界 | 已纳入 |
| `RH-TO-SCHANUEL-TRANSFER-2026-11-25.md` | RH 到 Schanuel 的候选迁移 | 已纳入，未当作证明 |
| `RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md` | 张量/Gram/格方法的集成设想 | 已登记，需第二遍细化 |
| `RH-METHODOLOGY-DISCOVERY-PATHS.md` | 各资产包的发现路径与旧路线不足 | 已登记；与本文件“发现路径”字段交叉核对 |
| `RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md` | 新思路/范式/框架/工具的横切工具箱 | 已登记；UTF-8 复读正常，25 项六字段审计通过 |

### 5.2 I 层

| 文件 | 对应资产 | 覆盖状态 |
|---|---|---|
| `RH-I1-SEVEN-ASSET-PACKAGE.md` | I1 命题、机制、接口、失败、迁移、形式化、状态 | 已纳入 |
| `RH-I1-CONCRETE-POLEDATA-WINDOWHYPU-RECONCILIATION.md` | poleData/windowHypU 的具体对象桥 | 已纳入 |
| `RH-LEAN-I1-LANDAU.md` | I1 Lean 声明与依赖审计 | 已登记，未逐声明展开 |
| `RH-I2-SEVEN-ASSET-PACKAGE.md` | I2 完整方法包 | 已纳入 |
| `RH-I2-METHODOLOGY-RECONCILIATION.md` | Fourier/平衡方法调和 | 已纳入 |
| `RH-I2-COMPILED-SLICE-STATUS.md` | 编译切片状态 | 已登记 |
| `RH-LEAN-I2-BALANCE.md` | 平衡层 Lean 审计 | 已登记，未逐声明展开 |
| `RH-I3-SEVEN-ASSET-PACKAGE.md` | I3 mapping-cone/上同调方法包 | 已纳入 |
| `RH-LEAN-I3-COHOMOLOGY.md` | 上同调 Lean 审计 | 已登记，未逐声明展开 |
| `RH-I4-SEVEN-ASSET-PACKAGE.md` | 同时辅助素数选择 | 已纳入 |

### 5.3 II 层

| 文件 | 对应资产 | 覆盖状态 |
|---|---|---|
| `RH-II1-SEVEN-ASSET-PACKAGE.md` | theta 强制整除 | 已纳入 |
| `RH-II1-WHOLE-METHODOLOGY-AUDIT.md` | II1 全方法审计 | 已纳入 |
| `RH-II2-SEVEN-ASSET-PACKAGE.md` | 斜率/框架缺陷方法包 | 已纳入 |
| `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md` | 斜率—行列式桥 | 已纳入 |
| `RH-II3-SEVEN-ASSET-PACKAGE.md` | Archimedean 预算方法包 | 已纳入 |
| `RH-II3-ARCHIMEDEAN-BUDGET-METHODOLOGY.md` | 位级高度账本 | 已纳入 |
| `RH-II4-SEVEN-ASSET-PACKAGE.md` | 相对迹/frame 方法包 | 已纳入 |
| `RH-II4-QUANT-RATE-PROVIDER-RECONCILIATION.md` | 定量速率供应者类型 | 已纳入 |
| `RH-II4-DEEP-BUDGET-METHODOLOGY.md` | 深层预算与收费点 | 已纳入 |

### 5.4 III 层和自守/Galois 层

| 文件 | 对应资产 | 覆盖状态 |
|---|---|---|
| `RH-III1-SEVEN-ASSET-PACKAGE.md` | Selmer—障碍族计数 | 已纳入 |
| `RH-III1-UNIFORM-SELMER-METHODOLOGY.md` | 统一 Selmer 方法 | 已纳入 |
| `RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md` | 几何—余体积组合 | 已纳入 |
| `RH-III2-METHODOLOGY-STATUS.md` | III2 状态边界 | 已纳入 |
| `RH-III2-DEEP-SUPPLIER-AUDIT.md` | 深层几何供应者 | 已登记，需逐供应者复核 |
| `RH-III3-SEVEN-ASSET-PACKAGE.md` | Galois/局部输入保真 | 已纳入 |
| `RH-LEAN-III3-GALOIS-DESCENT.md` | Galois descent Lean 审计 | 已登记，未逐声明展开 |
| `RH-LEAN-III4-SMOOTH-VECTORS.md` | smooth vector Lean 审计 | 已登记，未逐声明展开 |
| `RH-LEAN-INDUCTION-AUTOMORPHY.md` | automorphic induction Lean 审计 | 已登记，未逐声明展开 |
| `RH-LEAN-SW-UDBL-RECONCILIATION.md` | SW/UDBL 声明调和 | 已登记，需第二遍细化 |
| `RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md` | JS 非消失/刚性分支 | 已纳入 |
| `RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md` | theta/base change/induction | 已纳入 |

### 5.5 几何、行列式、接口和总装配

| 文件 | 对应资产 | 覆盖状态 |
|---|---|---|
| `RH-THETA-COVOLUME-METHODOLOGY-AUDIT.md` | theta—余体积桥 | 已纳入 |
| `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md` | determinant—slope 跨层包 | 已纳入 |
| `RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md` | 有限到无限行列式传递 | 已纳入为开放接口 |
| `RH-HEIGHT-TO-EAJLB-AUDIT.md` | 高度到目标下界 | 已纳入为部分接口 |
| `RH-INTERFACE-FIDELITY-METHODOLOGY.md` | 接口保真方法 | 已纳入 |
| `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md` | 语料—接口保真方法包 | 已纳入 |
| `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md` | 共享基础 | 已纳入 |
| `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` | 总装配 DAG 与开放义务 | 已纳入，不视为闭合证明 |

### 5.6 Lean/V1 工件

| 文件 | 对应资产 | 覆盖状态 |
|---|---|---|
| `RH-LEAN-FULL-AUDIT.md` | Lean 语料总体审计 | 已登记，未逐声明展开 |
| `RH-LEAN-TOP-CHAIN.md` | 超大顶层依赖链 | 文件级覆盖；逐节点未完成 |
| `RH-LEAN-FILE-RECONCILIATION.md` | 文件/声明调和 | 已登记 |
| `RH-LEAN-FINAL-PACKAGE-FIELDS.md` | 最终 package 字段和空洞风险 | 已纳入规格完整性层 |
| `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md` | 语句导出、多内核重放和 provenance | 已纳入 |

## 6. 自动检查器覆盖（29 个）

这些脚本证明的是结构、字段、接口或既定验收条件，不应被解释为独立证明 RH。

### 总体/跨文档/语料

- `computations/rh_whole_methodology_gap_audit.py`
- `computations/rh_methodology_depth_audit.py`
- `computations/rh_methodology_crossdoc_check.py`
- `computations/rh_methodology_coverage_audit.py`
- `computations/rh_methodology_extraction_coverage_audit.py`
- `computations/rh_lean_corpus_index.py`
- `computations/rh_seven_asset_package_audit.py`
- `computations/rh_transferable_methodology_toolbox_audit.py`
- `computations/rh_methodology_completion_contract_audit.py`

### 基础、接口和总装配

- `computations/rh_b_shared_foundation_seven_asset_audit.py`
- `computations/rh_corpus_interface_fidelity_seven_asset_audit.py`
- `computations/rh_end_to_end_assembly_seven_asset_audit.py`
- `computations/rh_determinant_slope_seven_asset_audit.py`
- `computations/rh_v1_kernel_export_seven_asset_audit.py`

### I/II/III 分层检查

- `computations/rh_i1_seven_asset_audit.py`
- `computations/rh_i1_concrete_landau_interface_audit.py`
- `computations/rh_i2_seven_asset_audit.py`
- `computations/rh_i3_seven_asset_audit.py`
- `computations/rh_i4_seven_asset_audit.py`
- `computations/rh_ii1_seven_asset_audit.py`
- `computations/rh_ii2_seven_asset_audit.py`
- `computations/rh_ii3_seven_asset_audit.py`
- `computations/rh_ii4_seven_asset_audit.py`
- `computations/rh_ii4_quant_rate_reconciliation.py`
- `computations/rh_iii1_seven_asset_audit.py`
- `computations/rh_iii2_geometry_covolume_seven_asset_audit.py`
- `computations/rh_iii3_seven_asset_audit.py`

### 自守/theta 检查

- `computations/rh_jacquet_shalika_seven_asset_audit.py`
- `computations/rh_theta_basechange_induction_seven_asset_audit.py`

## 7. 明确遗漏与下一遍任务

第一遍没有完成以下工作，因此不得使用“全部引理已经研究完”之类表述：

1. **Lean 逐声明索引未完成**：`RH-LEAN-TOP-CHAIN.md` 体量巨大，当前只完成文件级和方法级归纳，未逐一记录每个 declaration 的陈述、证明体、依赖、公理和消费者。
2. **外部论文逐页复核未完成**：工作区文档引用的 Landau、Poitou–Tate、Bost slope、Jacquet–Shalika、base change、automorphic induction 等来源未在本轮逐页核验原始版本与适用假设。
3. **非 `RH-` 命名材料未全量纳入**：被 RH 文档引用但文件名不以 `RH-` 开头的背景、计算日志、Lean 源目录和外部导出物需要第二遍反向依赖扫描。
4. **检查器未在本轮全部重跑**：本索引记录检查器的存在和职责，不把历史 PASS 当作当前环境重新验证结果。
5. **读取编码纪律**：PowerShell 默认读取曾产生乱码显示；相关文件以 UTF-8 复读后正常。后续检查必须显式指定 UTF-8，不能把显示路径问题登记为数学或文档缺口。
6. **状态证据需逐条绑定**：部分文档使用 `closed/partial/open`，第二遍应为每个状态附具体命令、日志、源哈希和日期，而不是继承标签。
7. **端到端对象身份未全核**：各层可能使用同秩、同 Smith 数据或同名字段，但尚未逐桥确认是同一数学对象。
8. **定量常数链未全核**：窗口、秩、分歧、覆盖度、Archimedean 常数和尾项的全局依赖尚未形成一个可执行常数注册表。
9. **Schanuel 迁移仍是研究议程**：候选工具尚未补上 Schanuel 所需的真正超越数论供应者，不能从方法相似直接推出证明。

## 8. 第二遍的最低验收标准

下一遍应按“一个关键引理一行”建立机器可读台账，至少包含：

`asset_id, exact_statement, object_key, quantifiers, hypotheses, provider, consumer, proof_mechanism, constants, normalization, failure_mode, Lean_declaration, source_hash, checker, status, Schanuel_transfer, transfer_boundary`

并满足：

- 每个 Lean 顶层消费者可回溯到非空洞供应者；
- 每个外部定理记录原文版本、精确假设和归一化；
- 每个定量消费者只接受带速率和阈值的供应者；
- 每个误差项在全局账本中只有一个收费点；
- 每个开放义务保持显式开放，不由默认字段、adapter 或命名掩盖；
- RH 方法论整理达到这些条件后，才可据工具链成熟度决定是否试探 Schanuel 证明阶段。

## 9. 第一遍覆盖结论

本轮已经把当前 52 份既有 RH 命名文档中的主要证明层拆为独立方法资产，并明确记录其命题、机制、启发式、依赖、可迁移抽象、RH 特有部分、Schanuel 候选用途和验证边界；也登记了 29 个基础/方法论检查器和 Lean/V1 工件层。本文件自身作为新索引不重复计入 52 份源文档。后续专题审计器另行增长，不用检查器数量折算数学完成度。

仍未完成的是逐 Lean 声明、逐外部论文、逐常数和逐桥接引理的第二遍核验。因此，合理结论是：**方法论主干已建立第一版全量索引；证明细粒度和端到端数学闭合尚未完成。**
