# RH 可迁移方法论工具箱：新思路、新范式、新框架、新工具

日期：2026-11-26

## 0. 定位、分类纪律与证据边界

本工具箱不是 RH 结论摘要，也不把 RH 专用的 theta、CM、period、Shimura、
Petersson、相对迹公式供应者移植到 Schanuel。它提炼的是证明如何选对象、如何
组织量词和预算、如何组合接口、如何产生可机核证书。

四类按作用层级正交划分：

- **新思路（I）**：改变“应该观察什么不变量”的认知单位；
- **新范式（P）**：规定“证明按什么顺序推进”的工作流；
- **新框架（F）**：给出“模块如何组合”的类型化定理契约；
- **新工具（T）**：给出“如何计算、核验或证伪”的可执行程序。

同一机制只登记一个主身份。例如 determinant-line 属于 I-1，
saturation-first 属于 P-1，OncePaidDeterminantTower 属于 F-1，Smith/exterior
证书属于 T-1。其他位置只引用编号，不重复冒充新资产。

全量事实清单仍以 `RH-METHODOLOGY-ASSET-REGISTRY.md` 为准；未闭合项和退出
条件以 `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` 为准；本文件是二者的
正交迁移视图。任何“预测通过”只说明候选机制值得进入证明，不说明 Schanuel
或 RH 已完成。

## 1. 新思路

### I-1 determinant-line：把有限处和无限处看成同一个度

- **原 RH 环节**：II2 的饱和 quotient、trace dual、有限 index 与成对 Gram；III2
  的 covolume tower；real-place determinant/covolume 链。
- **抽象模板**：固定一个有理子空间、一个饱和整数格和一条 based primitive
  exterior line；有限处 Smith/index 与无限处 Gram/metric 是这条线的同一算术度，
  基变换由乘积公式或 endpoint cocycle 抵消。
- **适用条件**：所有局部计算使用同一饱和格、同一 determinant line、共同基细化
  和明确的 archimedean metric；field/place normalization 被记录。
- **失败模式**：有限 Smith 与无限 Hadamard 使用不同基；相邻窗口改变饱和格；把
  unimodular 当 isometric；finite denominator 与 Gram loss 分别重复收费。
- **对 Schanuel 可测试预测**：若 T4/T2 真有共同证书对象，则 primitive Pluecker
  比与 weighted minimum norm 应在同一 rank-one quotient 上给出一个 endpoint
  determinant ratio，而不会出现 Hilbert-rank 乘子。当前 actual/literal 审计已证明
  人工 direct sum 不满足此预测。
- **证据状态**：**RH 内已实证；Schanuel 侧条件化**。有限/无限同线在 RH 资产中有明确供应者；Schanuel 侧尚缺 actual metrized bridge。

### I-2 结构支撑优先于逐点大小

- **原 RH 环节**：I2 稀疏 Fourier selector、partner involution、ASK--MAIN 平衡；
  II4 的 off-diagonal/loop/support 与 frame 构造。
- **抽象模板**：先识别频率、轨道、颜色或局部类型的有限支撑和配对，再估计结构化
  误差；用消去、正交或 involution 代替所有项的绝对值上界。
- **适用条件**：支撑集合有限且可枚举，配对保持权和归一化，遗漏的 ramified/bad
  类有独立预算。
- **失败模式**：先取绝对值破坏相消；把数值稀疏误当符号稀疏；selector 依赖待证
  对象；partner 存在但不保持 consumer 权重。
- **对 Schanuel 可测试预测**：T2 mode-colour endpoint 若有真正的低成本 frame，
  其大项应集中在少数可配对 support class；按颜色/模式结构消去后的 Gram defect
  应显著低于逐列 Hadamard 和，而不是仅在固定 B 数值上偶然变小。
- **证据状态**：**RH 内已实证；Schanuel 侧候选启发**。结构消去原则成熟，但 mode-colour 的全参数支撑定理尚未建立。

### I-3 能量与坏秩份额优先于逐方向最坏值

- **原 RH 环节**：II2 HN threshold/corank/layer-cake；II4 relative-trace frame
  energy；III2 joint descent 与指数小 bad-rank share。
- **抽象模板**：允许个别坏方向很大，但只按其秩比例收费；用一个 Hilbert--Schmidt
  或 summed-square energy 控制整个过滤，而非每层、每向量重复最坏界。
- **适用条件**：有共同 metric、可测的 threshold subobject、corank bound、终端
  loss bound，以及真正的 joint energy identity。
- **失败模式**：小坏秩但坏方向 loss 未知；每个 HN step 重收同一 energy；不同层
  metric 漂移；把“无共同核”误当 joint injectivity budget。
