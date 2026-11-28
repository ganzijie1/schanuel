# RH/GRH Lean 成果到 Schanuel 工具链的迁移审计

日期：2026-11-25

## 0. 结论

本审计不声称已经逐条研究完 RH 工程的全部 1,478,243 个依赖常量。可确认的是：五个顶层 RH/GRH 导出定理已经由外部项目完成编译、内核复核和精确公理闭包检查；本工作区的数学语义与规格忠实性审计仍未完成。因此，下面严格区分三种状态：

- **P（proved/verified）**：有限维数学恒等式已有完整证明，或 RH 顶层导出已获外部编译与多内核验证；
- **C（computational/conditional）**：只有精确有限计算、源码局部审计或带前提的定理；
- **O（open）**：迁移到 Schanuel 所需的新定理，当前没有证明。

核心结论如下。

1. RH 工程可严格迁移的是“有限处整除/饱和度 + 阿基米德范数 + 饱和商斜率 + 乘积公式”的**传动装置**，以及证明依赖和规格忠实性的审计方法。
2. 对当前 Schanuel 路线，正确载体不是完整核、任意最大子式或迹类算子，而是曲线条件下的**秩一证书商**
   `Q_E = Phi_E^(-1)(Z*1)/ker(Phi_E)`。
3. Smith 数据、局部余核长度、商度数可加性和短向量定理能够形式化该对象的有限处骨架，但不能给出所需的阿基米德商余体积上界。
4. RH 中产生强增益的 theta lift、CM 特殊值、Hecke 整除、自守迹公式和 Selmer/Galois 输入依赖特殊算术对象，不能移植到任意指数点。
5. 当前唯一值得继续从 RH 工程抽取的内容，是由一个明确 Schanuel 瓶颈反向指定的局部引理。开放式继续遍历全部 RH 声明，预期收益很低。

因此，RH 线已经提供了成熟的**商格语言、局部—整体记账和形式化验收框架**，但尚未提供可导出 Schanuel 的新超越输入。工具链仍未达到“进入 Schanuel 证明并宣称闭合”的门槛。

## 1. RH 成果的证据等级

### 1.1 已外部验证的顶层事实（P）

依据 `RH-LEAN-FULL-AUDIT.md` 记录的独立验证：

- 175,187 个项目模块全部编译；
- 61.57 GB 导出在隔离环境中字节级复现；
- `leanchecker` 对全部模块零拒绝；
- `nanoda`、`con-leche`、`con-ron`、`lean4lean` 完成相应独立复核；
- 五个导出定理的精确公理集合均为
  `[propext, Classical.choice, Quot.sound]`；
- 五个导出合计依赖 1,478,243 个常量，`riemannHypothesis` 单独依赖
  1,478,219 个常量，依赖图约 1.16 亿条边。

这证明发布的 Lean 对象在所报版本下具有内核闭包。它不自动证明每个中间定义忠实表达其名称或论文叙述，也不等于本工作区已经逐引理完成数学重构。

### 1.2 已读源码与数学审计（P/C）

`RH-LEAN-FULL-AUDIT.md`、`RH-LEAN-TOP-CHAIN.md` 以及 I1/I2/I3/III3/III4 等分账已经核对大量承重链。典型的已闭合局部链包括窗口 Landau 原理、若干有限群角色恒等式、格斜率与对偶、局部 Smith/余核长度接口、平滑向量和若干局部—整体拼装。

但总账仍明确把 III1、III2、部分 II1/II4/III3 和全部声明级语义闭包列为未完成。因此这些材料只能支持“已核对的接口可复用”，不能支持“RH 全部引理已研究完”。

### 1.3 本工作区精确计算（C）

局部 Fitting/Smith、Pluecker 比值和小参数秩扫描是精确整数或有限域计算，可作为猜想筛选器和回归测试。它们不是一般参数定理。例如：

- `LOCAL-FITTING-SMITH-BUDGET.md` 的 `A=1,2` 局部 Smith 直方图；
- `CURVE-CERTIFICATE-QUOTIENT-LATTICE.md` 的有限曲线/平面比较；
- `BASEPOINT-FREE-PLUCKER-HEIGHT-DECOMPOSITION.md` 的 404 个小模型全秩测试。

