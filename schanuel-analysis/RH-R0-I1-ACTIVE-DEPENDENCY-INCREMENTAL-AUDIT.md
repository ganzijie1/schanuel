# R0/I1 Landau 活动依赖增量审计

日期：2026-11-26

## 0. 结论边界

本轮选择 R0 中最靠前、又能独立推进的切片：

```text
Level.FormB
  -> level_family
  -> zeroFree_of_rpow_window
  -> windowHyp_of_rpow
  -> lemmaL
  -> poleData + windowHypU_of_windowHyp + landau_window
  -> ZeroFree
  -> Level.ZeroFreeAbove
  -> zeroFreeOn_of_core / zeroFreeOn_of_chainTied
```

这不是“Landau 定理成立”这一条结论的重复整理，而是对活动证明过程的五层拆解：

1. supplier--adapter--consumer 的真实源码边；
2. 每条边保持的对象键；
3. 外层量词和见证依赖；
4. 三本互不合并的费用账；
5. 失败模式、修复顺序与证据边界。

本轮闭合的是固定提交上的 **source + semantic + object + quantifier + charge** 切片。以下仍开放：局部 `.olean`、精确 compiled proof-term edge、逐节点 exact axiom set、canonical export 绑定，以及 I1 输出到统一 `VWinAt/VWin` 的同对象运输。因此不宣称 RH、I1 完整阶段或 Schanuel 已完成。

## 1. 活动三角，而非 theorem-name 三角

### 1.1 外层供应者

`UpperTheory.Comparison2.level_family` 接受同一个 `Level Lambda`，产生有限正权族 `F_Lambda` 和两个双向/等式适配器：

```text
hG : forall y, Gm F_Lambda y = Lambda.Gm y
hZ : forall theta, ZeroFree F_Lambda theta <-> Lambda.ZeroFreeAbove theta.
```

这里的对象键是

```text
R0-I1|Lambda|F_Lambda|KEPT(Lambda)|theta|la|delta=la-1|C=1.
```

`F_Lambda` 不能换成任意有限特征族，因为正权、`KEPT`、primitive character 和 `hG/hZ` 正是后续 residue 符号与零点对象的来源。

### 1.2 主适配器

`UpperTheory.Comparison2.formB` 的 proof body 直接调用
`Deduction.zeroFree_of_rpow_window F_Lambda`，而不是只 import 一个名字相近的 Landau 接口。它执行四个有类型的变换：

```text
la > 1                    -> delta := la - 1 > 0
HasWindows                -> forall Y0, exists Y >= Y0, full interval control
Lambda.Gm                 -> Gm F_Lambda                  by hG
ZeroFree F_Lambda theta   -> Lambda.ZeroFreeAbove theta   by hZ
```

`C=1` 只属于 power-window 包装器；它不是 `PoleData.growth` 的常数，也不是 Landau 内部比较常数。

### 1.3 内层消费者

`zeroFree_of_rpow_window` 的 body 是一条真实调用边：

```text
full rpow window
  -> windowHyp_of_rpow
  -> WindowHyp F theta delta
  -> lemmaL
  -> ZeroFree F theta.
```

`lemmaL` 再把相同的 `F, theta, delta` 同时送入：

```text
poleData F
windowHypU_of_windowHyp F delta h
landau_window
charFamily_LFunction_ne_zero_of_one_le_re.
```

它按 `Re(s) >= 1` 与 `Re(s) < 1` 分支：前者由已知非消失性处理，后者把实际零点送入 `zeroSet F`，由 `landau_window` 排除。这个 case split 是活动证明结构，不是注释性说明。

### 1.4 下游实际消费

`zeroFreeOn_of_core` 直接把 `formB Lambda` 与同一个 `Lambda, la`、窗口不等式放入 `zeroFreeOn_of_tiedWin`。`zeroFreeOn_of_chainTied` 再把具体 `ChainTied` 数据适配到该 core consumer。

因此可确认的 terminal 是本地的 `ZeroFreeOn Q` 路线，而不是最终 `VWin`：

