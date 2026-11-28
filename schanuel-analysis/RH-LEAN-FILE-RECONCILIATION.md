# RH Lean file reconciliation

This manifest records file-level evidence for the active `toHypothesesX.weil` frontier. It prevents
line-count duplication when a dependency was already audited through the Siegel--Weil route.

Status:

- `R`: reused; an earlier ledger section explicitly accounts for this implementation.
- `N`: confirmed new on the current route and added to the unique subtotal.
- `P`: fully read and placeholder-scanned, but uniqueness against older role-based batches is pending.

All paths are relative to `anthropic-rh-grh/lean-source/src`. Line counts are nonempty lines.

| Status | Lines | SHA-256 | Path |
|---|---:|---|---|
| P | 55 | b53e7011b9d63c041a72f70e8ac06d6d0c5437dc49e281d4a201d3579be5a7b0 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SmulMemLatO.lean` |
| R | 95 | e564093d79336aad4d9a516819f0468f1e66bcffb4342e7e80e3e94796a5d14c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsOpenNsmulCompletedHomLatticeFiniteAdelic.lean` |
| R | 108 | 79bf43d835f24f05ee4864e29a4882c598ef7770a560a1c691ed973d6eb27f43 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/EventuallyFinEqOne.lean` |
| P | 117 | 415d44b56e94391bc9b56936a1e7bb46fd41e855f13017ac82df0a2d8c3ff5a9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/MemRangeOfOneTmulMem.lean` |
| R | 129 | 8be9ab3264722e640a17f8c1e9effff3d6b0d17f28f0addabd3cd1ccbfbac4db | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIntegralSplitIdempotentOverTwo.lean` |
| P | 134 | fafaa75b4b83f782c40bf40b5f60e6351d48b2286c1cbc9a9a5ffffe96e10844 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ThetaNormSqSumHeisenbergTranslatesDistinctChars.lean` |
| P | 177 | 09e55d325e26280be68bd6b99ed1ea92fa12b5fecee03cc5f28bf6121a231bce | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RealIdemMulOfReal.lean` |
| P | 155 | 91430600742e3de0e874544f38d09e2eb6281db14e958baba29f5d64da94135f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/AddNsmulResidueAssoc.lean` |
| R | 285 | 281c59a84d9d53d87a37a3e513fd443c3867b567968b6528703c635ece98ea62 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SelfDualLatticePairingDual.lean` |
| P | 240 | 74a8529115114c261182bc145c47384d708fc97e29adab3f2747b285ab11f61b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSelfDualCLatFrame.lean` |
| R | 94 | 504818b731b972c364de7f9e990d00c6fb6dcecde0cdd099f09e539d2577d08a | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/StdCharFinitePartRationalEqExpTrace.lean` |
| R | 29 | 7b8aa439141712cfd2358b800bd1b270a38d42472c2f2d9cbe689f05b998c8a6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/AddCharTrivialIntegralFiniteAdeleMul.lean` |
| R | 91 | 5cfcfe3a7ffa3edc78f83720e394066703f185500f6cc98592c2d57fd3d05c97 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsDualFamilySelfDualHermitianSpace.lean` |
| R | 163 | 8b4cd41047cf30247ac05444113a53a23f4bb72417d7fdbabc066135bac23fb8 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RationalHermitianRankOneLatticeSelfDual.lean` |
| R | 132 | 1dce489946916b1f95d8551b4b1a52bfc311a0b9759c3a6d83cf086c96c9b0e9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ScaledMatrixMemRationalLattice.lean` |
| R | 49 | 87c61765839dd9a18861ebd570e48a935972565be3d0c588b19b06fc00e823ad | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/OneEqSumPlaceIdempotentsOverTwoAddTwoMul.lean` |
| N | 31 | 6f9aacc32aeccd39429a82c07026b05f030dd1ccef60873623ab3d6d22515319 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ProdLeftEqMaps.lean` |
| N | 39 | 73db74bd5e3b12cdbe3df7a9bcbb09dbeb0ff1d5bd2202cd09290e9489dd2991 | `Formalism/LocalToGlobal/LatticeGeometry/CmTypeMeetsConjugatePair.lean` |
| R | 20 | bb1294fa8f6f40e7ff0c0d6a11619d2ee1f37db90de5076422c090f0682cdc20 | `Formalism/LocalToGlobal/IndefiniteReal/FinitePlaces/FactPrincipalDatum.lean` |
| R | 374 | ac2f7763a0444f1ab51f89e76b244abbd86aef0a02d59a5dbcf7a20f2351be08 | `Formalism/LocalToGlobal/ProjectiveLattices/HostInt.lean` |
| R | 139 | 0f7fff3d81182a5116df651e88861653458e0a77b2e72815437418941e381205 | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/AdelicCompletionFractionalIdealProperties.lean` |
| R | 95 | b081cbb79e5bbfed5b79ff3d36b56a5ec2f867202dd2644dc31a2de560af89d2 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CocompactTensor.lean` |
| P | 76 | 6a798f821953c4aa9bc662c5fee8ec1b7a69d3a0ae4bac0dcb1439803de6a11b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ContinuousOfHeisenbergLevelAndSmooth.lean` |
| P | 142 | 53319867a10f31060441234a73440530b390e8552fc559119b7146242f71cb57 | `Development/AbelianVarietyTheory/Counterexamples/HeightSurvey/StarPurelyImaginaryEqNeg.lean` |
| P | 153 | e7ee96e46694d554892da8428c5ff8a7c7d0edafcb6afb3da6548f781723b64d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsIsArchimedeanAdeleChartOfRealChart.lean` |
| P | 174 | 74d7401c8060ab04cf86c833177caa6e1b6d036511a62749e47c53e6a142f345 | `Formalism/LocalToGlobal/IndefiniteReal/DatumVec.lean` |
| P | 144 | 685a887f87498b741e5e5ecb03cba79d1ee691d8f453e6ecc3c761fadf18b729 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FinTensMemLatO.lean` |
| P | 285 | fce97501857a1821e4abe0b69f20d2a09fb9e769caac93cdd5eb91e0deac025b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemHermitianStandardLatticeIffPairingIntegral.lean` |
| N | 417 | a54d443d15981f8523b11750a9ea743968949f548322248f9535590ec70b4133 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/LinearIndependentWave.lean` |
| P | 102 | 09fc01904439137e660bcc6e095c52e7169976ef7425a63c1a0a06e38fb417ba | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedWeil.lean` |
| P | 25 | 39c45d26ccca3414585b443a9ba6cc73f0ba9af04cbd05a2f3e5793220f92f6f | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedWeilUnr.lean` |
| P | 43 | 352c071db4ad26e60d23cc1c79dae8f254eb91c9b0ae3963506910f767b7af9b | `Development/AbelianVarietyTheory/Counterexamples/HeightSurvey/SymplHAddRight.lean` |
| P | 69 | ff694ab70110f7a70b1199ef56dd6bd574b39529d31d310a2a86637118c52972 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsResolution.lean` |
| P | 68 | 649c07dacab085cc6c71be7ce1e969a8a81929c70303ccb413bc59421114f36c | `Formalism/LocalToGlobal/HeckeThetaElements/IsHeckeElt.lean` |
| P | 102 | db04e0ea1f43b0456c48086e76d45d835b103046a417715f1c3e7e8d7cffae1e | `Development/AbelianVarietyTheory/BlockTheory/HeightDefect/ShiftMapsUpDown.lean` |
| P | 171 | fbb93ba8cbd375be97d734f4ae7e80ab256186eec7cb76a2c04b349d21f14f69 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsTopologicalRingAE.lean` |
| P | 205 | 58ddd0143c3b7c95de6e65131d794eb61f71334423fa9865a13d6732c5e2c997 | `Formalism/LocalToGlobal/BesselHermitianTheta/LemmasWeil.lean` |
| P | 28 | c5090a6fdac16f2b56d3b6ecde76e5e345d4c9b98c868ad9a338a3c0837fadda | `Formalism/LocalToGlobal/BesselHermitianTheta/AllTied.lean` |
| P | 54 | f1d1a0fd5d10e97a45248b41132895a41531947cc4d4d6be6d11aaaea1e7ac68 | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedKfin.lean` |
| P | 37 | b48fa4371f5643897b0e33b77bb415935f14fa0bff75934a39231b1755117674 | `Formalism/LocalToGlobal/BesselHermitianTheta/LemmasSign.lean` |
| P | 180 | b0c5f59185682acf503651b9971b762a13be0e734188e6bd217904d3358907a9 | `Development/AbelianVarietyTheory/BlockTheory/HeightDefect/FockOrthogonalDecomposition.lean` |
| P | 97 | fb7a4e133eda76e2041db9624018a3445bed7fbc5cfe3761518831d524e85ff9 | `Formalism/LocalToGlobal/BesselHermitianTheta/LemmasChr.lean` |
| P | 441 | 83a6f5d8e00da681a0b95c477b81b22d8352cd4baa1735b4734e9264f8dbd240 | `Formalism/SharpRestriction/Divisibility/InnerProductFormulaField.lean` |
| R | 166 | 3b1788e1d6656e42e3c9bc92bc20c71fd6963e08bf16e430af92cc4b860234ad | `Formalism/SharpRestriction/ParamsHeightRankConstant.lean` |
| R | 197 | 4cc970fd1dedef23ec7ef4ca770418895fcde84e8a8964b60cb7870101cd6e7b | `Formalism/LocalRingCardinality/DataKap.lean` |
| R | 184 | 5f0596a82254b376eeb2682a758c6de9a16a9d1619cda57a84f9dca6df8643c1 | `Formalism/LocalRingCardinality/DataParams₂.lean` |
| R | 266 | ae37b35a447b62d96ab41a4ce243cddc55411342eb129b85507e924ddacf4069 | `Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean` |
| R | 296 | 3c5b0467e9933faaed710717fcc6cecd11396b056ef67c91b106a9f9afdf74df | `Formalism/SharpRestriction/CuspSpanNormBounds/CayleySignature.lean` |
| R | 357 | cbc7c9f6a666a0ba1e169e36228d6f6760b86ca82d6e397fcde555b026fd72eb | `Formalism/LocalRingCardinality/DataDIV.lean` |
| P | 462 | 86d974eb4b96cd159e23390c3b3c806494186d8371c792c7cf321f91b51ffd53 | `Formalism/SharpRestriction/Divisibility/SchurIrreducible.lean` |
| R | 553 | 675977022536c5476d0254fc7fb26dec69fed7894b72e45e65432f933b6c61bd | `Formalism/LocalRingCardinality/DataTheta.lean` |
| R | 132 | 1d31506659324c8ff46b44889777cc07ef6bf043cccc1b44d761aea56dbd13d2 | `Formalism/FormalDegreeBessel/StatementG.lean` |
| R | 463 | b765c6d743a40d7d4d8d5da9d61d146528e36ceb079e2282ba06caad13009489 | `Formalism/SatakeDualWeyl/Statement.lean` |
| P | 437 | d5f9ecb2f006a330f001381a633180e2ba9d5c39cd481befc024efd366fe5b5e | `Formalism/SharpRestriction/Divisibility/ZetaProductPairs.lean` |
| P | 77 | 5d3ce5a9bba75bd9e94fd7e5258272b0d6390f79b1c586c671ac863b40419d5a | `Formalism/DoubleCosetMeasures/StatementV.lean` |
| P | 58 | 1f298bc7a80832010ac750c6d288cf0405eab393fa3bb3c18334ccf6d9ae6a73 | `Formalism/DoubleCosetMeasures/StatementZ.lean` |
| P | 289 | bb1ef466716b9338cccd2ebd051afd54ccc450b335378b8d268ef87931e0528c | `Formalism/DoubleCosetMeasures/Statement.lean` |
| P | 472 | 192e27cd382a3c0509fae82decfced56d35a13aa3b573f09aa1f819ce88ccc38 | `Formalism/SharpRestriction/GlobalSchurBounds/ProductFirstZerothParts.lean` |
| P | 1640 | 87bdf222ee4991980cd7d72539d41a9f6bce7e9c5e1ddfb1cf9d836aed83ffe1 | `Formalism/SharpRestriction/Divisibility/PrimeDegreeVariant.lean` |
| P | 334 | 81c6b385401c6e35e9f2f48f997296210c35f2bcb257c34383d864eead5b4db2 | `Formalism/SharpRestriction/LevelLetterCocycles/ArithmeticCylinders.lean` |
| P | 80 | 81ee8ca9941c434feb48c29634ee1b07d3f236590f96bdb92f49b2a6c33bebe8 | `Formalism/CyclotomicNorms/NonsquarefreeBounds/NonsquarefreeMonicBoundHolds.lean` |
| P | 675 | c0363102d73fae13fdc5bdcaea060ffdb40ae71b4ba31eb0bf2b4a27966898cf | `Formalism/SharpRestriction/LevelLetterCocycles/QuotientHomNonvanishingBound.lean` |
| P | 9 | 5ebb56cefdd94f8580f207cd090ab8c7791bd0d5282bc6f2f64bc04154f572f4 | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedMY.lean` |
| P | 10 | db708ebe8dd569c1753a5b69e4a4d172234ebd5951a998ef649bbbe8cef57dd6 | `Formalism/LocalToGlobal/BesselHermitianTheta/Joints.lean` |
| P | 43 | b0ecfd6b2d613f9586dd114230c97742de45d00e61e43c0e05624eae9e89a809 | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedType.lean` |
| P | 51 | dcc7a65d5b779b7b5a3d66877e3837f6a74511a58c9b9dfea901f965b8008704 | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedLocW.lean` |
| P | 54 | 3721ac30c2f2f7e77fa776a8b243a2a34a334b651e7dbdd1f9cb44be97fcd1fc | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedDef.lean` |
| P | 60 | 70a2683bfacd10f6ad42a605b9c1b0821e9165750c8ecf1bd03df41e196e7965 | `Formalism/LocalToGlobal/BesselHermitianTheta/MinfDensity.lean` |
| P | 62 | 27369f7b340935316d9798bbff3d0747489bac8d6c8970f6425ab542b57cd67f | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedBessel.lean` |
| P | 64 | 8b4453a1f642d7fb666b41c797361ef8afd0e731c3c6578b3d8e93390dee022a | `Formalism/LocalToGlobal/BesselHermitianTheta/IsAutFunDef.lean` |
| P | 97 | 7456fe9516b65652824b0ddd670bb87039d9dbf5645a7893d1cb7c3373a42e5a | `Formalism/LocalToGlobal/BesselHermitianTheta/Lemmas.lean` |
| P | 15 | 112341dd040edd54b9ebb1fb7bac3831ddeee2497c05d0d16899b00292ad4c25 | `Formalism/LocalToGlobal/BesselHermitianTheta/NoncompactGapAtLeastRange.lean` |
| P | 43 | 8208e75a5fbc007ca7d75d6a7be9e873e116a07a44fcc51bdd041b7fe718c07d | `Formalism/LocalToGlobal/HermitianColumns/HermCols.lean` |
| P | 81 | a7b42209a4cd1411002e80e6cbde37b2f40cf9418798e0578e453ad2e9a40448 | `Formalism/LocalToGlobal/BesselHermitianTheta/DefsReal.lean` |
| P | 283 | 6c83c17e5eef0a812d9804508064cb3b5661c4617391e1e9664d00f17b470035 | `Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean` |
| P | 285 | 86e84d08b1a5ea2b4bd6f866a397b66a6d0af19386483d3813873b7815da0a1c | `Formalism/FrobeniusOrbits/RealSubfieldLeCompositum.lean` |
| P | 692 | ee6fd47fbfb0fc86c2b4b82e16d46d19cf18f021188af8e3aae97025928ec9a0 | `Formalism/LocalToGlobal/Divisibility/DefGroup.lean` |
| P | 121 | 665d271c1d2451eed8d67c4aa2bbc2ac49c5e264968aa11f5152177051623621 | `Formalism/LocalToGlobal/HermitianColumns/InLocalDiscriminantKernel.lean` |
| P | 161 | 491640e92905a84482f06a02f0079009f96578c7170a2cd184e6db3243fe5a31 | `Formalism/SatakeDualWeyl/DefsCS.lean` |
| P | 219 | ac9fdadcb07b3d356754c3ff8d82418c8e2598a3c759a3bc7828fcdfe526330b | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/CsGlob.lean` |
| P | 102 | 1071880a6f29e75ffb205d3ae3b0db0f797bd4facbfad0a9cbcba26ea466bb17 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/CsApprox.lean` |
| P | 412 | 00fd99cf98eb13aa7b8f86e56d48d87b0aa3000c865b8905a92acf8381c2e67e | `Formalism/LocalRingCardinality/SpanPowerMembership/Spaces.lean` |
| P | 543 | 53ef6b161792417a13048b6d35f0771407c570f655abf70693e813abe0a406f0 | `Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean` |
| P | 822 | 771607e1c6bbd7ae32c781ef8f230b536f2eedb44858e63cfc10d8624edfc65a | `Formalism/SharpRestriction/Divisibility/KudlaSiegelWeil.lean` |
| R | 7 | 63b129dd8cb1675f15684d19c9589672afcf0484cf9f5c161201c6b41c0d5d22 | `Formalism/LocalRingCardinality/DataLevelD.lean` |
| P | 18 | ddc6b53580f765d868acda0d5a15ae4721befafc59e685b71fcb15da068bc23d | `Formalism/FockGram/SymGramPosSemidef.lean` |
| R | 29 | 8856aa5c57c797d13d6137f678e342406a6f890205631205322320d18d575718 | `Formalism/SatakeDualWeyl/StatementB.lean` |
| P | 33 | 79ddb80115d703ea6c8cfff97b0b513b0fdaa41b4f1a1f854ba9cb2ecb11c564 | `Lemmata/GeneralBFactRightVariant/Imports.lean` |
| P | 39 | 226e7fb5c4608c231ff63b6dffe7af115c88ff162b8d024eb50f764532958ce1 | `Formalism/LocalRingCardinality/DataTies.lean` |
| P | 43 | c17833106964a046354c5227c0e4fc1c44c9bf63a177171adbe8c936ea9ea88e | `Formalism/LocalRingCardinality/SpanPowerMembership/ExampleRanksRankComplement.lean` |
| R | 53 | ce01340236ab7b8a58a39ce469ba07fea5ff4804e0c3aac41ad98bae1e302773 | `Formalism/HermitianLattices/DefsCS.lean` |
| R | 65 | 00244bae7b535f4bfc7edda65c3b62e4f23aea611692cfc21f9b25eb5b795cb5 | `Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GapAtLeast.lean` |
| P | 74 | dcf077e114830e2f7645f367acd060efd7655097aec5910c4dcd0737f3405494 | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ConjReal.lean` |
| R | 75 | 39e06cf7e40ae5d500e1ec7e0c1df95a548246d7a3a5979a966ca1fe8513bad2 | `Formalism/SharpRestriction/ParConsts.lean` |
| R | 147 | 8df4007577ad3a79042d67eb02c81e62a577d3637526cdc64fd1c85a3b6ae3cf | `Formalism/LocalRingCardinality/DataLevel.lean` |
| R | 122 | 0185bc2770a6a3bc169f4753cbd32d328ffe34a1e2f5c1e38160a9e3c277210d | `Formalism/LocalRingCardinality/DataSpaces.lean` |
| R | 116 | 9ad4dde3ca532a101232dd70d7ac5348e75604ea5a9d75904dfc73a9b7974d60 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/AdelstabL.lean` |
| P | 148 | 3c48db5c950b8c9c72214a6f9cdbd63889867a00d02fd00a0c59d8af49de28cd | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/CsGlobApprox.lean` |
| P | 112 | f1457d5f6bf0c617b9bd5433381c7870e043abf416662bbdb6ca9d63c49773e7 | `Formalism/SatakeDualWeyl/StatementC.lean` |
| P | 103 | 873a67a43c41c5f756b46f40c943569eadf2b7e11f2fcdcb2c84673a5ef60afb | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/FrobMulInertia.lean` |
| P | 298 | 4d1bc52a2a286e3d1b8d8d9ec21d5bce49a4cbbc4f2dec2f6117a17ad5f42f22 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Stdform.lean` |
| R | 290 | 27f9a1ae918399d445b6bcec6ea3f23a0b819422a557d8a5c9d2cebf83dcbf2e | `Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean` |
| R | 247 | 0e9827af92746bdad274d6c7fdd8278291791515350cced8374980c3ae4b1014 | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/DiscrB.lean` |
| P | 340 | acb4fff25b67f7d900d2ef7b58077ea36751a920938ace8f56686c065a6fc11f | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/RealCyclotomicSubfield.lean` |
| P | 284 | 349e17a95026587c4ec3b4d41446ecdb275746568b47a2a3aae68a2cedd5ebee | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/DiscriminantRealSubfield.lean` |
| P | 445 | a75d80d22d2ef29e22a3c65dfb917cb8614dd4b54ac3646756b76253444156dc | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Levelaf.lean` |
| P | 585 | 904f1f732e6cf22c5af7e2a0938898d5a32e9d67895d55a1e818da17185a3c99 | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/Decomp.lean` |
| P | 69 | bbb10fe71345e775413cd0b194a23e2c14599bfcc5c1bc8ae4d40dc075fef1e2 | `Formalism/FrobeniusOrbits/DiscrMaximalRealCyclotomic.lean` |
| P | 74 | 0ffde9c6de0e74f59a4df355e45c597cb0364191ccabd93c5407f38b98fc568a | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Stabstd.lean` |
| P | 363 | fc41020375227735fd56268edc37c7ee2235144a98a441a1befa7da1e02d4f9f | `Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/Galois.lean` |
| R | 219 | 63dac7e80642a3ca5533f93d162db4b77bfaaa2d7c2ed27f6476a7c0030da997 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/GlintPrincRelIndexNeZero.lean` |
| R | 56 | 4c21d417fcd650bfe2e20f621a87b7d321d5d65eaddbf1a3580f8fd75c8a4a93 | `Lemmata/NearbyExistence/ExistsNear.lean` |