- **对 Schanuel 可测试预测**：T2 的 45 维 endpoint 若适合该机制，坏 singular
  directions 的计数乘其真实 loss 应为次临界；若只证明固定方向非零而 reciprocal
  height 指数爆炸，则该预测失败。
- **证据状态**：**RH 内已实证；Schanuel 侧条件化**。平均化机制成熟，T2 的 uniform energy/tail 假设仍开放。

### I-4 失败不是噪声，而是可分类的 obstruction

- **原 RH 环节**：I3 framed mapping-cone obstruction；theta/base-change descent
  failure；III2 common-kernel/stagnation/normalization mismatch；各分支失败证书。
- **抽象模板**：每次证明失败输出一个带类型 witness：common kernel、cokernel class、
  torsion、stagnating grade、object-key mismatch 或 unpaid metric cost；只有额外
  equivariance/rigidity 才能把它升级为对称性。
- **适用条件**：失败发生在显式 map/complex 上，witness 可保持到 consumer，且有
  分类定理说明哪些 witness 可排除。
- **失败模式**：把任意 rank loss 宣称为 symmetry；从数值奇异推断代数核；失败类
  在换基或 quotient 后消失；只给“搜索没找到”。
- **对 Schanuel 可测试预测**：任意关系素理想上的 T4 bridge 若失败，应产生具体
  extension/Bockstein class、非切向 connection defect 或 Smith obstruction；若只
  表现为求解器超时，则还没有达到可用的 obstruction 层级。
- **证据状态**：**RH 内部分实证；Schanuel 侧候选启发**。已有精确 Smith/extension 反例，但一般 obstruction 分类尚未证明。

### I-5 精确均值比松弛上界更有迁移价值

- **原 RH 环节**：II3 `meanEmb_eq_meanLog`、`exists_cu`、embedding/place factor
  two、mean-preserving majorant。
- **抽象模板**：先取得逐点 majorant，再用一个全局共同标量修正整个 family，使
  logarithmic mean 精确等于目标；精确均值随后进入 slope/product-formula consumer。
- **适用条件**：修正对所有局部点相同；均值 normalization、复 place multiplicity
  和 consumer 使用的是同一 family。
- **失败模式**：每个 place 独立 rescale；丢 complex factor two；用 maximum 乘
  place 数；修正后的 family 与最终 consumer 不是同一对象。
- **对 Schanuel 可测试预测**：若 weighted T2 metric 可正规化，则应存在单一标量
  同时保持所有 endpoint majorant 并精确匹配 Roy product-formula mean；需要逐坐标
  调权才成立的方案不满足预测。
- **证据状态**：**RH 内已实证；Schanuel 侧候选启发**。RH exact-mean 接口已核验；Roy/T2 的对应 family 尚未构造。

### I-6 “已证明”必须由活动 consumer 定义

- **原 RH 环节**：II3 已证明但未消费的 `third_descent_inequality`；三类伪同名
  frame；全 corpus declaration--consumer--supplier 审计。
- **抽象模板**：一个强定理只有在最终 consumer 的活动调用图上才贡献指数或预算；
  名称、import、同型 statement 和旁支数值不构成使用证据。
- **适用条件**：可追踪 declaration、adapter、consumer 与 proof-term/compiled edge；
  分支身份和 object key 明确。
- **失败模式**：import-edge false positive；同名 frame 拼接；constructor-only
  结论；source theorem 无 compiled descendant；旁支强界被计入最终常数。
- **对 Schanuel 可测试预测**：每个宣称改善 Roy 指数的 T2/T4 lemma 都应能沿唯一
  call path 到 Gate I 的 `CommonRoyCertificate`；无法给出路径的改善应从预算中删除。
- **证据状态**：**审计规则已实证**。它是成熟的证据纪律，不是 Schanuel 数学结论；Gate-I 活动路径当前仍开放。

## 2. 新范式

### P-1 saturation-first：先固定原始整数对象，再做分析

- **原 RH 环节**：II1 shifted lattice/dual lattice；II2 saturated quotient 与 primitive
  determinant line；III2 lattice/metric normalization。
- **抽象模板**：先取 rational image 的饱和整数格、torsion-free quotient 和 primitive
  exterior line，再定义 metric、height、dual 和局部 index。
- **适用条件**：ambient lattice 和 rational subspace 显式，饱和可计算，quotient metric
  通过正交投影或已证 isometry 定义。
- **失败模式**：full-rank image 非 primitive；先对非饱和 quotient 算 Gram，随后又收
  torsion；把局部化后的自由模当全局饱和格。
