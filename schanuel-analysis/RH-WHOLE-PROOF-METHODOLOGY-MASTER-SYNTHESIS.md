# RH 全证明方法论总纲：从结论清单到可迁移证明工程

日期：2026-11-26

## 0. 范围与证据纪律

本文整理的是当前 RH/GRH 形式化语料所呈现的整套证明方法、范式、框架和工具，
不是只摘录“最终结论”。语料中的源码声明、编译产物、数学语义和外部已发表输入必须
分别审计；局部 checker 通过也不等于整条 RH 证明已经被独立核验。

每个证明包都按六道门验收：

1. `M7`：核心机制及其七类方法论资产；
2. `DP`：完整发现路径、替代路线和历史失败；
3. `X4`：新思路、新范式、新框架、新工具；
4. `AC`：活动 supplier 到活动 consumer 的真实连接；
5. `OQC`：同一对象、量词顺序和费用唯一归属；
6. `FE`：source、compiled、semantic、axiom/artifact 证据闭合。

当前独立审计结论仍是 `0/18 complete`。这意味着十八包已有结构化方法论条目，
但没有任何一包同时通过全部六道门。

## 1. 整体机制链

### 1.1 解析入口：从零点问题到可控制窗口

输入是 zeta/L 函数及其函数方程、Euler 乘积和局部因子。核心动作不是直接估计单个
零点，而是构造半侧 Landau 窗口、有限 Fourier 支撑和局部化测试函数，把“存在坏零点”
转换为一个带明确支撑、对称性和归一化的窗口矛盾问题。

可迁移方法：结构支撑先于逐点大小；先固定测试对象和量词，再选择常数。

### 1.2 有限调和分析：把全局对象拆成有限颜色和配对

有限群角色、partner involution、颜色分解和局部 Fourier 配对把连续谱问题压缩成有限
支撑的模式族。关键不是逐模式取最坏值，而是保留配对消去、秩份额和共同阈值。

可迁移方法：`merge-before-optimize`、共同见证、能量优先于逐方向上界。

### 1.3 局部到整体缺陷：用映射锥和相对 Euler 特征记录误差

局部条件、Selmer 条件和全局关系被装入 framed mapping cone。共同 bulk 先精确消去，
剩余部分才登记为相对缺陷、obstruction 或 Euler 费用。失败不是噪声，而是有类型、有
归属的同调类。

可迁移方法：`cancellation-first`；把失败升级为可传递的 obstruction certificate。

### 1.4 整数格与饱和：先确定原始算术对象，再做度量

theta 格、平移格、商格和对偶格必须先做饱和与 Smith 审计。有限指数、扭结和自由部分
分别记账；不能用有理同构替代整数同构，也不能把边界饱和缺陷和坐标像缺陷合并为一个
owner。

可迁移方法：`saturation-first`；Smith 与 exterior 双证书；费用只在真实对象上产生。

### 1.5 无限处度量：把高度、余体积和有限指数放到同一行列式线

Archimedean 高度不再作为孤立上界处理，而是与有限处指数、商格 Gram、对偶范数和
行列式线共同组成一个 metrized determinant。先做精确均值与主项消去，再估计残差。

可迁移方法：determinant-line 统一有限处和无限处；`normalization-before-aggregation`；
精确均值优先于松弛 majorant。

### 1.6 provider-typed 能量：控制总预算而不是每个方向

frame、密度、loop、off-diagonal 和 Bessel 型估计按供应者类型登记。一个供应者只能为
它真正输出的秩、能量或衰减负责；不同来源的常数不能无标签混合。最终消费的是总能量、
坏秩份额或 layer-cake 平均，而非每一方向的最坏值。

可迁移框架：`ProviderTypedBudgetGraph`；threshold/corank/layer-cake 平均化器。

### 1.7 自守与局部兼容：保留对象键而不是只保留数值

Galois 参数、局部 Langlands 数据、Whittaker 模型、Rankin--Selberg 输入、theta lift、
base change 和 induction 都必须携带统一的局部对象键。published supplier、内部适配器和
最终 consumer 分层登记，防止“同名对象”在不同归一化下被误接。

可迁移框架：`TypedLocalToGlobalCompiler`；声明--供应者--消费者反向追踪。

### 1.8 塔式放大与终端矛盾：所有费用必须只支付一次

跨 cover、跨窗口和跨塔的复合最终落到一条 based determinant line。有限指数、Gram
畸变、归一化、终端估计和失败回路必须属于同一 indexed family。只有在同一对象上完成
复合，才允许把局部收益相加或把费用望远镜消去。

可迁移框架：`OncePaidDeterminantTower`、`SameObjectCertificate`、
`EndToEndWindowContradictionAssembly`。

