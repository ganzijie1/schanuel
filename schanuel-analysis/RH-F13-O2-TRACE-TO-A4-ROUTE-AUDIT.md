# F13 O2：trace cluster 到 A4 `vwin_of_row` 的定点路线审计

## 结论

在本轮固定的六个直接源文件和 A4 机器切片内，trace cluster 与 A4 `vwin_of_row` 是两条不同的直接路线，没有记录连接二者的 declaration adapter。

这不是“类型不同所以逻辑不可能”，也不是全库 absence 结论。精确结论是：

1. `GlobalTheory.Top.link_alt` 与 `link_alt_alt_bis` 都只供应 family-level `LinkS Fm 3`；
2. `LinkS` 仅与 `GlobalTheoremInputs` 的第二字段兼容，不能单独构造整个 bundle；
3. 完整 `GlobalTheoremInputs` 经 `LinkGLOBAL` 产生 eventual `ChainTied`；
4. A4 的 `vwin_of_row` 实际 body 从 `Row0b IsRecT` 调用 `automorphic_window_of_inputs`，后者走 literal automorphy/window 路线；
5. 固定文件中没有 `ChainTied -> Row0b IsRecT`、`ChainTied -> automorphic-window inputs` 或 `ChainTied -> VWin` adapter。

因此 F13 O2 保持为精确 terminal omission，不能把 trace cluster 计入 A4 活动证明信用。

## 固定证据集

- `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LinkAlt.lean`
- `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkAltAltBis.lean`
- `Formalism/SharpRestriction/GlobalTheoremInputs.lean`
- `Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean`
- `.../DenseThresholdCases/TopMainZj.lean`
- `.../DenseThresholdCases/VwinOfRow.lean`
- `rh-active-consumer-slice-a4.json`

本轮不扫描其他目录，也不从固定文件中的文本 absence 外推全库 absence。

## 实际 declaration 边

### Trace 侧

`GlobalTheory.Top.link_alt` 的输出类型是：

```text
Closed (D3 3 A) (fun Fm _ => TuSize Fm -> LinkS Fm 3)
```

proof body 构造 `sRes` 与 `ssel`，调用
`Formalism.L2.SG.ThmSOwn.theoremS_transport_link_zero (C0 := 3)`，最后 `exact lS`。

`link_alt_alt_bis` 具有相同输出类型。它 import `LinkAlt.lean`，但 proof body 重新构造 `sRes/ssel`、重新调用 `theoremS_transport_link_zero` 并 `exact lS`；没有调用 `GlobalTheory.Top.link_alt`。所以二者是平行 provider，不是串联边。

`GlobalTheoremInputs Fm Cabs CH 3` 定义为：

```text
LinkG Fm ∧ LinkS Fm 3 ∧ LinkIRR Fm ∧ LinkDIV Fm Cabs CH ∧ LinkMu Fm
```

故 `link_alt` 的结论只匹配第二字段。这里存在 `field_compatible_only`，不存在由 `link_alt` 单独构造完整 bundle 的 declaration edge。首个 omission M1 是其余四字段及共同量词/阈值的 bundle constructor。

`LinkGLOBAL` 的实际类型边是：

```text
ChosenE Fm 3 CH
  -> GlobalTheoremInputs Fm Cabs CH 3
  -> exists K cHH eK CL x0,
       forall x>=x0, x in Fm.Win -> ChainTied Fm eD eL K cHH eK CL x
```

`ChainTied` 的 object key 包含同一 `Fm : FamP eps`、`x`、`i0 : Fm.Ix x`、L-chain 数据 `Dd`、常数、字符与窗口集合，并输出 `TiePts/TieGlobal/TieLocal/TieArith` 及 L-chain bounds。

### A4 侧

`UpperTheory.One.vwin_of_row` 的精确边是：

```text
h : UpperTheory.GalStar.Row0b
      (fun h rc => UpperTheory.Zero.LLC.IsRecT h rc)
  -> UpperTheory.Top.VWin
```

它的完整 body 只调用：

```text
UpperTheory.One.Join.automorphic_window_of_inputs
  (OpenImageCondition.mk h)
  UpperTheory.BaseChangeIdentities.baseChangeN
  h
```

`automorphic_window_of_inputs` 再调用 `v_window_of_depth_zero_residual_bc_cm`，组装 literature local inputs、automorphic inputs、Galois cohomology 与 CM inputs。A4 机器切片记录的也是这条 `vwin_of_row -> automorphic_window_of_inputs -> literal automorphy -> counts/VWin` 路线。

## Object-key 对照

| 路线 | object key | 输出 | 当前连接状态 |
|---|---|---|---|
| `link_alt` | `(A,Fm,D3 3 A,TuSize,C0=3)` | `Closed ... LinkS Fm 3` | 只兼容 bundle 的 `LinkS` 字段 |
| `GlobalTheoremInputs` | `(eps,Fm,Cabs,CH,C0=3)` | 五字段 conjunction | 到 `LinkGLOBAL` 为实际定义前提 |
| `ChainTied` | `(eps,Fm,x,i0,Dd,C,Xpp,ell,... )` | L-chain/tie existential package | 无到 A4 的记录 adapter |
| `vwin_of_row` | `Row0b(fun h rc => IsRecT h rc)` | `UpperTheory.Top.VWin` | 实际调用 automorphic-window route |
| `automorphic_window_of_inputs` | `(OpenImageCondition,BaseChangeIsobaricN,RowT)` | `UpperTheory.Top.VWin` | 实际调用 literal-automorphy window |

对象键不同本身只触发“需要 adapter”，不构成不可能性证明。M2 的精确内容是当前没有声明把 `ChainTied/FamP/D7` package 转换成 `Row0b IsRecT` 或 `automorphic_window_of_inputs` 的三个输入。

## O2 判定

```text
link_alt / link_alt_alt_bis
  -> LinkS Fm 3
  -- field only --> GlobalTheoremInputs
  -> LinkGLOBAL
  -> eventual ChainTied
  -X-> Row0b IsRecT / automorphic_window_of_inputs / VWin

Row0b IsRecT
  -> vwin_of_row
  -> automorphic_window_of_inputs
  -> VWin
```

判定为 `distinct_direct_routes_no_recorded_adapter`。若以后发现 adapter，必须至少展示：源 `Fm/D7/ChainTied` 对象、目标 `Row0b/RowT` 对象、量词顺序、常数归属，以及实际被 `vwin_of_row` 或其 supplier 调用的 occurrence。在此之前 O2 不关闭。
