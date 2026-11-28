# RH P0 local-to-global same-object 方法链审计

日期：2026-11-26

## 1. 结论边界

本审计整理的是从局部 Count 估计到 `VWin` 消费者的完整**方法链**，不是只记录
`Count -> VWin` 这一结论。现有源码足以闭合一个较小但真实的子阶段：

```text
有限坏素数集上的 inside/outside 分割
  + 每个 inside 分支的统一上界 D
  + 基数界 |S.filter inside| <= |Bchi chi|
  + point_arith 的一次整体吸收
  = PointHV 的 source-semantic 有限装配
```

这个子阶段记作 `CLOSED_SOURCE_SEMANTIC`。它不包括 witness-bearing Lean record、
compiled proof-term/axiom/artifact join，也不包括从聚合指数反推出局部指数。因此整个
P0 local-to-global 阶段仍是 `PARTIAL`，18 阶段完成度仍不得增加。

## 2. 输入对象与不变量

方法链不是对一组同构类型做估计，而是沿同一依赖键传递：

| 层 | 输入对象 | 必须保持的不变量 |
|---|---|---|
| Count | `chi`, `Host h`, `h.chi=chi`, `t`, `E`, `ld`，及分支局部数据 | 字符、Host、系数字段和局部数据不漂移 |
| Sum | inside 的 `(l,j,hl,LayerLe)`；outside 的有限集 `S` | 同一 `Bchi chi` 决定分支 |
| PointHV | `chi,j,h,t,B,E,ld` | inside/outside 在同一有限 `S` 上互补 |
| ThmHV | `chi,eps,e,t,q,d,x,E` | 用同一 `chi` 构造 `Host`; `hostCond` 只重写 conductor base |
| JointWin | 同一 `chi`、同一 window 数据 | `ThmBab` 与 `ThmHV` 共用其返回的 `Y` |
| VWinAt/VWin | `chi,Ct=401` | 仅以单调性放宽阈值和 bound，不换对象 |

因此“same-object”判据是依赖参数逐项相同或有显式等式运输；相同的秩、指数或结论形状
都不能替代这一判据。

## 3. 局部引理到全局消费者的七段链

### M1 Count 分支

`CountII/CountV/CountVs/CountIV` 供应 inside 分支，
`CountI/CountZ/CountII/CountIII` 供应 outside 分支。存在常数位于外层 `chi` 之后、
所有匹配 Host 和局部数据之前，所以是 fixed-`chi` uniform，而不是逐 Host 重新选择。

### M2 Count -> Sum 归一化

`sumIn` 使用

```text
Cm = max(C2,max(C5,C6))
C_in = C4 + 2*Cm + 9 + l*chi.N
```

`sumOut` 使用

```text
K = max(CZ,max(C2,C3))
C_out = C1 + 3*K + 4
```

组合律是“互斥分支先取 `max`，共同误差只加一次”，而不是把每个分支预算全相加。
现有命题蕴含已闭合。后续
`RH-P0-COUNT-SUM-ACTUAL-WITNESS-CERTIFICATE.md` 已在独立 Lean 源中把真实
`CountI/II/III/IV/V/Vs/Z` 输入和 `SumIn/SumOut` 输出封装为保留输入的证书，给出
两条精确 theorem-application 边、10 条定义性 assemble/project 律、9 个真实存在量
投影和 4 个素性恢复引理。该源尚未由项目固定的 Lean 4.33.1 编译，且内部常数公式仍需
重构为 witness-first constructor；因此状态是
`PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED`，不是完成的 `CountCert/SumCert` 接口。

### M3 Sum -> PointHV 有限装配

这是本轮闭合的 source-semantic 子阶段。源码执行以下可复核步骤：

1. 对有限 `Bchi chi` 中每个 `l` 选择 inside 常数 `Cl(l)`；
2. 置 `D=sum_{l in Bchi chi} Cl(l)`，由非负性得到每个 `Cl(l)<=D`；
3. 用 `S.filter (l in Bchi chi)` 和互补 filter 对任意有限 `S` 作不交分割；
4. inside 部分逐项单调到统一 `D`，outside 部分直接应用 `SumOut`；
5. 由注入得到 `card(filter inside)<=card(Bchi chi)`；
6. 仅调用一次 `point_arith`，得到
   `C_point=C0+D+K+K*D`，其中 `K=card(Bchi chi)`。

这个组合不是形式上的“求和后显然成立”：`point_arith` 正是把有限分支个数、统一指数和
线性 `B` 误差同时吸收到一个全局指数的算术接口。

### M4 PointHV -> ThmHV 参数专门化

取 `j(l)=Nat.log l (K.Rl l (Lchi chi l))+3`，再由
`(chi,e(x),q,d)` 构造同一字符上的 `Host`。`Host.Big` 来自 window 假设，
`hostCond` 将 Host conductor 改写为消费者使用的 `condF E`。这一段不增加 Point 指数，
但引入阈值 `X0=2^(Jchi ...)`。

### M5 ThmBab + ThmHV -> JointWin

解析分支提供 `Y`；算术分支在同一个 `Y` 上消费。阈值采用
`X0=max(X_Bab,X_HV)`，有限坏参数采用列表和 `P=sum list`，随后由
`member <= sum < q,d` 一次排除。共同 window 不能分别选择后再声称相同。

### M6 JointWin + ThmBc -> VWinAt

先令 `J'=max(J,1)`、`P'=max(P,chi.N)`，再把所有 eventual 阈值取有限最大值。
`VVle.mono` 只在同一 `E,t(x)` 和同一分解上放宽最终 bound。量词顺序为
`eps,e -> exists J',X0 -> forall X,q,d -> exists Y -> forall x,E`；不存在依赖未来
`q,d,x,E` 的提前 witness。