任何从这些数据外推到任意 `A,B,E` 的结论都仍属 O。

## 2. 可严格迁移的方法

### 2.1 秩一证书商，而非“大核短向量”（P）

令整数矩阵 `A=[B;c]`，且
`rank(A)=rank(B)+1`。常数方向的证书模掉全部 syzygy 后形成秩一商。若
`Delta_r(M)` 是秩 `r` 矩阵最大子式的 gcd，则 Smith 标准形给出

```text
a = Delta_(r+1)(A) / Delta_r(B).
```

结合 Gram 行列式与 Cauchy--Binet，有精确公式

```text
covol(Q)
  = [Delta_(r+1)(A)/Delta_r(B)] sqrt(det(BB^T)/det(AA^T))
  = ||pl_prim(B)||_2 / ||pl_prim(A)||_2.
```

这是有限维线性代数定理（P）。它揭示了三个重要迁移原则：

1. 完整核中存在很多短 syzygy，不控制非零证书类；
2. 单个方便的最大子式不控制相邻原始 Pluecker 范数比；
3. 所有 Smith 公因子在正确的商余体积中精确抵消，目标是相邻行列式线的**比值**。

对 Schanuel 当前两对数模型，应固定使用

```text
Q_E = Phi_E^(-1)(Z*1) / ker(Phi_E),
```

而不是再对 `ker(Phi_E)` 直接应用 Siegel 引理。

### 2.2 有限处 Smith 长度与短正合列记账（P，接口迁移）

RH 工程的 `ReciprocityTheory/DualLattices` 链提供：

- `UpSmith.lean`：Smith 数据；
- `HasLenCokerDet.lean`：局部余核长度等于行列式赋值；
- `hasLen_ext'`：短正合列中的长度乘法/加法；
- `SmithNormalFormStatement.lean`：在更大格构造中运输商数据。

这些结果可直接承载 `a_E` 的素数分解和饱和指数，属于已经存在的形式化骨架（P）。但它们只控制有限处，不控制指定复嵌入下的最短代表（后者为 O）。

### 2.3 饱和商的斜率可加性与短向量（P，接口迁移）

`Formalism/LatticeSlopes` 中的可迁移核心是：

- 饱和正交商的度数/余体积可加性（`DegQuot`）；
- 由余体积产生非零短向量（`ShortVector`）；
- 对偶、饱和化和 Harder--Narasimhan 过滤的有限秩记账。

对秩一 `Q_E`，若能够独立证明

```text
log covol(Q_E) = O_G(N^kappa polylog N),  kappa < u,
```

那么普通欧氏系数范数已经足够；从系数范数到点值证书范数只损失
`O_G(E+log s)`，在 `E=O(N^1.2)<N^u` 时仍有严格余量。

这里“斜率定理把余体积上界转成短向量”是 P；上述结构化余体积上界本身是 O。不能把两者合并写成 RH 已经证明了目标。

### 2.4 局部 Fitting 赋值的 Toeplitz 截断法（P/C）

若局部 Smith 指数为 `e_i`，把多项式矩阵模 `q^k` 展开成块 Toeplitz 矩阵 `T_k`，则

```text
dim coker(T_k) = sum_i min(k,e_i),
d_k-d_(k-1) = #{i : e_i >= k}.
```

该恒等式是 P。它允许只做有限域秩计算而恢复局部 Smith 直方图，避免巨大整数 Smith 标准形导致的内存爆炸。`A=1,2` 的具体直方图是 C。

对 Schanuel 的用途是：

- 分离结构性谱碰撞与偶然图表因子；
- 估计某一素数或谱参数处的饱和代价；
- 用按精度递增的秩计算替代一次性大矩阵分解。

这是一项已经成熟、适合低内存工作的计算—证明接口。

### 2.5 “有限处下界 + 阿基米德上界 + 乘积公式/斜率”的架构（P/C）

RH 顶层路线的可迁移抽象是：

```text
有限处强整除
  + 阿基米德算子/格范数上界
  + 饱和商/斜率不等式
  + 乘积公式
  -> 矛盾或零点排除。
```

