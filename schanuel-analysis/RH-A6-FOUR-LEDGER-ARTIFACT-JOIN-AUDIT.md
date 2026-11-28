# A6 FourLedgerArtifactJoinAudit：R0--R4 同工件连接审计

日期：2026-11-26

## 0. 结论

本次从 R0--R4 选取 10 个承重节点，对以下四本账逐节点连接：

```text
source ledger   : FQN、module、path、line、source file hash
compiled ledger : node id、kind、module id、module name、index artifact key
axiom ledger    : exact axiom set、axiom artifact key
semantic ledger : semantic row id、实际供应/消费角色、证据级别

join key        : source commit、Lean、Mathlib、export/index/object hashes
```

保守结果是：

```text
selected nodes                         10
source rows verified                   10
compiled node memberships verified     10
semantic rows verified                 10
exact per-node axiom sets               1
missing exact per-node axiom sets       9
missing compiled object hashes         10
compiled index keys unbound to V1      10
fully joined rows                       0
completion claim                    false
```

因此 A6 检查器通过，但通过的含义是：**所有缺列和工件键不一致都被正确保留为 `OPEN`**。它不是 R0--R4 已完成 compiled/axiom/semantic 全连接的声明。

## 1. 连接规则

### 1.1 Canonical release key

V1 证据包给出的 canonical release key 是：

```text
source commit  7cbf7a0c32fca1badf05931879a37c3f8a2b03b4
Lean           v4.33.1
Mathlib        0df444a360eaa60ab8c11dca51a86af692955474
export SHA256  9146dfb4148e24d2252e04c50742f3e49dd126dfcc5006d10bf5f873ddf796ad
```

source、axiom 和 semantic 证据只有明确绑定到这一 key 才允许互相连接。

### 1.2 Compiled index key

本地只读 compiled indexes 的 key 是：

```text
release tag          dependency-graph-1
graph-nodes SHA256   be24f4a4e3ad3816c6c78db82ec2fcb5aafe2208e56cf633a84f10c08f03b527
graph-modules SHA256 f978ae3b13294fba15d9e31d6486674d00aa0cf9adb3df9da1c804870b02e288
source commit        UNRECORDED in local index metadata
export SHA256        UNRECORDED in local index metadata
```

这些索引足以证明某 FQN 作为某 module 的 compiled node 成员存在，不能证明：

- 它属于 canonical V1 export artifact；
- 它的精确 proof-term parent/child edges；
- 它的单节点 `.olean` 或 proof-object hash；
- 它的 exact axiom closure。

节点名、module 名和 release 叙述相符仍不足以跨 artifact key 连接。A6 禁止用“很可能是同一发布”补证。

### 1.3 禁止规则

1. 不以同名 theorem 替代缺失节点；
2. 不借用其他 commit、toolchain、Mathlib revision 或 export 的列；
3. 不把 import/module membership 当 proof-term dependency closure；
4. 不把五个最终 exports 的共同公理集下推给中间节点；
5. 不把 source file hash 当 `.olean`、node 或 export hash；
6. 任一列缺失或 artifact key 不同，整行保持 `OPEN`。

## 2. 选点依据

所选节点覆盖每个 reconciliation checkpoint 的主干角色：

```text
R0  formB
    full-window FormB -> one-sided Landau zero-free supplier

R1  countI + sumIn + sumOut
    branch Count packages -> inside/outside aggregate bounds

R2  pointHV_of_counts + vwin_of_counts
    Count/Sum packages -> PointHV/JointWin -> VWin

R3  every_character_of_literature_of_vWin
    every_character_of_green_v_win
    VWin + published/geometric/linked packages -> EveryCharacter

R4  rh_of_every + riemannHypothesis
    EveryCharacter -> Mathlib RiemannHypothesis -> exported theorem
```

这是代表性承重切片，不是 R0--R4 全部 transitive node census。缺失 edge table 也不允许声称这 10 个节点构成最小 compiled slice。