- **对 Schanuel 可测试预测**：T4 任意关系 quotient 在加入 T2 metric 前，应先输出
  `R_N^sat`、primitive constant、Fitting/Smith ledger；若 metric 选择改变 saturation，
  当前对象定义不合格。
- **证据状态**：**RH 内已实证；Schanuel 侧部分实证**。actual quotient 的 Smith/primitive 数据已有固定实例，全参数饱和族仍开放。

### P-2 cancellation-first：主项先精确消去，残差再取绝对值

- **原 RH 环节**：II3 exponent-sum main cancellation 后的 error absorption；II2 成对
  place determinant cancellation；mapping-cone common-bulk cancellation。
- **抽象模板**：把可逆、共同或符号相反的 bulk 放入 exact identity；只对剩余 passage、
  endpoint、kernel、character 或 metric defects 做不等式。
- **适用条件**：主项属于同一 ring/module/metric normalization，消去发生在取范数前，
  residual decomposition 完备。
- **失败模式**：先 triangle inequality；在不同 basis 上“形式相消”；消去后又把 bulk
  作为 error 收费；忽略 boundary return。
- **对 Schanuel 可测试预测**：T4 adjacent window 的 Hilbert-rank bulk 应在 based
  complex 中逐项取消，只留下 endpoint/extension class；若最终 bound 仍正比于全部
  Macaulay rank，说明 cancellation-first 未实现。
- **证据状态**：**RH 内已实证；Schanuel 侧条件化**。消去范式成熟，actual 非零 coupling 的全参数恒等式尚缺。

### P-3 merge-before-optimize：先统一供应者和阈值，再优化常数

- **原 RH 环节**：II3 `KerSide + LastSide -> HtNums` 共同阈值；III2 单一 `C,x0`
  对所有 row/cover/component；I4 simultaneous auxiliary primes。
- **抽象模板**：把所有局部供应者合成一个 record，先取有限 family 的共同阈值和
  shared object，再进行 slope、height 或参数优化。
- **适用条件**：family 的有限性或 uniform compactness 已证明；供应者量词域一致；
  合并不会改变对象 key。
- **失败模式**：每个 row 有自己的 eventual threshold；优化后才发现对象不同；对
  无限 family 无依据取 max；阈值依赖待选 consumer。
- **对 Schanuel 可测试预测**：T2 cap/bulk/bottom、T4 relation prime 和 Roy full-box
  smallness 必须共享一个外层 `N0`；若每个 B、prime 或 endpoint chart 单独 eventual，
  不能进入统一反证。
- **证据状态**：**RH 内已实证；Schanuel 侧候选工作流**。共同阈值规则可直接审计，但尚无满足全部供应者的 Schanuel 定理。

### P-4 quantifier-first：先写量词顺序，再证明估计

- **原 RH 环节**：III2 `exists C,x0, forall row/cover/component`；II4 family/provider
  绑定；end-to-end outer constant ledger。
- **抽象模板**：将参数依赖写成前缀，例如 `forall global datum, exists C,N0, forall
  family member...`；任何 constant/threshold 的供应者和依赖集合都在证明前登记。
- **适用条件**：参数空间、uniform variables 和允许依赖的 global data 已分型。
- **失败模式**：把 `forall x exists C_x` 当 `exists C forall x`；有限样本拟合常数；
  递归中 constant 随层增长但未写入；隐藏 dependence on relation prime。
- **对 Schanuel 可测试预测**：`WeightedTerminalEstimate` 必须先选只依赖全局 Roy
  参数类的 polynomial exponent，再量化所有 B、窗口和固定关系 prime；交换失败即
  Gate E/I 失败。
- **证据状态**：**审计规则已实证**。量词 linter 可执行；所要求的 uniform terminal theorem 尚未证明。

### P-5 normalization-before-aggregation：先同尺度，再局部到全局

- **原 RH 环节**：embedding/place factor two；Haar/Petersson/product-one；cover degree、
  component share、rank/degree normalization；finite/infinite determinant ratio。
- **抽象模板**：每个局部值先通过显式 adapter 进入共同 field、place multiplicity、
  measure、degree 和 metric convention，再求和、平均或乘积。
- **适用条件**：adapter 是 equality/isometry 或带唯一收费点的不等式；局部 index set
  与全局 product formula 对齐。
- **失败模式**：先求和再补 factor two；混合 raw 与 weighted norm；component average
  和 cover degree convention 不同；外层 rescale 重复。