### M7 VWinAt -> VWin

最后仅做 `forall chi, VWinAt chi 401` 的逐字符封装。它不补充任何上游供应者，也不把
前六段的证书缺口消除。

## 4. 统一性与量词规则

全链使用四条量词纪律：

1. **存在量向外提升必须有有限性**：`Cl(l)` 可统一成 `D`，因为 `Bchi chi` 有限；
2. **阈值合并必须在同一外层键下**：只对固定 `chi,eps,e,t` 的阈值取 `max`；
3. **共享 witness 只选择一次**：`JointWin` 中的 `Y` 由解析分支选择，算术分支消费；
4. **后见参数不得污染先前常数**：Count 常数不能依赖随后量化的 Host、字段或有限集。

M3 满足这四条规则。全链的命题量词也由源码给出，但 witness provenance 尚未成为类型。

## 5. 成本归属与组合律

| 成本 | 唯一 owner | 组合律 |
|---|---|---|
| `2*max(C2,max(C5,C6))` | `sumIn.max_normalization` | 互斥 case 取 max，一次收费 |
| `l*chi.N` 与 `9` | `sumIn` 局部吸收/最终 slack | 各加一次 |
| `3*max(CZ,max(C2,C3))` 与 `4` | `sumOut` | case 归一化和最终 slack 各一次 |
| `D=sum Cl(l)` | `point.inside_uniformization` | 每个 inside prime 进入 D 一次 |
| `K+K*D` | `point_arith` | 整个 finite filter 装配一次 |
| `max(X_Bab,X_HV)` | `jointWin_of` | 两个阈值合并一次 |
| `max(J,1)`, `max(P,chi.N)`, eventual max | `vwinAt_of_joint` | 只扩大 admissible 区域，不重收指数 |

禁止的重复收费包括：既对 `Cl(l)` 求和又逐个把 `Cl(l)` 再加到 `C_point`；既收各互斥
case 又收其 `max`；把阈值放大伪装成新的指数损失。

## 6. 失败模式与修复

| 失败模式 | 为什么失败 | 修复接口 |
|---|---|---|
| 把 Sum Prop 反演成原 Count 常数 | existential aggregation 已遗忘输入 | 只从 `AssembledSumCert.inputs` 投影 |
| 为每个 `S` 重新选择 D | 破坏 fixed-`chi` uniformity | 在量化 `S` 前对固定 `Bchi chi` 选 D |
| inside/outside 使用不同 `Bchi` | filter 不再互补 | 把 `chi` 和 `Bchi chi` 放进共同对象键 |
| 分别选择两个 window Y | 不能把解析与算术结论逐点合并 | 由 ThmBab 选择 Y，ThmHV 消费同一 Y |
| 只比较结论形状或数值上界 | 无法证明字段、Host、局部数据相同 | dependent key + 显式 equality transport |
| max 后再次收每个分支费用 | 重复收费 | cost-owner ledger 和互斥 case lint |
| 把 source theorem 当 compiled closure | 缺 proof-term/axiom/artifact 证据 | 独立 compiled/axiom/artifact join |

## 7. 形式化接口

建议的最小接口不是一个巨型证书，而是可组合的四类记录：

```text
LocalCert key value proof producer
AggregateCert inputs output formula charges
FinitePartitionCert whole inside outside disjoint union_eq card_bound
ThresholdMergeCert outer_key inputs merged monotone_projections
```

每条边实现：

```text
assemble : input bundle -> aggregate certificate
forget   : aggregate certificate -> existing Prop
project  : aggregate certificate -> retained input certificates
```

`project` 只允许从保留输入的 enriched certificate 出发；不要求也不允许从 arbitrary
output Prop 构造伪逆。M3 的下一步实现应优先把 filter 分割、`D` 统一化和
`point_arith` 成本公式封装为 `PointAssemblyCert`。

## 8. 可迁移到超越数论的工具

1. **有限局部分支编译器**：把有限坏地点、关系素理想或评价点分成互补 case，先统一各
   case 的局部预算，再一次吸收到全局高度；
2. **同对象依赖键**：在 Roy/乘积公式装配中把关系格、评价映射、有限分母和加权 Gram
   绑在一个 dependent key 上，拒绝只凭 Smith 数据相同进行替换；
3. **共享 witness 范式**：Archimedean 小值窗口必须由一个 provider 选择，所有有限地点
   和高度 consumer 消费同一个窗口；
4. **max-versus-sum lint**：互斥局部失败模式取 max，并列独立费用才求和，可防止指数
   预算重复收费；
5. **部分 return 语义**：有限 partition 可以返回分支身份，但通常不能恢复聚合前的高度
   常数；超越数论的 quotient/extension 证书也必须区分这两种 return；
6. **消费者逆向量词审计**：从终端乘积公式消费者逆追关系、地点、窗口和阈值，检查任何
   常数是否非法依赖未来参数。

这些是可迁移的方法与检查工具，不是 RH 结论向 Schanuel 的逻辑蕴含。

## 9. 状态

```text
method_chain_nodes=7
finite_partition_substage=CLOSED_SOURCE_SEMANTIC
finite_partition_reverse_numeric_recovery=IMPOSSIBLE_FROM_OUTPUT_PROP
witness_record_implementation=PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED
compiled_axiom_artifact_join=OPEN
P0_LOCAL_GLOBAL_SAME_OBJECT=PARTIAL
RH_stage_completion_increment=0
completion_claim=NONE
```