```text
formB -> zeroFreeOn_of_core -> zeroFreeOn_of_chainTied
```

I1 并未构造 Count/Sum/PointHV，也未构造 `VWin = forall psi, VWinAt psi 401`。

## 2. 对象键与语义保持

| 边 | 输入对象 | 输出对象 | 必须保持 | 禁止替换 |
|---|---|---|---|---|
| `level_family` | `Lambda` | `F_Lambda,hG,hZ` | `KEPT`、正权、primitive characters | arbitrary `CharFamily` |
| `formB` | `Lambda,la,theta,HasWindows` | `ZeroFreeAbove` | 同一个 `theta`；`delta=la-1`；`C=1` | isolated good point |
| `windowHyp_of_rpow` | full multiplicative interval | `WindowHyp` | 全区间、任意下界后的见证 | 单点或平均控制 |
| `windowHypU_of_windowHyp` | `y`-窗口 | `u=log y` 窗口 | `theta,delta,eta` 与 Jacobian | 丢失 `exp u` Jacobian |
| `poleData` | 同一个 `F_Lambda` | `Phi,Z,g` | symmetrized `Phi` 与匹配 `zeroSet F` | 只删逆/共轭零点 |
| `landau_window` | `PoleData + WindowHypU` | `Re(z)<=theta` on `Z` | 唯一最近极点、严格 base gap | 多极点主部直接相加 |
| `hZ` | `ZeroFree F_Lambda theta` | `Lambda.ZeroFreeAbove theta` | 同一个 `theta` | 只凭相同类型重建对象 |

对象键方法的发现是：在这一切片中，同类型远远不够；实际闭环依赖 `level_family` 同时给出的 `hG` 与 `hZ`。这是一种 **成对适配器证书**：输入函数的等式和输出谓词的等价必须来自同一次对象构造。

## 3. 量词账

外层精确前缀为

```text
forall Lambda,
  forall la, 1 < la ->
    forall theta, 0 < theta -> theta < 1 ->
      (forall Y0, exists Y >= Y0,
        forall y in [Y,Y^la], Lambda.Gm y <= y^theta)
      -> Lambda.ZeroFreeAbove theta.
```

依赖关系是：

- `F_Lambda` 只依赖 `Lambda`；
- `delta=la-1` 依赖 `la`；
- 每个 `Y` 可依赖 `Y0,Lambda,la,theta`；
- `WindowHyp` 内每个晚期窗口可进一步依赖任意给定 `eta>0`；
- 不存在一个对所有 `Y0` 通用的固定 `Y`；
- 不允许把 `forall Y0, exists Y, forall y` 降成 `exists` 单点或交换成 `exists Y, forall Y0`。

这给出可迁移的量词范式：**先固定对象和误差指数，再允许尺度见证晚选；不能提前全局化局部见证。**

## 4. 三本费用账

| 账本 | owner | 费用流 | 生命周期终点 |
|---|---|---|---|
| analytic growth | `poleData` / Landau tails | `C_i -> sum_i a_i C_i` | 两侧 tail domination |
| window conversion | `windowHyp_of_rpow` | `abs(C)*delta*log Y <= Y^eta`；在活动 `formB` 中 `C=1` | `WindowHyp` integral bound |
| Landau comparison | `landau_window` | `sigma,k,c,d,e,M,eta`，且 `d<e` | 内部 contradiction |

窗口内只有 `g<=R` 与 `R>=0`，因此使用 `abs(g)+g<=2R`；因子 `2` 属于窗口代数组合。全局增长只在窗口外两尾收费。若后续再次收取这两个量，就是 double charge。

新的审计规则是：费用是否“消失”必须由其消费者终止，而不是因为 theorem 返回类型里没有显式常数。这里 Landau 内部常数在 contradiction 中终止；它们没有流入 `ZeroFree`，但也不能倒推为从未使用。

## 5. 方法发现、失败与修复

### 5.1 方法发现