- **对 Schanuel 可测试预测**：finite divisor、T2 weighted leverage 和 Roy evaluation
  必须在同一 augmented endpoint normalization 下进入 product formula；raw Euclidean
  原型不能在最后一步临时替换 weighted metric。
- **证据状态**：**RH 内已实证；Schanuel 侧条件化**。正规化纪律成熟，统一 augmented endpoint metric 尚缺。

### P-6 evidence separation：source、compiled、axiom 与语义分层

- **原 RH 环节**：V1 export/hash/multi-kernel；各分支 source audit；whole-proof
  compiled/axiom gap；published input 语义审计。
- **抽象模板**：分别登记 source statement/body、活动 compiled descendant、axiom
  closure、semantic adapter 和 external artifact identity；任何一层不替代另一层。
- **适用条件**：版本、toolchain、FQN、normalized statement、artifact hash 可固定。
- **失败模式**：源码存在即声称编译闭合；`.olean` 存在即声称语义正确；OOM 当数学
  失败；external theorem 名称相同但 normalization 不同。
- **对 Schanuel 可测试预测**：一旦形成候选证明，应能为 Gate A--I 各给 source/
  executable/axiom/semantic 四列；缺列必须保持 open，不能用长计算日志填补。
- **证据状态**：**审计框架已实证**。已有 corpus/compiled 审计先例；Schanuel 当前多列仍为 OPEN。

## 3. 新框架

### F-1 OncePaidDeterminantTower

- **原 RH 环节**：II2 determinant slope、III2 joint descent/covolume、跨层 once-paid
  budget；抽象定理见 `ONCE-PAID-DETERMINANT-TOWER-THEOREM.md`。
- **抽象模板**：共同饱和格和 chain-indexed line，加局部递推
  `H_i<=H_(i+1)+delta_i+c*e_i+beta_i*M_i`；DET-COCYCLE、JOINT-ENERGY、
  BAD-RANK、TERMINAL 推出 `H_0<=T+D+cE+B`。
- **适用条件**：严格进展/终止；determinant increments 真正 telescoping；energy 和
  bad-rank 是全塔总预算；终端 bound 独立。
- **失败模式**：每层独立 determinant line；局部 inverse norm 相乘；bad loss 未知；
  terminal 与初始对象不在同一 chain；隐藏塔长乘子。
- **对 Schanuel 可测试预测**：若 MetrizedAugmentedEndpointBridge 和
  WeightedTerminalEstimate 同对象闭合，Roy 初始 height 应直接满足无额外窗口数乘子
  的 `o(N^u)` 界。
- **证据状态**：**抽象定理已实证；Schanuel 实例化条件化**。组合定理与 checker 已通过，关键 provider 未齐。

### F-2 SameObjectCertificate

- **原 RH 环节**：II1/II2/II3/II4 same-object bridge；end-to-end normalization graph；
  T2/T4 endpoint identification 和 literal/actual obstruction。
- **抽象模板**：为对象定义稳定 key：ambient rational space、saturated lattice、based
  line、metric、distinguished class、evaluation、normalization、consumer；模块间必须
  给 equality、based isomorphism 或带成本的 controlled isogeny。
- **适用条件**：所有 key 字段可比较，map 保持或显式运输 constant/evaluation，有限
  cokernel和 archimedean condition 同时记录。
- **失败模式**：rank/Smith 相同即认作同对象；名称相同；人工 direct sum；constant
  generator `1` 与 `3` 混同；raw/weighted metric 替换。
- **对 Schanuel 可测试预测**：actual T4 到 T2 的桥必须在 `108+1056` 原基中发射
  非零 `C_N`；q=2 的 free/2-primary obstruction 预测任何 `C_N=0` based direct
  summand 尝试都会失败。
- **证据状态**：**审计框架与否定证书已实证；正向 bridge 开放**。当前证据排除了零 coupling，并未构造正确 coupling。

### F-3 ProviderTypedBudgetGraph

- **原 RH 环节**：II3 21 条件 ledger、II4 provider/evidence graph、III2 八条件
  covolume assembler、全局 no-duplicate budget。
- **抽象模板**：每项损失有类型 `EXACT/DET-LINE/RANK-SHARE/THRESHOLD/NUMERIC`，
  唯一 provider、唯一 charging point、对象 key、量词域和 consumer。
- **适用条件**：图无环；每个 consumer input 有供应者；exact identity 与 inequality
  不混型；共享成本有明确 owner。
- **失败模式**：同一 denominator 在 finite 和 metric bridge 双收；frame defect 插入
  exact slope identity；provider 只构造 record 但 consumer 未调用；数字常数无来源。
