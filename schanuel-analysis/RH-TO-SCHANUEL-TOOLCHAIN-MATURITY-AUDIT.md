# RH 方法论工具链到 Schanuel 攻坚的成熟度审计

日期：2026-11-26

## 0. 判定对象

本文判定的不是“RH 结论是否成立”，也不是文档、引理或 checker 的数量，而是从 RH
证明过程提炼出的工具链是否已经成熟到可以承担 Schanuel 主证明。局部实验可以继续；只有
下列九门在**同一条拟迁移承重脊柱**上全部 `CLOSED`，才允许把工作状态从迁移压力测试改为
Schanuel 主攻。

状态只有三种：

- `CLOSED`：已有满足退出条件的、可定位且可复查的证书；
- `OPEN`：存在可行方向，但承重证书缺失或尚未绑定到同一活动 consumer；
- `NO_GO`：某个明确限定的候选路线已被反例、秩/扭结/度量不变量或量词矛盾排除。

`NO_GO` 只排除它标注的路线，不能外推为整个门不可能闭合。九门成熟度不使用主观百分比。

## 1. 九个机器门

<!-- MATURITY-GATE-TABLE-BEGIN -->
| gate_id | 成熟度门 | 当前状态 | CLOSED 的最低退出条件 | 当前证据与首个缺口 |
|---|---|---|---|---|
| G1 | 对象同一性 | OPEN | 每条承重边给出正规化对象键，以及 equality、based isometry 或带显式成本的 controlled transport；格、基、过滤、度量、原始类和 terminal consumer 同时保持 | `RH-TOP-CHAIN-OBJECT-KEY-AUDIT-BATCH1.md` 已把 R2--R4 分解到 E01--E11，但 E03 `Row -> VWin` 仍开放；`T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md` 只闭合有限 raw packet 的 index-3 isogeny，未闭合 all-window weighted object |
| G2 | 外层量词闭合 | OPEN | 每个 supplier 与 consumer 的 binder 顺序逐字对齐；所有交换都由有限化或独立 uniform bound 构造共同见证；阈值依赖有机器 ledger | `RH-A2-OUTER-QUANTIFIER-PREFIX-AUDIT.md` 已证明固定 character 后的有限 component 重排，也精确排除 `forall character, exists C` 到 `exists C, forall character`；hidden cover/component 与全局前缀仍开放 |
| G3 | 常数与费用所有权 | OPEN | 每项损失有唯一 typed origin、唯一 owner、同对象 active consumer；exact identity 记零成本；跨层 determinant/energy/denominator 只收费一次 | `RH-A3-GLOBAL-CHARGE-OWNER-AUDIT.md` 的 24 行中仍有 18 行开放、17 行 orphan/terminal omission；只有辅助双素数费用局部接到活动 frontier，全球 owner 未闭合 |
| G4 | 局部到整体拼接 | OPEN | 局部 supplier 通过交换图进入同一全局对象、同一活动 consumer；cover/tower/branch 的兼容、下降、终端估计和失败回路完整 | `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` 的端到端 `LG` 仍为 open；`RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md` 显示实际 L3 row 没有额外乘子，但六字段 `ChainCompositionCertificate` 全缺 |
| G5 | 正定度量与加权比较 | OPEN | 在实际饱和商及实际基上给出正定 Gram；有限指数与无穷处 Gram 用同一基变换；weighted terminal estimate 与 metrized endpoint bridge 实例化同一对象 | `T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md` 给出两个不同的精确 Gram，并证明 Smith/秩不能恢复度量；all-parity T2 moving frame 尚未产生实际 stabilized source 上的正定矩阵 |
| G6 | 有限化与稳定端点 | OPEN | 对每个允许的外参构造有限、forward-closed、相邻兼容的 based endpoint；饱和 H0、primitive constant、small-value halo、有限处 owner 同时闭合 | `CRC1-FINITE-FORWARD-CLOSURE-THEOREM.md` 已闭合 bounded finite-support complex 的有限 forward closure；`CRC1-ROY-HALO-ABSORPTION.md` 与评价下降账本又闭合解析吸收、raw node/box 支撑和 `B_raw=o(N^u)`，但实际增广 endpoint 的 `H_change=o(N^u)` 仍缺，因此 `SATURATED-H0`、`PRIMITIVE-CONSTANT`、`ROY-HALO`、`ADJACENT-BULK`、`FINITE-OWNER` 仍开放 |
| G7 | Lean/计算证书链 | OPEN | 每个承重桥有 source、compiled proof-term、axiom、semantic fidelity 和 exact computation 的同 artifact join；外部输入和版本 hash 锁定；本机复现边界明确 | `RH-LEAN-FULL-AUDIT.md` 与 `RH-METHODOLOGY-COMPLETION-CONTRACT.md` 区分 kernel/compiled/semantic/axiom；当前 18 包均未六门全闭合，不能用 `no sorry` 或有限 checker 代替语义链 |
| G8 | 回归覆盖 | OPEN | 有版本化 manifest 枚举九门全部承重证书和负证书；干净环境重跑；失败会降低对应 gate；结构 checker 与数学/语义 checker 分账 | `RH-METHODOLOGY-FULL-INVENTORY.md` 登记 29 个基础检查器，但明确记载未在该轮全部重跑；本轮定向回归中 `rh_global_charge_owner_audit.py` 因 III2 证据哈希漂移失败，进一步确认尚无覆盖九门和全部 active edges 的统一回归 manifest |
| G9 | no-go 与失败边界 | CLOSED | 每条被否决路线记录精确假设、最小反例/不变量、适用范围、不得外推项和仍可行 fallback；新路线必须先查重 | `RH-END-TO-END-FAILURE-DAG-AUDIT-A8.md` 已区分 excluded/fallback/open 并禁止循环信用；量词倒置、Smith 推度量、固定 raw packet 外推 all-window、`C=0` direct-summand 等捷径已有作用域明确的负证书 |
<!-- MATURITY-GATE-TABLE-END -->