这个组装范式在 RH 语境中是已验证顶层证明的一部分（P），但迁移到任意指数数据需要重新构造有限处增益和指定复嵌入的锚定对象（O）。真正可复用的是“如何组合各地预算”，不是 RH 中产生预算的算术对象。

### 2.6 先选辅助数据、后进入宿主估计（P，方法论）

RH 的同时辅助素数选择链体现了一个可靠范式：先统一选择互异辅助素数并排除有限坏集合，再把它们交给宿主不等式；不在看到宿主误差后自适应挑选。这能防止量词顺序被悄然交换。

对 Schanuel 可迁移为：节点、jet 阶数、Pluecker 图表或有限处应在调用全局高度估计前统一选定，并明确坏素数/退化图表集合。该原则本身不提供高度增益，但应成为所有未来选择子定理的形式化接口约束。

### 2.7 窗口隔离、唯一主项与缺陷预算（P，有限迁移）

I1 的窗口 Landau 证明使用：在局部有限障碍集中选择避开等距冲突的参数，使最近极点唯一；再把主部下界与窗口上界比较。II4 的 frame/trace 线则把主项、非对角项和 frame defect 分开记账。

可以迁移的不是 zeta 极点结论，而是两个设计模式：

- 通过显式避开有限退化集合，保证一个唯一可追踪的主项；
- 对近正交系统保留 defect 项，不把“近似单位阵”当成单位阵。

这适用于分布式谱选择子、Gram 矩阵和多个 Pluecker 图表的覆盖证明。它目前只是一种证明组织范式，不是闭合 Schanuel 的定理。

## 3. 不可直接迁移的 RH 输入

### 3.1 Theta/CM/Hecke 整除链

RH 的有限处增益来自数域、CM/Hecke 数据、theta 提升、特殊值公式和素理想整除。任意复数 `z_i` 及 `exp(z_i)` 没有自然携带这些对象。把同一 theta 链直接套到一般指数系统会丢失有限处整除来源。

状态：RH 内部顶层用途获验证（P）；对 Schanuel 的统一构造不存在（O）。

### 3.2 自守迹公式与近正交 frame

迹公式可以在特定表示族中分离稳定主项并控制非对角贡献，但它不自动给出 Roy jet Macaulay 商的原始 Pluecker 比值。若没有明确函子把该商送入自守周期格，并保持有限处饱和与指定复嵌入范数，则只是类比。

状态：RH 源码审计仍有深层 descendant 未完成（C）；所需桥梁为 O。

### 3.3 Galois/Selmer/covolume 输入

这些输入控制特定算术表示的分母和余体积，不能检测任意指数点的代数关系。特别是 RH 或 Dirichlet GRH 本身没有包含 `trdeg`、指数 predimension 或任意 Khovanskii 系统的量词。

状态：不能从顶层 RH/GRH 逻辑推出 Schanuel（P，命题接口审计）；新编码定理为 O。

### 3.4 迹类/核范数不等于算术 Fredholm 行列式

RH 的相关文件证明 Hilbert--Schmidt 因子分解、迹类性、核范数界及有限张量迹公式。源码搜索未发现同时满足以下条件的对象：

- Fredholm/正则化行列式；
- 外幂系数的整数格；
- 指定复嵌入的小奇异方向累积；
- 随累积方向数次线性增长的共同分母。

因此“把许多 Roy-small 方向放进迹类算子”尚不能压缩算术成本。`ArithmeticNuclearSlopeDeterminant` 仍是 O。

### 3.5 未锚定的乘积公式与 root-grid separation

RH 高度模块可以在代数曲线或函数域上使用乘积公式，也能为每个截面选择有利的代数点。但 Schanuel 需要同一个对象在指定点
`(log 2,log 3)` 的贡献受控。存在某个有利代数点不等于控制这个固定复点。

连续邻域修复也不够：点值越小，可控制邻域的质量越小，除以该质量会吃掉 Roy 指数。缺失的是离散范数、迹、resultant 或结构传播，而不是再加一个普通连续性估计。

## 4. 对当前 Schanuel 线路的精确接入

设假想代数关系 `G(log 2,log 3)=0`，在
`R_G=Z[U,V]/(G)` 上用离散流 jet 构造 Macaulay 映射 `Phi_E`。RH 工具链能接管的部分与开放部分如下。