- **对 Schanuel 可测试预测**：CommonRoy ledger 中 `D_fin`、factor `3`、weighted Gram、
  evaluation shear、terminal reciprocal height 各应只出现一个 owner；自动 rank-charge
  lint 应能定位所有重复收费。
- **证据状态**：**框架已实证；Schanuel ledger 部分实例化**。类型和唯一 owner 可审计，完整 Gate A--I 图尚未闭合。

### F-4 TypedLocalToGlobalCompiler

- **原 RH 环节**：I3 local conditions -> framed Selmer/obstruction -> Euler count；II1
  valuation -> ideal/lattice/divisor -> word facts；I2 local Fourier types -> global balance。
- **抽象模板**：局部输入先转为带对象 key 的 typed clauses，再通过 exact sequence、
  mapping cone、product formula 或 finite-support sum 合成为一个 global record。
- **适用条件**：局部索引完备；compatibility squares 可交换；global obstruction/defect
  显式；normalization adapters 在聚合前闭合。
- **失败模式**：局部各自正确但不共享 global object；遗漏 bad places；mapping cone
  非 square-zero；global rank 由局部 ranks 直接相加而无 Euler/overlap 修正。
- **对 Schanuel 可测试预测**：任意关系 prime 的局部 Rees/Smith 数据只有在同一
  augmented complex、同一 evaluation 和 product formula 中合成后才应产生
  CommonRoyCertificate；逐 prime 原型不会自动全局化。
- **证据状态**：**RH 内已实证；Schanuel 侧候选框架**。局部到全局编译原则成熟，但 relation-prime compiler 尚未构造。

### F-5 MetrizedAugmentedEndpointBridge

- **原 RH 环节**：II2 finite/Gram 同线运输、II3 exact mean；Schanuel 侧由 T4/T2
  endpoint 工作实例化，见 `T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md`。
- **抽象模板**：`D_N=[P_N C_N;0 R_N]`，保持 primitive constant/evaluation，满足
  `d_N C_N=P_N X'_N+Y'_N R_N`，`d_N|D_fin`，并控制 shear/Gram distortion。
- **适用条件**：map 在 actual forward-closed bases 发射；finite denominator 已在
  `D_fin`；evaluation augmentation 相容；condition log-height 次临界。
- **失败模式**：人工 `C_N=0` direct sum；split `a=1` 替换 actual `a=3`；只匹配
  Smith 不匹配 metric；同一 denominator 再收费；extension class 无 null-homotopy。
- **对 Schanuel 可测试预测**：literal/actual Smith obstruction 预测真实 `C_N` 必非零，
  且其 cone 必须消去额外 free/2-primary classes；这是下一步可直接矩阵核验的条件。
- **证据状态**：**否定证书已实证；正向框架条件化**。`C_N=0` 已被精确排除，非零 `C_N` 及 metric control 仍开放。

### F-6 EndToEndWindowContradictionAssembly

- **原 RH 环节**：Landau window -> arithmetic branches -> Count/Sum/PointHV -> VWin ->
  character zero-freeness；见 end-to-end seven-asset package。
- **抽象模板**：一个 normalized object key、DAG supplier graph、共同外层量词、一次
  预算、失败分支和终端 contradiction consumer 组成 reconciliation certificate。
- **适用条件**：所有 branch adapter 同对象；最终 scale 相同；source/compiled/axiom/
  semantic evidence 分列；无循环 fallback。
- **失败模式**：branch-local correctness 被当全局一致；adapter 改 field/metric；同一
  cost 跨 branch 重收；顶层 theorem 依赖未审语义供应者。
- **对 Schanuel 可测试预测**：Gate A--I 必须最终收缩为一个以同一 `P_N,D_N,E_N`
  为 key 的 DAG；若 Gate E 和 I 使用不同 endpoint，Roy 判据不能调用。
- **证据状态**：**RH 组装范式已实证；Schanuel 侧候选框架**。当前只具备 gate skeleton 和局部资产，未形成终端反证。

## 4. 新工具

### T-1 Smith/exterior 双证书

- **原 RH 环节**：II2 finite index/primitive determinant line；T4 primitive adjacent
  presentation、Fitting/Smith；actual rank-one quotient。
- **抽象模板**：Smith normal form 给 torsion/index，最大 minor gcd 给 primitive exterior
  content；两者在同一矩阵上交叉验证 saturation 和 rank-one quotient generator。
- **适用条件**：矩阵是实际 integral map，basis 和 denominator ledger 固定；不能先
  随意有理消元。
- **失败模式**：只看 rank；小矩阵 Smith 外推 all-parameter；清分母后忘记 content；
  不同矩阵的 Smith 和 Gram 拼接。