### 1.9 形式化与计算核验：证据分层而不是用 checker 替代理论

Lean 声明、proof term、axiom census、依赖边、外部论文和独立低内存 checker 分开记录。
checker 用于精确矩阵、Smith、外幂、符号因式分解和回归；它不能把有限样本提升为全参数
定理，也不能证明未被编码的语义对应。

可迁移范式：`evidence separation`；低内存证书；量词/依赖/重复收费 linter。

## 2. 四类方法论资产

### 2.1 新思路

- 有限指数与无限 Gram 是同一 metrized determinant 的两个局部面；
- 支撑、配对和秩结构通常比逐点大小更稳定；
- 失败应被提炼为 obstruction，而不是隐藏在常数中；
- 活动 consumer 才定义“某结果是否真的已证明并被使用”。

### 2.2 新范式

- `saturation-first`：先整数对象，后实度量；
- `cancellation-first`：先精确消主项，后估残差；
- `merge-before-optimize`：先统一供应者和阈值，后优化常数；
- `quantifier-first`：先写 `forall/exists` 顺序，后做估计；
- `normalization-before-aggregation`：先同尺度，后求和；
- `evidence separation`：源码、编译、语义和公理证据不混账。

### 2.3 新框架

- `OncePaidDeterminantTower`：塔中每项费用有唯一 owner；
- `SameObjectCertificate`：有限、度量、评价和消费端共享对象键；
- `ProviderTypedBudgetGraph`：每项预算可逆向追到真实供应者；
- `TypedLocalToGlobalCompiler`：局部数据到全局 consumer 的类型化编译；
- `MetrizedAugmentedEndpointBridge`：整数端点、增广和 Gram 的同对象桥；
- `EndToEndWindowContradictionAssembly`：活动供应图和失败 DAG 的终端闭合。

### 2.4 新工具

- Smith/exterior 双证书；
- Schur complement、伴随矩阵和 leverage 证书；
- threshold/corank/layer-cake 平均化；
- declaration--consumer--supplier 追踪；
- 量词、依赖、owner 与重复收费检查；
- 反例矩阵和失败证书生成；
- 低内存符号因式分解与 compiled-identity 回归。

## 3. 对 Schanuel 的有效迁移

已经实际产生价值的迁移不是“RH 推出 Schanuel”，而是证明设计纪律：

1. CommonRoy 端点必须同时携带整数格、饱和商、评价、Gram 和量词键；
2. actual/raw 评价内容 `3` 与 `1` 的差异必须由 typed cone map 记录；
3. stable coordinate 需要固定 Rees 对象、`t` 无挠、严格尾部和整数分裂；
4. T2 的真实对象是 exterior/determinant chain，不是把 45 维 Pluecker 状态误当原始源；
5. actual image line 上的 varying metric potential 可以精确望远镜；
6. collar 的每层指数 `3^4` 是真实累积量；只能登记为端点势能，再证明次临界或由同基 Gram 抵消；
7. 每个非消失、倒数高度和 transverse complement 必须由独立 supplier 提供。

这些迁移已经排除了三类错误路线：由 Smith 数据猜 Gram、由有限窗口猜全参数稳定性、以及
由环境逐步正性替代实际轨道上的终端非消失。

## 4. 当前最小开放接口

- RH 方法论：十八包均未完成六门验收，尤其缺活动 consumer、同对象费用和证据闭合；
- Schanuel CRC-1：任意关系素理想上的 actual saturated endpoint 尚未构造；
- 稳定尾部：actual bulk 的固定 Rees 表示和 `t`-colon 已闭合，但其尾是 `(Z/3)[t]^4`；自由整数尾、moving top boundary、严格链值增广和 Roy 评价仍未闭合；
- T2 中央：已化为 `D_B tau_B != 0 iff rank(K_B U_B)=2`，但实际轨道的全参数秩二证明未闭合；
- T2 底端：非消失已化为固定 Schubert 条件 `det(F Z_B)!=0`；一旦非消失，倒数高度 `exp(-O(B log B))` 自动成立；
- 全源度量：actual raw source 的 transverse positive complement 未闭合；
- 全局 owner：3-adic 端点势能恰为 `(4q+6)log 3`，不是 `O(1)` owner；尚需 `q(N)` 次临界证明或同基 metrized cancellation；
- CommonRoy Gate I 与 Schanuel 仍为 `OPEN`，没有完成性声明。

## 5. 研究切换规则

只有当上述工具链能在同一 actual endpoint 上同时输出整数、度量、评价、终端非消失和
唯一费用 owner，才进入 Schanuel 主证明闭合阶段。若证明过程中再次遇到对象漂移、量词
错序、重复收费或供应者缺失，就退回相应 RH 方法论包继续提炼，而不是用局部数值结果
越过接口。