Current reconciliation totals:

- Confirmed new: 3 files, 487 nonempty lines.
- Reused: 35 files, 5,843 nonempty lines.
- Pending uniqueness: 74 files, 15,255 nonempty lines.
- Conservative unique bundle subtotal after this reconciliation: 21,269.

The pending status concerns counting only. Every listed file has been read on the current route and
the current-route placeholder scan is clean. The recursive project imports exposed by this manifest
now terminate in entries here or in explicitly closed earlier source branches. This source-accounting
result does not prove proposition interfaces, replace a Lean build, or settle the enclosing field.

The active `sw` supplier manifest has since reached 146 files / 15,845 nonempty lines.  Its newest
two files are the target- and form-congruence transports: both use explicit fiber equivalences,
track local Haar scaling, and close the scaling discrepancy by a global Euler product.  This note
does not change the older uniqueness subtotals above; those totals concern a different reconciled
bundle and will be recomputed only when the recursive `sw` supplier audit is closed.

The active `sw` supplier manifest now stands at 150 files / 16,101 nonempty lines after adding the
first four recursive Euler-control files.  This running figure remains separate from the older
uniqueness reconciliation above.

After the block-density and Euler-transport batch, the active `sw` supplier manifest is 154 files /
16,555 nonempty lines, still with zero scanned source-risk hits.