## 3. 逐节点 join 表

表中 `C` 表示列内证据已核验，`O` 表示该列或跨列连接保持开放。

| ID | Source FQN / file hash | Compiled node | Axiom set | Semantic row | Join |
|---|---|---|---|---|---|
| R0-formB | `UpperTheory.Comparison₂.formB`; `5d082a...ab86c` | node `1477709`, module `21465`；membership C，artifact binding O | O | `SEM-R0-LANDAU-FORMB` C | OPEN |
| R1-countI | `UpperTheory.V.U3.countI`; `0fa0cd...159d` | node `598495`, module `156991`；membership C，artifact binding O | O | `SEM-R1-I4-COUNTI` C | OPEN |
| R1-sumIn | `UpperTheory.V.HV.sumIn`; `73629e...e4aa` | node `601952`, module `156097`；membership C，artifact binding O | O | `SEM-R1-SUMIN` C | OPEN |
| R1-sumOut | `UpperTheory.V.HV.sumOut`; `2c0ae2...7c3b` | node `601955`, module `156099`；membership C，artifact binding O | O | `SEM-R1-SUMOUT` C | OPEN |
| R2-pointHV | `UpperTheory.V.HV.pointHV_of_counts`; `51e41f...a41f` | node `601949`, module `156114`；membership C，artifact binding O | O | `SEM-R2-POINTHV` C | OPEN |
| R2-vwin | `UpperTheory.V.HV.vwin_of_counts`; `51e41f...a41f` | node `600195`, module `156114`；membership C，artifact binding O | O | `SEM-R2-VWIN` C | OPEN |
| R3-literature-every | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin`; `b5c66d...5b7d` | node `489608`, module `162303`；membership C，artifact binding O | O | `SEM-R3-LITERATURE-VWIN` C | OPEN |
| R3-green-every | `UpperTheory.Top.every_character_of_green_v_win`; `833607...03ff` | node `932303`, module `158354`；membership C，artifact binding O | O | `SEM-R3-GREEN-VWIN` C | OPEN |
| R4-rh-of-every | `Formalism.VW.rh_of_every`; `69f3b6...341d` | node `1478236`, module `24799`；membership C，artifact binding O | O；禁止借最终 export 公理 | `SEM-R4-RH-OF-EVERY` C | OPEN |
| R4-riemannHypothesis | `riemannHypothesis`; `79950d...b5b` | node `0`, module `186199`；membership C，artifact binding O | `[propext, Classical.choice, Quot.sound]` C | `SEM-R4-EXPORTED-RH` C | OPEN |

即使最后一行的 source、axiom、semantic 三列属于 canonical V1 key，也仍因 compiled index key 未绑定、单节点 object hash 缺失而保持 `OPEN`。

## 4. Semantic rows 的实际内容

### R0

`formB` 的 source body 调用 `level_family`，把乘法完整窗口运输到 `zeroFree_of_rpow_window`。它是 zero-free supplier，不是 `VWin` 的构造。因此 semantic row 不允许仅写“Landau theorem”，而要记录实际消费者和对象转换。

### R1

`countI` 从 `CorGK` 构造 pre-host 的指数与两辅助素数；`sumIn` 汇集 `CountII/V/Vs/IV`；`sumOut` 汇集 `CountI/Z/II/III` 并保留两素数见证。三个节点共同代表 branch results 进入 Count/Sum 层，但 node membership 不能证明它们在最终 proof term 中的精确父子边。

### R2

`pointHV_of_counts` 的 body 明确调用 `sumIn` 和 `sumOut`；`vwin_of_counts` 把 count 路线构成的 `JointWin 401` 与 `ThmBcFree` 合成 `VWin`。这是 source-level active consumer evidence，尚不是 compiled edge traversal。

### R3

literature bridge 接受 `OpenLiteratureStatements` 与 `VWin`，组合 theta/local matching、covolume 和 LLC 后返回 `EveryCharacter`；Green bridge 接受 `Green`、`VWin` 与非空 linked `HypsAlt`，先得到 `ZeroFreeAll`，再做 imprimitive reduction。semantic row 记录实际 body 角色，但不把深层 published fields 标为内部闭合。

### R4

`rh_of_every` 将 `EveryCharacter` 特化到模 1 Dirichlet character，再运输到 Mathlib `RiemannHypothesis`。`riemannHypothesis` 是 `Main.lean` 中以 `rhOfAll` 为 body 的最终 export。只有后者有记录在 canonical export 上的 exact axiom set；该集合不能反向借给 `rh_of_every`。

## 5. Missing 与 mismatched columns

### 5.1 全 10 行共有

| 列 | 状态 | 原因 |
|---|---|---|
| source FQN/path/line/file hash | CLOSED | 当前文件与固定 commit 相符，hash 和声明位置可复现 |
| compiled node membership | CLOSED-IN-INDEX | node id、kind、module id/name 与 source FQN 对齐 |
| compiled artifact-key join | OPEN | 本地 index metadata 未记录 source commit/export hash |
| compiled object hash | OPEN | 没有单节点 `.olean`/proof-object hash |
| semantic row | CLOSED-SOURCE | 由同 source artifact 的 body/consumer 审计生成 |
| exact compiled dependency slice | OPEN | 128.6MB edge table 不在本地证据包 |

### 5.2 9 个中间节点

exact axiom set 缺失。最终 exports 的公理结果不能按名字、调用关系或“应当更小”推给中间节点，因此 R0、R1、R2、R3 和 `rh_of_every` 全部保持 `OPEN_NO_EXACT_NODE_AXIOM_SET`。

### 5.3 最终 export

`riemannHypothesis` 的 exact axiom set 与 canonical export key 已记录；但 graph-node index 没有本地 crosswalk 绑定到该 export，且没有 node/object hash，所以四账仍未全 join。

### 5.4 没有发现的 mismatch

在选定切片内，没有发现 FQN、compiled module name、source module name或 source file hash 的实际冲突。当前失败类型是 **missing/unbound evidence**，不是已证实的跨版本内容冲突。

## 6. 机器可读产物

- 表：[rh_four_ledger_artifact_join_a6.json](E:\schanuel\schanuel-analysis\computations\rh_four_ledger_artifact_join_a6.json)
- 检查器：[rh_four_ledger_artifact_join_audit.py](E:\schanuel\schanuel-analysis\computations\rh_four_ledger_artifact_join_audit.py)

检查器以流式方式读取 gzip index，不展开 15MB node index；它验证：

1. source commit、Lean toolchain、Mathlib revision；
2. 三个 compiled index 文件的 SHA-256；
3. 选中 source 文件未偏离 `HEAD`、文件 hash 与声明行；
4. compiled node id/FQN/kind/module id/module name；
5. semantic row 与 source canonical key；
6. final export 的 exact axiom set；
7. 所有缺失列都保持 `OPEN`，`completion_claim=false`。

运行：

```text
python computations/rh_four_ledger_artifact_join_audit.py
```

## 7. A6 退出条件

A6 只有在以下证据出现后才能把某行升级为 `CLOSED`：

1. dependency-graph/index 发布提供签名或 manifest，将 node/module indexes 明确绑定到 canonical source commit、Lean、Mathlib 与 export hash；
2. 该节点存在可复现的 compiled object/proof-term hash；
3. exact per-node axiom closure 在同一 artifact 上输出；
4. semantic row 仍与该 exact FQN、normalized type 和 active consumer 相符；
5. 如需声称最小或传递 dependency slice，补齐同 artifact 的 edge table并执行真实 backward traversal。

在此之前，compiled membership 可以作为定位证据，不能作为四账 join 完成证书。