1. **consumer-backward slicing**：从 `zeroFreeOn_of_core` 中实际出现的 `formB Lambda` 反追，而不是从文件名 `LandauZeroFreeCriterion` 正追。
2. **paired adapter certificate**：`hG` 负责输入函数，`hZ` 负责输出谓词；二者共同保证同对象。
3. **quantifier-preserving logarithmic transport**：`y=exp u` 不只换变量，还要保持 `eta,theta,delta` 和 Jacobian。
4. **unique-nearest cancellation certificate**：先避开有限等距参数，再对唯一主部作 lower bound，避免复主部相消。
5. **strict-base contradiction**：局部 remainder 距离 `e` 必须严格大于主距离 `d`；`d=e` 时指数比较失效。
6. **branch-typed analytic closure**：实极点使用正 residue，非实极点使用 norm lower bound，`Re>=1` 使用独立非消失 supplier。

### 5.2 最小失败与修复顺序

| 失败 | 为什么失败 | 修复 |
|---|---|---|
| import 视为活动边 | import 不证明 proof body 使用 | 检查 theorem body 的直接调用 |
| 同类型视为同对象 | 任意 `CharFamily` 没有 `hG/hZ` | 保留 `level_family` 成对适配器 |
| 单点视为窗口 | kernel integral 需要完整区间 | 保留 `forall y in Icc` |
| 多最近极点一起估计 | complex principal parts 可相消 | 先构造 unique-nearest certificate |
| `g<=R` 推出 `abs(g)<=R` | 逻辑上错误 | 使用 `abs(g)+g<=2R` |
| 合并三类常数 | owner 与依赖顺序不同 | 分账并记录终止消费者 |
| source PASS 推出 compiled PASS | 本地 I1 `.olean` 缺失，索引未绑定 release key | compiled/axiom 列保持 OPEN |
| `formB` 视为 `VWin` 构造 | 输出与消费者对象不同 | 在 `ZeroFreeOn` 终止本切片，另建 VWin bridge |

由此形成的修复范式是：

```text
active consumer
 -> direct proof-body edge
 -> paired object adapters
 -> quantifier-preserving transport
 -> charge owners
 -> cancellation certificate
 -> only then compiled/axiom/artifact join.
```

## 6. 五类证据边

| 证据层 | 状态 | 含义 |
|---|---|---|
| source | CLOSED_PINNED | 11 个固定源码文件、提交和 SHA-256；直接 proof-body anchors |
| semantic | CLOSED_LOCAL_SLICE | 每条边的输入、输出、角色和禁止替换已记录 |
| object/quantifier/charge | CLOSED_LOCAL_SLICE | 一个对象键、外层前缀、三本费用账 |
| compiled | `OPEN_NO_RELEASE_BOUND_LOCAL_OLEAN` | graph index 仅给 `formB` membership；未绑定 canonical release，本地 I1 `.olean` 缺失 |
| axiom/artifact/terminal | OPEN | 无逐节点 exact axiom set/object hash；无 I1 到 `VWin` 的同对象终端桥 |

checker 的 `PASS` 只表示这五层状态被诚实地复现，尤其包括 OPEN 列；不表示数学证明或 RH 已完成。

## 7. 剩余开放项

1. 为 11 个节点恢复同一 toolchain/release 下的 `.olean` 或 proof-object hash；
2. 导出精确 compiled parent edges，核对本审计的 10 条 source direct edges；
3. 逐节点导出 exact axiom set，并与 canonical export key 连接；
4. 找到 `ZeroFreeOn` 在最终活动路线中的直接消费者，或明确证明它不是 `VWin` 路线的 supplier；
5. 若存在到 `VWinAt` 的桥，必须给出同一 `Lambda/psi` 对象运输、外层量词和 tail/window 费用只收一次的证书；
6. 完成后仍只能更新 I1 阶段六轴状态，不能从单个切片推出 18 阶段完成。

结构化账本：`computations/rh_r0_i1_active_dependency_increment.json`。
低内存检查器：`computations/rh_r0_i1_active_dependency_increment_audit.py`。