| 层 | 所需对象 | RH 可提供 | 状态 |
|---|---|---|---|
| 有限处 | 常数方向的饱和指数 `a_E` | Smith、局部余核长度、短正合列记账 | P |
| 商格 | `Q_E=Phi_E^(-1)(Z)/ker Phi_E` | 饱和商、对偶和度数可加性 | P |
| 阿基米德 | `covol(Q_E)` 或第一极小值 | 一般短向量定理可在获得余体积界后使用 | P/条件式 |
| 结构上界 | `log covol(Q_E)<N^u` | RH 没有针对离散流 Macaulay 矩阵的相邻 Pluecker 取消 | O |
| 指定点下界 | Roy-small jet 强制 `log covol(Q_E)>=N^u-o(N^u)` | 精确投影恒等式已给出 | P |
| 矛盾 | 同一 `Q_E` 的上下界冲突 | 只差结构上界 | O |

最小的新定理应表述为：在每个固定实际次数层上，利用 `G` 同时控制有限处饱和和阿基米德 syzygy 取消，证明

```text
log (||pl_prim(B(P))||_2 / ||pl_prim([B(P);c(P)])||_2)
   <= O_G(N^kappa polylog N),   kappa<u,
```

并且常数对该层所有非零 `P` 一致。

这比“新建完整算术 Nullstellensatz”窄，也比“找一个小行列式”强。它是 RH 斜率骨架与 Schanuel 离散流模块之间的唯一明确缺口。

## 5. 高度控制的正面与负面结论

### 5.1 已证明的系数高度取消机制（条件于固定秩/无基点层）

在常秩且两个最大子式系统无公共基点的次数层，矩阵条目对 `P` 线性，故相邻 Pluecker 映射拉回的线丛次数分别为 `r` 与 `r-1`。系数项目高度在比值中只留下

```text
-h(P) + structural metric anomaly.
```

因此系数高度不应乘上 `A`、`AB/K` 或目标秩。这个线丛次数取消在其前提下是 P；跨所有实际次数层的统一无基点/固定秩全球化仍为 O。

### 5.2 仍未控制的结构性异常

逐个对两个 Pluecker 向量用 Hadamard 界会各自支付目标秩，重新产生超临界指数。需要的是两个相邻行列式线之间的直接度量比较，例如二项 Koszul 复形的 determinant-of-cohomology 度数在公共大项抵消后的界。

现有算术 Riemann--Roch、Quillen metric 或 HN 可加性只给正确语言，不自动证明该二级异常是次临界的。把“形式上大项会抵消”升级为数量上 `O(N^kappa)` 是 O。

### 5.3 过采样的正确用途

增加节点或 jets 会扩大 syzygy 空间，并使精确 Smith--Gram 商余体积单调不增。这允许在一个方便的最小 packet 上证明上界，再传给完整 Roy packet。过采样本身不会产生非零短证书类；它只在已有商界时改善或保持该界。

## 6. 形式化验证范式

RH 审计本身提供了比具体数学模块更成熟的可迁移工具。

### 6.1 四层证据必须分离

1. 源码能编译；
2. 导出定理的内核/公理闭包；
3. 精确 proof-term 依赖闭包；
4. 规格忠实性与数学语义审计。

任何一层不能替代下一层。尤其是一个字段填入 `trivial`、一个适配器忽略参数或一个 `Statement` 只是接口，都可能不影响内核正确性，却削弱名称所暗示的数学含义。

### 6.2 Schanuel 未来形式化的最低验收项

- 顶层定理必须直接出现 `trdeg`、指数 predimension 或等价的有限 Khovanskii 结论；
- `Q_E`、饱和化、局部长度、阿基米德范数必须在同一商对象上；
- 节点、图表和坏素数选择的量词顺序显式化；
- 每个“非零”必须有可追踪的 determinant/resultant/Smith 证据；
- 计算只生成候选证书，最终由内核检查证书或一般引理；
- 建立小规模回归：关系自由情形不得推出与 Waldschmidt 辅助多项式矛盾的统一上界；
- 把参数不等式单独形式化。当前 `formal/ParameterGap.lean` 只有源级证明和外部符号检查，尚未在本机 Lean 工具链编译，状态为 C 而非 P。