- **对 Schanuel 可测试预测**：actual bridge 的 `C_N` 发射后，其 augmented Smith 应
  保留唯一 `a=3` consumer，且不能新增 literal B/R 的多重 8-primary direct summand。
- **证据状态**：**成熟工具，已精确实证**。工具本身可复用；上述 Schanuel 预测仍待非零 `C_N` 输入测试。

### T-2 Schur、伴随与 leverage 证书

- **原 RH 环节**：quotient Gram/covolume、determinant Cauchy--Schwarz；T2 minimum
  norm、actual `32317/420660` leverage、unit-pair Schur complement。
- **抽象模板**：对 block Gram 使用 Schur complement；对 `Mx=E` 使用
  `E^T(MG^-1M^T)^+E`；对 rank-one row deletion使用 adjugate/minor determinant ratio。
- **适用条件**：Gram 正定或在明确 row space 上取 pseudoinverse；删除的 primitive
  coordinate 和 lattice quotient 一致；metric 已固定。
- **失败模式**：用 principal block 代替 Schur complement；在奇异矩阵上普通求逆；
  raw Euclidean leverage 冒充 weighted；finite generator `a` 的平方遗漏。
- **对 Schanuel 可测试预测**：weighted T2 Gram 一旦发射，同一 actual matrix 的
  quotient Gram 应等于 `a^2` 乘 weighted leverage，并与 primitive Pluecker ratio
  一致；不一致即 same-object 失败。
- **证据状态**：**成熟工具，raw 实例已实证；weighted 实例开放**。不得把 raw 数值结果升级为 weighted 结论。

### T-3 threshold/corank/layer-cake 平均化器

- **原 RH 环节**：II2 finite HN extremizer、threshold subobject、corank bound、
  layer-cake mean slope。
- **抽象模板**：对每个阈值构造坏子空间，能量控制其 corank/measure，再积分阈值分布
  得到平均高度或 slope，而非逐 filtration step 求和最坏值。
- **适用条件**：极值可达或有限证书存在；threshold family 单调；能量和 tail 可积。
- **失败模式**：每个阈值换对象；最大值不取到；corank bound 与 metric 不同；离散
  layer 重复收费。
- **对 Schanuel 可测试预测**：T2 singular spectrum 若满足 polynomial energy 和小
  bad-rank tail，则 layer-cake 应给 polynomial reciprocal height；可用精确谱/区间界
  直接测试，失败会定位具体阈值层。
- **证据状态**：**RH 内成熟工具；Schanuel 侧候选实例**。尚无全 B 的 polynomial energy/tail 证书。

### T-4 declaration--consumer--supplier 追踪器

- **原 RH 环节**：全 Lean corpus active route、I1/II3/III2 consumer 审计、compiled
  dependency slice。
- **抽象模板**：从终端 consumer 反向遍历 declaration/adapter/import，记录每条边的
  object key、statement、proof body、compiled descendant 和 axiom status。
- **适用条件**：符号身份可规范化；动态/类型类 adapter 可解析；external artifact
  版本固定。
- **失败模式**：纯文本同名；只扫 imports；忽略 namespace/implicit parameters；把
  未实例化 theorem 当活动边。
- **对 Schanuel 可测试预测**：Gate I 完成声明必须生成唯一从 Roy consumer 到 T2
  terminal 和 T4 finite divisor 的可重放路径；两条路径若在 endpoint key 处分叉，
  same-object gate 自动失败。
- **证据状态**：**成熟审计工具**。RH corpus 上已有实证；Schanuel Gate-I 尚无可追踪终端 consumer。

### T-5 量词、依赖与重复收费 linter

- **原 RH 环节**：III2 parameter-dependency ledger、II4 rank-charge lint、II3 21 条件
  supplier ledger、whole-gap exit contracts。
- **抽象模板**：将 theorem 前缀转为 dependency DAG；检查 `exists/forall` 交换、常数
  依赖、每项 charge 的 provider/owner/consumer 唯一性和塔长乘子。
- **适用条件**：参数和 charge 有稳定 ID；隐藏 typeclass/global instance 被展开。
- **失败模式**：变量改名逃过检查；同一成本分拆成两个名称；implicit dependence 未
  记录；合法 endpoint difference 被误判重复。
- **对 Schanuel 可测试预测**：对 Gate A--I 运行 linter 时，应精确暴露 all-B terminal、
  arbitrary-prime relation 和 weighted metric 的量词缺口，而不是只报告“常数未知”。
- **证据状态**：**成熟审计工具**。规则可执行；它只定位缺口，不提供缺失的数学供应者。