## 2. 当前进入判定

机器判定为：

```text
SCHANUEL_MAIN_ATTACK_READINESS = NOT_READY
```

理由不是“材料不够多”，而是合取条件失败：G1--G8 至少各有一个承重出口证书缺失。
G9 的失败记录纪律已经可用，它能阻止重复走已排除路线，但不能替代任何正向 supplier。
因此当前允许继续做 Schanuel 压力测试、有限模型和桥接实验；不得把它们写成工具链已经足以
导出 Schanuel 证明。

最短成熟路径不是继续增加结论清单，而是围绕同一个
`WeightedTerminalActualQuotientBridge` / `CommonRoyCertificate` 对象依次闭合：

```text
有限 forward endpoint
  -> saturated H0 + primitive constant
  -> actual positive weighted Gram
  -> outer quantifiers + Roy-small halo
  -> unique finite/infinite charge owner
  -> local-to-global terminal consumer
  -> source/compiled/semantic/axiom join
  -> versioned regression manifest.
```

任何一步更换对象、基、度量、参数前缀或 consumer，都必须退回对应 gate 重新验收。

## 3. 已登记的精确 NO_GO

1. **量词倒置**：无有限 character provider 或独立 uniform bound 时，
   `forall character, exists C` 不得升级为 `exists C, forall character`。
2. **Smith/秩推出度量**：固定同一整数矩阵和 Smith 数据，把 source metric 从 `I` 改为
   `2I` 会把 leverage 加倍；因此有限处数据不决定正定 Gram。
3. **有限 raw packet 外推 all-window**：`q=2,A=1,B=1,L=2,K=3` 的 index-3 isogeny
   不给出 all-parity T2 moving frame 到实际 T4 stabilized endpoint 的同对象桥。
4. **零扩张块直接分裂**：现有 reduced direct-summand 的自由秩和 2-primary torsion 与 actual
   quotient 不符；不能把 `C=0` 原型升级为任意窗口实现。
5. **局部零乘子外推全塔无损**：F14 的 actual row 没有额外 L3 求和，但它也没有提供跨
   cover determinant line、joint energy、`m(X)` 或 terminal charge owner。

这些是路线级 `NO_GO`，不是 G1--G8 永久不可能闭合的宣告。

## 4. 机器证书边界

`computations/rh_to_schanuel_toolchain_maturity.json` 保存九门状态、退出条件、证据路径、
首个 blocker 和 NO_GO 记录。`computations/rh_to_schanuel_toolchain_maturity_audit.py`
检查：

- 九门齐全且状态词合法；
- 文档表与 JSON 一致；
- 每个 `OPEN` 都有 blocker，每个 `CLOSED` 都有退出证书；
- 所有证据文件和 checker 路径存在；
- readiness 严格等价于九门全 `CLOSED`；
- 当前不得出现 RH 或 Schanuel 完成声明。

该检查器验证的是成熟度账本的一致性，不验证任何猜想的数学真伪。

本轮定向重跑中，新成熟度检查器以及对象键、量词、横向缺口、F14 terminal omission、
T2--T4 same-object、有限 forward closure、完成契约和 failure DAG 检查均通过；
`rh_global_charge_owner_audit.py` 因其锁定的
`RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md` 哈希已变化而停止。这登记为 G8 的
版本一致性缺口，不把哈希失败解释为数学反例，也不擅自重写已有证据文件或旧哈希。
