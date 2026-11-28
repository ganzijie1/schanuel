# RH P0 Count/Sum/PointHV/VWin local-to-global 同对象审计

日期：2026-11-26

## 1. 严格结论

这个最小活动切片在源码中已经**命题级闭合**：

```text
CountII + CountV + CountVs + CountIV -> SumIn
CountI + CountZ + CountII + CountIII -> SumOut
SumIn + SumOut                         -> PointHV
PointHV                               -> ThmHV
ThmBab + ThmHV                        -> JointWin
JointWin + ThmBc                      -> VWin
```

`JointWinOfCounts.lean` 还给出 `CountI/II/III/V/Z -> VWin` 的活动组合器。
但该切片仍然**证书级未闭合**：所有主要接口都是 `Prop`，不存在携带供应者身份、
对象键、费用所有者以及反向投影的统一 witness record。因此本审计既不声称 RH
证明完成，也不把单向蕴含误称为可逆 local-to-global 等价。

## 2. 对象键和最小交换图

五级对象键是：

```text
K0 = chi : PChar
K1 = (chi, h : Host, h.chi = chi, t, h.Big t)
K2 = (chi, l, j(l), t, B, LayerLe)
K3 = (chi, E, IsChiField, ld, S)
K4 = (chi, eps, e, t, q, d, x, E)
```

源码实际保证的交换关系可压缩为：

```text
local Count branches on K1
       | sumIn / sumOut
       v
finite prime sums on K2,K3
       | point: S=(S∩Bchi) disjoint-union (S\Bchi)
       v
PointHV(chi,j) -- j:=j_K --> ThmHV(K4)
       | Host(chi,e(x),q,d), hostCond
       v
JointWin(chi,K4) -- plus/minus/two-place merge --> VWinAt(chi,401)
```

这里保持的是同一个 `chi`，以及每一层显式传入的 `Host`、`E`、`ld` 和窗口变量。
并没有一个单一结构体从 Count 一直传到 VWin；同对象性依赖等式
`h.chi = chi`、相同 `Bchi chi`、相同 `IsChiField` 和逐层实例化。

## 3. 量词顺序

关键量词没有被倒置：

- `CountShape`：`forall chi, exists C, forall matching host, ...`。
- `CountI`：`forall chi, exists C r1 r2, forall matching host, ...`。
- `SumIn`：固定 `chi,l,j` 后选择 `C`，随后统一于 host 和局部数据。
- `SumOut`：固定 `chi` 后一次选择 `C,r1,r2`，随后统一于 host。
- `PointHV`：`forall chi j, exists C r1 r2, forall matching host, ...`。
- `ThmHV`：固定 `chi` 后选择 `C,r1,r2`；再对 `eps,A1` 选择 `X0`。
- `VWinAt`：对 `eps` 和 page selector `e`，选择 `J,X0`；随后对窗口选择 `Y`。

所以当前问题不是量词顺序错误，而是存在量只作为匿名数值被拆出和重新包装，
没有证书级 provenance。

## 4. finite return 与运输费用

| 位置 | 有限装配/比较 | 费用 | 是否为完整 return |
|---|---|---|---|
| `sumOut` | 按 `CaseI` 过滤有限 `S`；`Chr.sumBack` 将 `Vn` 比较到 `plusLen` | `C1 + 3*max(CZ,C2,C3) + 4` | 否，仅正向局部比较 |
| `point` | 按 `Bchi chi` 分割 `S`；有限选择 `Cl(l)`，置 `D=sum Cl(l)` | `C0 + D + |Bchi| + |Bchi|*D` | 分支可回访，指数不可恢复 |
| `thmHV` | 取 `j_K(l)`，构造 `Host(chi,e(x),q,d)`，用 `hostCond` 重写 | 不增加指数；阈值 `2^Jchi` | 否 |
| `jointWin` | 合并有限坏素数阈值并取两个 `X0` 的最大值 | 有限和与 `max` | 否 |
| `vwinAt_of_joint` | 合并解析阈值，`VVle.mono` 弱化到目标窗口 | 阈值增大和 bound monotonicity | 否 |

`Finset.filter` 的分割是目前最接近 return 的机制：它能说明一个 prime 应回到
`SumIn` 还是 `SumOut` 分支；但聚合后的指数不能反推出各分支原始指数，因此只能记为
`CLOSED_FORWARD_ONLY`。

## 5. 首个具体未闭合边 G1

首个缺口是 **Count suppliers -> sumIn/sumOut 的 witness-level 装配**。

`CountI` 和各 `CountShape` 分支都是 `Prop`。`sumIn`/`sumOut` 的证明拆出存在常数，
再通过 `max`、加法和固定指数膨胀构造新常数；类型中没有：

1. 原供应者的声明或 artifact 身份；
2. 常数对应的精确对象键；
3. 每一项膨胀的唯一费用 owner；
4. 从 `SumCert` 投影回被选中 `CountCert` 的映射。

这不是说 Lean 的 `sumIn` 或 `sumOut` 未证明。它只说明 P0 所要求的“同对象装配 +
return map + 费用运输证书”尚未由当前命题接口给出。

退出条件是引入 witness-bearing `CountCert`/`SumCert`，并检查 assemble/project 图在
`chi,host,E,ld` 与局部分支数据上交换；所有指数增量各有唯一 owner。

## 6. 方法论提炼

### 新思路

- 把存在常数看作带 provenance 的对象，而不是可随意替换的自然数。
- 把有限 filter 分解视作“部分 return”：分支身份可返回，数值预算通常不可逆。

### 新范式

- **命题级闭合不等于证书级同对象闭合**。先检查 witness 接口，再接受全局装配。
- **从消费者逆向追键**。从 `VWinAt` 的 `chi,E,ld,window` 逆追到 Count，防止同名对象漂移。

### 新框架

- `K0--K4` 五级 local-to-global spine；每条边都承担对象键交换义务。
- 每条聚合边使用 `(forward, return/comparison, cost-owner)` 三元记录。

### 新工具

- 源码哈希 + 锚点检查器，将 theorem presence 与 witness-interface closure 分开。
- 低内存量词前缀、finite aggregation 和费用 owner lint，可逐片增量运行。

## 7. 状态

```text
active_edges=7
propositionally_closed_edges=7
certificate_closed_edges=0
explicit_reverse_returns=0
first_unclosed_edge=G1
P0_LOCAL_GLOBAL_SAME_OBJECT=PARTIAL
completion_claim=NONE
```