### T-6 反例矩阵与失败证书生成器

- **原 RH 环节**：非 primitive/full-rank、unimodular/non-isometric、same-Smith/non-split
  extension、literal/actual direct-summand obstruction 等精确小例。
- **抽象模板**：为每个非法推理维护最小整数/有理矩阵，验证前提的弱版本成立而目标
  失败；把反例作为 regression test。
- **适用条件**：反例与被拒规则同类型；失败不是浮点误差；保留 exact arithmetic。
- **失败模式**：toy 反例对象类型不同；只给数值 condition；反例否定过强命题却被
  用来否定较弱 controlled-isogeny 命题。
- **对 Schanuel 可测试预测**：任何新 bridge 规则都应先通过现有 `1=2x+2y` extension、
  determinant-one/non-isometry 和 free/2-primary obstruction 回归；失败则规则过弱。
- **证据状态**：**成熟否定工具**。现有精确反例已实证；通过回归仅是必要条件，不构成正向证明。

### T-7 低内存可机核证书与 compiled identity

- **原 RH 环节**：V1 source/export hash、多 kernel replay；各七资产 fixed-anchor
  checker；coverage/depth/crossdoc/whole-gap audits。
- **抽象模板**：小型 checker 只读取固定 source anchors 或构造 exact sparse matrices，
  输出 typed PASS/OPEN 字段；大编译由 hash、manifest、peak memory 和 artifact identity
  单独证明。
- **适用条件**：checker 声明覆盖边界；使用 exact integer/rational arithmetic；输入
  版本和路径固定；PASS 不越过 compiled/semantic 范围。
- **失败模式**：有限 q regression 宣称 all-q；随机浮点 PASS；checker 复述文档而无
  source/matrix anchor；OOM 被隐藏；旧 artifact 被误用。
- **对 Schanuel 可测试预测**：每个新 Gate provider 应有一个小 checker 输出
  `same_object`、`quantifier_uniform`、`finite_charge_once`、`weighted_metric` 四个独立
  布尔量；只有四者和活动 consumer 路径同时通过才可升级状态。
- **证据状态**：**成熟工程工具**。固定锚点与 exact checker 已实证；compiled identity/semantic closure 必须另列，不由小 checker 代替。

## 5. Schanuel 当前可测试预测清单

以下预测把上述 25 项压缩为可执行优先级，不是证明宣称：

| 预测 | 主要来源 | 当前测试 | 成功判据 |
|---|---|---|---|
| S-1 actual 非零 coupling | I-1、F-2、F-5、T-1 | 在 `108+1056` bases 发射 `C_N` | 消去 literal 额外 free/2-primary，保留 `a=3` |
| S-2 weighted same-object Gram | P-5、F-2、T-2 | 对 actual augmented map 拉回 `G_T2,N` | `a^2*leverage=quotient Gram=Pluecker ratio` |
| S-3 terminal layer-cake | I-3、F-1、T-3 | 全 B singular threshold/corank 扫描 | polynomial reciprocal height，bad loss 可积 |
| S-4 quantifier uniformity | P-3、P-4、T-5 | Gate E/G/I dependency DAG | 单一 `N0,C` 先于 B、prime、window |
| S-5 finite charge once | P-2、F-3、F-5 | factor `3`、`D_fin`、shear denominator ledger | 每项一个 owner，无 extension-rank determinant |
| S-6 active Gate-I route | I-6、F-6、T-4 | consumer 反向 trace | T2/T4 在同一 endpoint key 汇合 |
| S-7 machine-checkable completion | P-6、T-6、T-7 | exact regression + compiled/semantic columns | 所有布尔字段独立 PASS，无状态偷渡 |

## 6. 与全量清单的交叉引用