The active `sw` supplier manifest is now 157 files / 16,922 nonempty lines after closing the
change-of-form isomorphism, fiber transport, and right-multiplication Euler implementations.

Including the two newly identified thin adapters, the active `sw` manifest is 159 files / 16,953
nonempty lines; their three named suppliers remain pending.

After auditing those three suppliers, the active `sw` manifest is 162 files / 17,316 nonempty
lines.  The rank-one normalization now exposes its quantitative upper- and lower-density lemmas.

The active `sw` manifest is now 164 files / 17,832 nonempty lines after the unitary-action and
Hermitian-congruence coordinate reductions.

With the global orthogonal-sum theta step included, the active `sw` manifest is 165 files / 18,206
nonempty lines, with global Witt extension and quotient-measure transport still pending.

The active `sw` manifest now contains 170 files / 18,402 nonempty lines after the generic
fiber-transport/uniqueness and local Witt batch.

The active `sw` manifest is now 173 files / 18,746 nonempty lines after the compact uniqueness,
Euler-box, and rank-one upper-density files.

The active `sw` manifest has reached 174 files / 18,992 nonempty lines after the quantitative
almost-all-place density induction.

The active `sw` manifest now stands at 175 files / 19,354 nonempty lines after the rank-one Euler
growth construction.

The final `GlobalTheory.weilRepresentationUnitaryPair` call site has now been checked at declaration
level.  The 74 `P` rows above remain pending only for historical line-count uniqueness; they are a
shared import-environment inventory, not a proof-term dependency list.  The actual root calls the
eta-tilde construction and `WeilExist.exists_isWeilDatumO`, whose finite/real Weil, theta-extension,
rational-automorphy, character-twist, and frame-self-duality descendants are all covered by the
completed source audits.  Unrelated proposition interfaces in imported Bessel, Satake, mass, and
Kudla modules are not referenced by this theorem and are no longer treated as blockers for the
`weil` field.  This closes that field at the source/named-call standard without changing the
historical uniqueness buckets or claiming a Lean build.

The active `sw` manifest is now 176 files / 19,507 nonempty lines after the quotient-measure tower.

After global Witt extension, the active `sw` manifest is 177 files / 19,800 nonempty lines.

After the rank-one uniformizer and local-density batch, the active `sw` manifest is 180 files /
20,330 nonempty lines.

The active `sw` manifest is now 183 files / 20,795 nonempty lines after the three finite-bad-place
compatibility theorems.