### 6.3 内存友好的形式化/计算流程

- 先用 proof-term 依赖图定位承重声明，不按完整 import 闭包盲读；
- 局部 Smith 用 Toeplitz 截断秩与模素数算法；
- Pluecker 问题优先计算相邻原始向量或选定商，不构造全体巨大子式矩阵；
- 一般定理与小参数扫描分文件、分状态保存；
- Lean 大工程采用已经验证的外部构建结果作为基线，本地只编译新建的窄接口和其最小依赖闭包。

## 7. 可检验的新工具路线

按预期收益排序：

1. **相邻 determinant-line 取消定理（首选）**：对离散流曲线 Macaulay 复形，直接证明原始 Pluecker 比值的次临界界。
2. **选定行/选定商的局部 Smith 上界**：不要控制完整逆矩阵或全部 Smith 指数，只控制常数方向在 `Q_E` 中的分母。
3. **分布式谱选择子 + 饱和商**：利用多个节点降低单节点高阶选择子的次数，同时把分母只记到被选定的一维输出。
4. **缺陷可控的 Gram/frame 证书**：必须同时给出有限处整数格和 frame defect 的显式界；纯数值最小奇异值不够。
5. **算术核行列式**：只有在证明外幂系数整性和共同分母次线性增长后才值得恢复无限维路线。

每条路线都必须先通过两项回归测试：

- 在不使用 `G(log2,log3)=0` 时，不能推出 Roy-small 多项式不存在；
- 在使用 `G` 后，必须明确指出它在哪个有限处或阿基米德取消步骤产生严格改善。

## 8. 不能升级为定理的当前计算信号

以下现象只支持研究方向，不构成一般证明：

- 小参数固定 `P` 的相邻秩差经常恰为一；
- 若干小模型的相邻 Smith 指数远小于朴素 pivot 证书；
- 过采样会显著降低低次数多项式右逆的次数和范数；
- 完整 Pluecker/完整逆常重复支付判别式或阶乘，而选定一行可能避免该成本；
- 某些次数层中原始 Pluecker 比值为负对数。

要升级为 P，至少需要统一秩一性、选定商的整数右逆、参数一致的高度界以及对所有实际次数层的处理。

## 9. 研究决策

RH 线不应继续作为“先把全部 175,187 个模块逐文件读完才允许碰 Schanuel”的无限前置条件。更严格且有效的门槛是：

- 已经抽取的 Smith/商格/斜率/乘积公式接口保持可调用；
- Schanuel 主线每出现一个精确缺口，再回到 RH 依赖图查找该类型的定理；
- 若不存在，就把缺口写成独立有限维定理并直接攻坚；
- 只有当相邻 determinant-line 上界、Kummer 数值权稳定性或其他独立的新超越输入闭合时，才进入“证明 Schanuel”的宣称阶段。

当前最具体的攻坚目标仍是秩一 `Q_E` 的相邻原始 Pluecker 比值界。RH 工具链已经把其余局部—整体组装压缩为标准部件，但没有替我们证明这个界。

## 10. 本审计依据的主要工作区材料

- `RH-LEAN-FULL-AUDIT.md`
- `RH-LEAN-TOP-CHAIN.md`
- `RH-LEAN-I1-LANDAU.md`
- `RH-LEAN-I2-BALANCE.md`
- `RH-LEAN-I3-COHOMOLOGY.md`
- `RH-LEAN-III3-GALOIS-DESCENT.md`
- `RH-LEAN-III4-SMOOTH-VECTORS.md`
- `RH-LEAN-INDUCTION-AUTOMORPHY.md`
- `RH-LEAN-FILE-RECONCILIATION.md`
- `RH-HEIGHT-TO-EAJLB-AUDIT.md`
- `RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md`
- `CURVE-CERTIFICATE-QUOTIENT-LATTICE.md`
- `LOCAL-FITTING-SMITH-BUDGET.md`
- `BASEPOINT-FREE-PLUCKER-HEIGHT-DECOMPOSITION.md`
- `CERTIFICATE-QUOTIENT-MONOTONICITY.md`
- `SCHANUEL-TOOLCHAIN-READINESS.md`
- `formal/README.md`
- `formal/ParameterGap.lean`