| 工具箱编号 | Registry 主分支 | Whole-gap 层 | 主要深挖文档 |
|---|---|---|---|
| I-1、P-1、F-1、T-1、T-3 | II1、II2、III2 | D_DETERMINANT、Y_GEOMETRY | `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md`；`RH-II2-SEVEN-ASSET-PACKAGE.md`；`RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md` |
| I-2、I-3 | I2、II4、III2 | F_FINITE_HARMONIC、R_TRACE、Y_GEOMETRY | `RH-II4-SEVEN-ASSET-PACKAGE.md`；`RH-III2-DEEP-SUPPLIER-AUDIT.md` |
| I-4、F-4、T-6 | I3、II1、III2 | C_COHOMOLOGY、G_GALOIS、Y_GEOMETRY | `RH-I3-SEVEN-ASSET-PACKAGE.md`；各 failure-certificate audit |
| I-5、P-2、P-3、F-3 | II3 | D_DETERMINANT、E_END_TO_END | `RH-II3-SEVEN-ASSET-PACKAGE.md` |
| I-6、P-6、T-4、T-7 | V1、全部分支 | L_LEAN、E_END_TO_END | `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md`；`RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md` |
| P-4、P-5、T-5 | II2、II4、III2 | R_TRACE、Y_GEOMETRY、D_DETERMINANT | `RH-METHODOLOGY-ASSET-REGISTRY.md`；`RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` |
| F-2、F-5、T-2 | II2/III2 transfer | D_DETERMINANT | `ONCE-PAID-DETERMINANT-TOWER-THEOREM.md`；`T4-LITERAL-ACTUAL-SAME-ENDPOINT-AUDIT.md`；`T4-ACTUAL-QUOTIENT-GRAM-INTERFACE.md` |
| F-6 | 全分支顶层 | E_END_TO_END | `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md`；`SCHANUEL-PROOF-ASSEMBLY-GATES.md` |

Registry 的每行仍按七资产维度保存因果图、对象正规化、预算、接口、失败证书、迁移
边界和工具状态；本表只把这些资产投影到四类方法论。新增或修改任何 toolbox 项时，
必须同步检查 registry 对应分支和 whole-gap 退出证书，不能单独把本文件状态改为 closed。

## 7. 结论边界

### 7.1 本轮压力测试新增的四条方法

1. **饱和反射优先于附胞元。** 当有限阶障碍位于评价核且最终消费者只读取
   torsion-free `H_0` 时，先取 `im(d)^sat`；只有需要 based chain model 时才寻找带
   provenance 的 corner。这样会自动区分“同一有限阶类的投影影子”与独立费用。
   当前 R 端点的顶端 `Z/2` 正是完整 8 阶类的影子。
2. **移动格束替代不存在的固定格。** 若转移在物理坐标中的行列式不具积分性，不应
   继续寻找共同不变全格；应构造随参数运输的格束，并在 transported bases 中要求
   转移为积分恒等。T2 共享-mode 七层对象提供了 45 维精确实例。
3. **先压缩到核上单射，再证明大矩阵满秩。** 对分解为 contraction 加 target map 的
   exterior defect，先把 `45x210` 秩问题压缩为 `rank[T_B;K_B]=10`。小证书闭合后再做
   七层 incidence，而不是从有限大矩阵样本外推全参数结论。
4. **换素数消障必须带消费者因子化证书。** `Cone(m id)` 在 `m` 与障碍素数互素时能
   杀掉该 primary 同调，但这是 derived reduction，不是 quasi-isomorphic stabilization。
   使用前必须证明 active consumer 通过新端点因子化，并为新 prime-primary 成本指定
   唯一 owner；否则只是正确地换了问题。
5. **owner 要记录迁移箭头，而非逐窗静态 Smith 快照。** 同一绝对标签可在窗口增长时
   从 `Z/8` 降为 `Z/2`，同时新边界产生新的 `Z/8`。因此账本节点必须包含类的来源、
   映射、核和新生 owner；仅写“每窗最大 Smith 因子为 8”会错误地制造持久费用。
6. **评价目标的链次数必须由边界恒等式决定。** 若候选 `rho_0` 满足
   `rho_0 d_1!=0`，不能继续把目标强制集中在 degree zero；应发射 `G_1,delta_G,rho_1`
   并证明 `rho_0d_1=delta_G rho_1`。这把“评价不下降”转成一个明确的 returned-face
   链块，而不是错误地要求零边界。
7. **exterior 秩先转为低维湮灭子 Plücker 问题。** 对 `W subset Q^10` 的八维像，
   `wedge^2 W` 的七层投影可由二维 `W^perp` 的四个 `2x2` Plücker 坐标控制。这样把
   `45x210` 全参数秩问题压缩为固定度有理函数的非消失证明，并保留精确失败 witness。

当前最成熟的可迁移组合是：P-1 saturation-first -> I-1 determinant-line ->
F-2 same-object -> F-5 metrized endpoint bridge -> F-1 once-paid tower，并由
T-1/T-2/T-5/T-7 核验。它已经把 Schanuel 侧的模糊“还缺度量桥”压缩为可测试的
非零 coupling、weighted Gram、terminal reciprocal height 和量词统一四项。

这说明工具链已能精确指导攻坚，但还不能导出 Schanuel：actual `C_N`、weighted T2
metric/terminal、arbitrary relation descent 和 Gate-I active consumer reconciliation
仍开放。RH 专用供应者不计入这些缺口的解决方案。