## 11. 新迁移实例：从 bulk cancellation 到平移局部 defect cells

RH 上同调/变形计数中可迁移的对象不是某个 Selmer 消失结论，而是
framed mapping-cone 范式：先让共同 cochain bulk 在同一复形中抵消，
再把真正不统一的部分保留成有局部模板的 defect。实际 T4 production 相邻增长
现在给出了这个范式的精确有限维实例。

在窗口 `(q,M,E,R,B)=(2,2,3,1,1)`，旧 production 行空间的秩为 14；
单独增加颜色或普通 jet 后，秩都升到 18。因此原先要求的 `B=YA` 在
`Q` 上已经失败，不能继续作为 Schur 接口。但尾行模旧行空间的维数在
两个方向都恰为 4，所以可精确改写为

```text
B=Y A+W E,
```

其中 `E` 由四个真实尾行组成，是应进入相邻 mapping cone 的 defect
cell，而不是被强行消去的误差项。穷举所有 literal 四行基并用行 Hermite
格计算后，颜色方向的最小公共分母为 8，普通-jet 方向为 1。

这个四维数只属于 `q=2` 的实际有限端点。对完整子族
`M=2,E=3,R=B=1`，精确全 `q` 计算给出

```text
rank A_q=4q+6,  dim ker A_q=2q,
rank(row(A_q,B_face)/row(A_q))
 =rank(row(A_q,R_face)/row(A_q))=2q.
```

因此全局 defect 并非固定维，而是由两个局部关系及其 `s`-平移组成的
固定宽度模板。颜色面和 jet 面的自然局部换基为
`[[-1/2,1/4],[-2/3,2/3]]`，含 2-primary 与 3-primary 分母。

这给出新的可迁移范式：

```text
共同 bulk 的 based cancellation
  -> 计算实际相邻行商，而不是假设行包含
  -> 将行商分解为固定宽度、可平移的带标签 defect cells
  -> 在完整多面复形中检查 defect 的符号抵消、有限处 consumer 和高度。
```

它也给出精确失败边界。有限端点的小 defect 不等于全局固定秩，也不等于 integral cancellation；
颜色面的 2-primary 分母不能由现有 `Z/3Z` constant-line consumer 吸收。
尚未证明四个面的平移 defect cells 形成可缩子复形，也未证明一般生产窗口中
增广基变换具有次临界高度。因此这是一次已证实的
方法论迁移和新的接口缩减，不是 Gate G/I 或 Schanuel 的闭合。

证据与复现见 `T4-ACTUAL-PRODUCTION-SCHUR-EQUATION-AUDIT.md` 和
`T4-ACTUAL-DEFECT-TRANSLATION-CELLS.md`、
`computations/t4_actual_production_schur_equations.py` 与
`computations/t4_actual_defect_translation_family.py`。

后续四面审计又修正了“先反演面换基再清分母”的策略。保留每个平移
位置的共同抽象关系 cell `Z^2`，把颜色与 jet 两个积分 readout 纵向合并，
得到多项式符号 `J(z)`。六个最大子式除以二后有常系数 Bézout 恒等式，
adjugate 因而给出固定带宽整数左逆

```text
L(z)J(z)=2I.
```

对所有因果截断 `q>=1`，联合 Smith 型严格为
`diag(1^q,2^q)`；torsion rank 随 `q` 增长，但 exponent 恒为二，左逆
行/列范数界也与 `q` 无关。单独两面的行列式 `24^q` 与 `4^q` 因而不是
应在乘积公式中逐平移支付的分母。

这形成一个更精确的通用工具：**不反演相邻面比较；保留共同源 cell，
对联合面映射计算 Smith exponent 和带宽左逆。** 但它仍需一张独立的
规格忠实账：本例字面 mode/B 与 Euler/R source lifts 分别以秩 `6/8`
和 `4/6` 失败，所以抽象 joint cell 尚未嵌入真实 production 四面链。
见 `T4-TRANSLATED-DEFECT-FOUR-FACE-AUDIT.md`。
