# RH Lean `sw` / `udbl` reconciliation

This manifest records the first source-exact batch for the last two analytic fields of
`GlobalTheory.NRows.GeometricGaloisRepCompatibility`.  `P` means that the whole file was read and
the source scan below was clean, while uniqueness against all earlier role-based batches is still
pending.  Line counts are nonempty lines.  This is source evidence, not a local Lean build.

The final assignment is in
`EveryCharacterOfLiteratureOfVWin.lean`:

- `sw := weil_siegel_formula_unitary_of_literature O`, whose implementation is
  `UpperTheory.Lit.Sw47.weilUnitary`;
- `udbl := unramified_doubling_gl_of_literature O`, whose implementation is
  `GlobalTheory.UnramDoublingProof.unramifiedDoublingGL`.

| Status | Lines | Risk hits | SHA-256 | Path |
|---|---:|---:|---|---|
| P | 10 | 0 | 7d837a5d968f02c85db06d74947552d320d7d858bb39693d68f43d8ab1e00877 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/AdelicUnitaryActionAtRealPlaceStatement.lean` |
| P | 10 | 0 | 796aa22314ff7fa1defe4da3c3fbb867a2c5bd66a630ac85698d6c42a42707b3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/BddAboveOfSpanningPeriodsStatement.lean` |
| P | 10 | 0 | 6efe795292d90fec7a25030335e84cdf83580e947390a71a3f5b0adb5bb77b66 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CanonicalCommutationRelationsWeylNumberStatement.lean` |
| P | 10 | 0 | 7c401cd9c94c45330b99453558e53fef5a0ece9d8a739c2d58b456ffd33c21b8 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CmTypeRestrictRealSubfieldInfinitePlaceBijectiveStatement.lean` |
| P | 10 | 0 | 8b5e3bce4f267dfde6387b798c3e1de2693b8fba54b4222d4c57928c65aa50d3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ComplexStructureOfInvolutionsPropertiesStatement.lean` |
| P | 10 | 0 | 28507d57b9afb1b251323ba4ce82c6cf51450872d3785495d7447978f8fb9801 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ContinuousOfHeisenbergLevelAndSmoothStatement.lean` |
| P | 10 | 0 | 57b03564d6012315b6b861ae414d323229fa2cd908fd8a53ed0f5fa283e93925 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/EqZeroOfCreationEqZeroStatement.lean` |
| P | 10 | 0 | 18c1be78742741c48fecf8389aeb7d4e2c1d81cec582bea32fa549b574eb6e25 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsAdaptedBasisOrthogonalStatement.lean` |
| P | 7 | 0 | 34b9c9a8f8cbb80b1dc149cbcdc86769db3b640fd3cbed1d0ef75c8a777cf499 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsCompactAdeleRingModNumberFieldStatement.lean` |
| P | 10 | 0 | 3513843fa2d6d7c43aebe88791274f2901f92966943a6a3975440c932b9ce5c8 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsHeisenbergDerivativeLinearOperatorsStatement.lean` |
| P | 6 | 0 | 49681bb6c2de130270b949fbede7de7a4eeccbd8768d8efcb6f09948b3f26562 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsHyperbolicCompletionStatement.lean` |
| P | 10 | 0 | ee2f757eb96c737d0b43108d0f2cff2f579c3b3f282a37b56af043723a94aaf7 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsIdeleNotMulNormStatement.lean` |
| P | 10 | 0 | c05bdc039066d721950938fb2791c1ce907af317fe0a8caacce69d4ed4724b60 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsIsArchimedeanAdeleChartOfRealChartStatement.lean` |
| P | 10 | 0 | f102a8352c522ad26164227d9f08ee54c44531bf7d5613f6ee24c3f7e6b5eaa7 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsPosNatMemOpenAdeleSubgroupStatement.lean` |
| P | 10 | 0 | 6a8622791969f635ed1040bea61dc2610422804e5103b47ca07d56d09b82fd84 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsRealChartInfiniteAdelesCmTypeStatement.lean` |
| P | 10 | 0 | 6aeee98b419f28b8c40e2a0362a6a8df2f988373160a3a4c1a5af5ac44235212 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsRealPointUnitaryWithComponentsStatement.lean` |
| P | 10 | 0 | ac7bbe7971ee0c438a2a22fb7f82e3f34b249046e5fa52e3ee0412ec33a1a72f | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsSignatureDecompositionDiagonalStatement.lean` |
| P | 10 | 0 | 78c7d4d0e2b5e8e45784ff6ecf15352ef3a0e6c70540ce2d92e4deb72ebbe320 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsSubmoduleThetaFunctionsStatement.lean` |
| P | 6 | 0 | 88dcb0ef645fa17c3cef31d231d388a7d4edae25a5577ad2702175a1ed6474d2 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/FinrankAddTwoMulOfHyperbolicPairsStatement.lean` |
| P | 10 | 0 | 5b6ceb5561359f882212c321fbbda18c25d564f45d144bc83cb7fe89445a0b0a | `Development/AbelianVarietyTheory/Proofs/HeightProofs/FrameBasisMatrixOrthogonalPropertiesStatement.lean` |
| P | 9 | 0 | b74bb956b6eab2ea71c49dd05a8f7da3e0d6b6ca35071af48cd335bedb9162c3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HaarUpqIsMulRightInvariantStatement.lean` |
| P | 10 | 0 | 2525db4e96634615e256d91acbcae2a6634fbb1d27a77e090d7fff7d2408737b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDerivativeCommutatorRelationStatement.lean` |
| P | 10 | 0 | 2a56f5daa5138ba5d82ef1cdcbbefb0e51a9604e4a956be532248d26b8c6b79d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDerivativeQuasiInvariantAndLevelStatement.lean` |
| P | 10 | 0 | 9291485c919fb5e30c02ba4187d6045e966513a3b9e6f652f441f8f998054321 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDirectionalDerivFormulaAndSmoothStatement.lean` |
| P | 10 | 0 | b56488e07ef425e5c1321ac0bd1c864055378ea253c6dbc7bd8de7f81a651ae5 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HermitianMajorantIsCartanInvolutionAndCommuteIffStatement.lean` |
| P | 7 | 0 | c17eae6461add445d19a0baf621a508a85783eecc4b2f2efaf904d958bb8f308 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IntegrableOnFundamentalDomainOfCocompactStatement.lean` |
| P | 10 | 0 | 8277a5fd135d60508e581d7cc49029e83eff6e180f994303e934b36cfd63da31 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsKilledByOperatorProductsSuccCreationApplyStatement.lean` |
| P | 10 | 0 | 156a8406282f883b9c1c18c91d5dce1bcf80043b4abad299709b9bded964f7a0 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/JpqMulMonomialEqMulSignDiagonalStatement.lean` |
| P | 9 | 0 | b14f5c2a4bd46f40cc14c80a68f21a0a31af786135d97326a3ee8ca6a5a809a1 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemAdelicLatticeIffLocalSelfDualCompletionStatement.lean` |
| P | 10 | 0 | a33f36dc7a31a2c1ec36a957f4fcda68c7d5a504a49994978651f40977263332 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemOfIsKilledByOperatorProductsVacuumCreationStatement.lean` |
| P | 10 | 0 | 244a660cd70213d5c12e9a842c3b24b7b1838a2fed10eb034f8e5da0732e9887 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/NegTraceSymplecticFormComplexStructurePosStatement.lean` |
| P | 10 | 0 | 4e4c92aa5d91159a94918098ce32a631ba21f769d161168f04f9d1dcc5e04ef1 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/NormThetaFunctionPeriodicRealVariablesStatement.lean` |
| P | 9 | 0 | fd026424bc7d5965a3dbc930ef162d1feaaafcae7832b363af9c9dad6f24d014 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/QuadraticExtNormFormOverAlgebraStatement.lean` |
| P | 10 | 0 | 91159ab5b8b8c2f752c0c2d6948119c27024361fc9301873e83dcd72a0286d2c | `Development/AbelianVarietyTheory/Proofs/HeightProofs/QuadraticFormIdeleValuesMemNhdsOneStatement.lean` |
| P | 10 | 0 | 9b0a8aeebc546367c538e17ef200da21f5184795a941d89a5887be2b794ff515 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/RealAdeleExtAndStandardCharacterFormulaStatement.lean` |
| P | 10 | 0 | da1cda2bec169ece717595fd75a9ef5309b1e85a9001ced22b5e729bda142697 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SignInvolutionDiagonalIffStatement.lean` |
| P | 10 | 0 | 42998df6333699f4e2d7f8cf6a261f9bf8ba860d298cd605d16b20ca4183e1e2 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SmoothIffRealCoordinatesAndRealLinesStatement.lean` |
| P | 10 | 0 | f46e4f72a3c6599df278ecc27231c92495de9b2ea21ea0c0d3c32057ee60df31 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SpanRealProjectionRationalPointsEqTopStatement.lean` |
| P | 10 | 0 | cc74fc5afdff4f71d5edb666827b6e8e9944713df4331154c91b7cc0505bfb0d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SymplecticRealPartVanishStatement.lean` |
| P | 10 | 0 | 04a1b3a774a0e8f1f6ac71f0a778c329983385734bae2aa718553d2e323dd413 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SymplecticValTauCompatStatement.lean` |
| P | 7 | 0 | facfa95469d7be281b04052f852f51c939a50f65b35dd409dcc73232e7f684cc | `Development/AbelianVarietyTheory/Proofs/HeightProofs/TwoStepUnipotentCompactModSubringStatement.lean` |
| P | 10 | 0 | 0731d8f963ef702ece13077c08edc338695671f65f839b9841c122ff8b747efb | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NegOneNormFromCmFieldFiniteAdelesStatement.lean` |
| P | 8 | 0 | 2381a7d42beff762d253fc48329de9c034b557c6663596885c1ae30abf0ae10d | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/LcscAdelicUnitaryGroupStatement.lean` |
| P | 137 | 0 | 0fb6328cee4e7addb01dc9b6303ea4151cfcecf406552e1d333db6ff40d7546e | `Development/AbelianVarietyTheory/BlockTheory/HeightDefect/OmegaUpDownForms.lean` |
| P | 60 | 0 | a44a151ca88f624da8c8d0dcdc4c68de348218004a984d98b6a018fc26ff9ef6 | `Development/AbelianVarietyTheory/Counterexamples/HeightSurvey/NotHasInfExpThird.lean` |
| P | 594 | 0 | 9c255699380f5ef0aad6f09a8593a07e52b94d97dbdede4e777835328abd230c | `Development/AbelianVarietyTheory/Proofs/HeightProofs/EqNegOfCommute.lean` |
| P | 91 | 0 | aa6cf398e087289152c9c9752cb778013efc8e4f8e6f3a4f7ac43ad8e5ae9a3d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HaarUpqEqOfOmegaDensity.lean` |
| P | 581 | 0 | 67b352034e19408b47dca93da8b985bcb61ba5bfa7d577ad26f3dfe22da2d696 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsCuspFunIffConstTerm.lean` |
| P | 588 | 0 | be0cc99739cd1c0c1429a2a5799ecc3b8aca5ecdf9c00ba1e970da121bf223a5 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsFundamentalDomainOfHaar.lean` |
| P | 507 | 0 | 514e85ecd06fdbc8b77da72dac6f42d0ed12980d5716ac4f0c7261501005c05a | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemberDatumOfFlagTie.lean` |
| P | 279 | 0 | 4819d1e4686765812a88585ae6be906c78a9649feafa239d47fae55186ac73f0 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/DiagSingleSingle.lean` |
| P | 8 | 0 | c4c6575261021ce471452da7c0680a7e418069905cc0ae3983247e1da0c14f65 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsIsInfFamFamily.lean` |
| P | 659 | 0 | 3d2755439d0e66fcb59b28db3d3144407734236f0c0b760ddb99312b613499f2 | `Formalism/SharpRestriction/GlobalSchurBounds/StandardLatticesGL3.lean` |
| P | 648 | 0 | b96ba6595ccdc62633c1157d64de29f0708f6549050c3e5fe1535b730ec03f21 | `Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/AdelicDataRowMeasureScaleTrivialTuple.lean` |
| P | 381 | 0 | 05f573e631a9be0f84fb13e92c26d5a2f8f42d4c61d40bd89e2dd349783d189b | `Development/AbelianVarietyTheory/Definitions/Foundations/NormSumPairRankZeroOfCurveCoordNorm.lean` |
| P | 1215 | 0 | 7a1dd265202a5ac6b7ef5ba94a3162314dee85b240a12b7c5842e34954225aeb | `Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean` |
| P | 184 | 0 | 5f0596a82254b376eeb2682a758c6de9a16a9d1619cda57a84f9dca6df8643c1 | `Formalism/LocalRingCardinality/DataParams₂.lean` |
| P | 12 | 0 | f20380e9bee136f136a57c5b089d80a9ff78e48a1ec4f7ad92a1f377599a5281 | `Formalism/ThetaLiftIndependence/FinalThetaLiftAMFKIndep.lean` |
| P | 47 | 0 | 2e67a5669cd70c7eddd6d2deb5c9edb548e9b2a9b7c22df385035793f28869e7 | `Formalism/FrobeniusOrbits/HostCorollaries.lean` |
| P | 211 | 0 | deb78ba5effc5ccbf1d4fe0306ed00b69b0b9388d167cd7c7d1f6e6607f59299 | `Formalism/LocalRingCardinality/HostCls.lean` |
| P | 129 | 0 | f786991a56a6c87d413c22d61ac4f74b29509e2b4e54572aeb159c0cbdbe2861 | `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/FrameCyclicGenerator.lean` |
| P | 61 | 0 | 423105760de490befd7d37426659ea96dd61c3ffe9bdbba3fa0ccc823fd9e401 | `Formalism/HarderNarasimhan/ShiftInvariance.lean` |
| P | 60 | 0 | 150da34aa4565f4eb37a94e4bc5145fc36c957c3f9115614e678a05a32ac4f5b | `Formalism/GradedWeylDivisibility/DualWeylDominanceOf.lean` |
| P | 24 | 0 | 3da1bdfcdde0614a67c9a43f0440e1ecf0696ea5434632a5e957f98bcd0edc6e | `Formalism/GradedWeylDivisibility/FinalB.lean` |
| P | 26 | 0 | 722ddaf76e09b40f5a9338f682988860f276930aec6bce36493a400d1d3ac010 | `Formalism/GradedWeylDivisibility/FinalD.lean` |
| P | 72 | 0 | 9a5ad6a1653d64077bff516f284473037506b098300baca7e1be1774bb17f2b7 | `Formalism/GradedWeylDivisibility/StatementE.lean` |
| P | 526 | 0 | 6c4e92b2fa6c77ac943283f526067e542d9be83d682ee0a9b5d7de44d3ed774e | `Formalism/SatakeDualWeyl/KpqSubgroupCompact.lean` |
| P | 812 | 0 | b5c66d7556a0c71db1516e8316cd675cd36e2e07a410793e9fda874327c25b7d | `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean` |
| P | 15 | 0 | eb00fba0327cfb79b2339b1ff2e27b30cc1ccc6bd235a53e3a4bc62023333281 | `Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/FockAnisoFree.lean` |
| P | 90 | 0 | 759323a3dacfa10bbd331f03199794d8fe14bcec58e1aba44da0b3249d838e38 | `Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/FockAnisoOfRanges.lean` |
| P | 21 | 0 | ed9288bb19f7b657d71f1175a2f5499652196095e28701a7a4a3ecc563c9fd2d | `Development/WeilBound/RepresentationTheoryGL/EisensteinSeries/SiegelEisensteinHalfPlane/IntegralUnitCoefficients/CoefND.lean` |
| P | 77 | 0 | a312ee73e020e2c6279e2a85c8f7181843d58ba07549dd343bcc96b07bae060e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelWeilDoubledSpaceOfStandardUnitary.lean` |
| P | 4 | 0 | 6b5425418c81617a277d897d5b7f161e837ba337df4222848423eae2e17b7512 | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/WeilSiegelFormula.lean` |
| P | 115 | 0 | 12765ad20012a9c2ddfedb603fa8a2b54e6e389810fdedab948ed81fc6866910 | `Development/WeilBound/CoreStatements/TemperedRepresentationTheory/SiegelFormulaSchwartz/SiegelFormulaThetaOfSchwartz.lean` |
| P | 8 | 0 | e24da2fb47ee107a5c0cdc2f719f8fa291694b5598b867b28ce91eba450b0e5e | `Development/AutomorphicArithmetic/ThetaCorrespondence/WeilRepresentation/WeilTheta.lean` |
| P | 145 | 0 | 8203cad0c2544972c5edac0e0fab56821816da38154201750e416719c0b7c2c9 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsCommensuratedKO.lean` |
| P | 310 | 0 | 57421e26c63ac6f72f075e4b31ce810cc2a0b34509a85717cb887c2a4bfb11b3 | `Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/PairwiseDisjointCell.lean` |
| P | 16 | 0 | e104f9c401db3c0c4b607122f08f0644a5bcfb031b4fcda7219a2e3fefbf2979 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HasBoundedSumsOne.lean` |
| P | 8 | 0 | 3e312a2b7974096971eed6b7b21e7a3abd623cc0a1210a722a735370aba3f892 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumSphericalFunctionDoublingLengthStatement.lean` |
| P | 8 | 0 | 8bf21f2d782099de938dd78bfc249070ff621506e5cd8420a4bda360592c8368 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsBorelSphericalSameDoubleCosetSumsZonalStatement.lean` |
| P | 110 | 0 | 01eff1550167e53bf1777e892ca3ff3b813dde2d3e9d3d8c5d5fd728ecbbce73 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/BiInvariantReplaceSameDoubleCosetSums.lean` |
| P | 67 | 0 | 1492ee650bae49c494d25ac122fde20482b274d9f19e01a52b0beb33b3d2cff8 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralRightInvariantEqSumOpenSubgroupCosets.lean` |
| P | 211 | 0 | 11b744d94f63da60d6778fd8a07179b8e2ac5164b0b6d280f84f9dc16a8366ad | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumSphericalFunctionDoublingLength.lean` |
| P | 99 | 0 | 1735f3752bc6a5a269c6bfca213c3e6fbb3368d42d6a40869377f2c9975a29af | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsBorelSphericalSameDoubleCosetSumsZonal.lean` |
| P | 288 | 0 | b8e501e5fb8d222741da97284c4eb028e243a33b0cf1d01ccbe7cd8e67f6ebe8 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HasLenOfLatLen.lean` |
| P | 8 | 0 | 581f6f08494c36a82c5d304f19e1876cdc7ea9f1dab674196a404e727b438f06 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumHeckeSeriesSphericalIntegralInverseStatement.lean` |
| P | 8 | 0 | c54569344f1e34c08f6d9dcec28ddc0cbcdd1739331227559d3e8cf4d6cdbf91 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumHeckeSeriesSphericalEigenfunctionStatement.lean` |
| P | 8 | 0 | 8acf5ac1324cc66cfd7a326b2b5a9c0d3a8236b5fe5faffe57201ebd868e16de | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeckeSeriesCellHasSumStatement.lean` |
| P | 144 | 0 | 083c46632e2658a6b36567085a656c349b1e5e8ff13c3143782d278b6377f192 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumHeckeSeriesSphericalIntegralInverse.lean` |
| P | 106 | 0 | 1fc780df1874434aa20919cdff3e1c67f5a6446bca574e7a5bd5d34869ba6af5 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumHeckeSeriesSphericalEigenfunction.lean` |
| P | 153 | 0 | 44dd12bf87e4c3390f347475a85f73466c042fc7522cc3b5344149fc9a2036c3 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeckeSeriesCellHasSum.lean` |
| P | 233 | 0 | 76fbecc4c67431dd780508ed81d887343ad8ba298cccddeabada133b10d4a74c | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasSumHeckeSeriesBorelSphericalIntegralCosets.lean` |
| P | 51 | 0 | 4a9ed83521e393c57ebbe8d8b511ad9fdc5d0a3816c33e1a0f9ca10a733031f6 | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeilThetaConvergenceOfSiegelSet.lean` |
| P | 223 | 0 | 86b528e477c755f9fa64d7e37fb09775f1185af23fc215965a3beb26782b0803 | `Development/WeilBound/ThetaLifts/Reductions/SiegelOfCore.lean` |
| P | 7 | 0 | e54c82c9e7de0ad671dd737727ee56f0dcf46e82b285c4411a3fd6a862a1e29a | `Development/WeilBound/CoreStatements/AbelianHeightsDuality/PublishedTheoremStatements/SiegelSetUnitaryHolds.lean` |
| P | 47 | 0 | b6325350d344cb6fe28210081c77eb9ea056a408642b23455372aee5c1c3fd07 | `Development/WeilBound/CoreStatements/AutomorphicKernels/WeilSiegelFormula/HeadOfSiegel.lean` |
| P | 23 | 0 | 22a11ff79dec947f96407cf864718f563f494c758d799a30287031888d89e472 | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelDeg.lean` |
| P | 11 | 0 | d9e07c7afd3583631c91f2f433429a40ce602183809c914a3a17da77f707972d | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralCongruenceInvariantStatement.lean` |
| P | 11 | 0 | a7e920749e1441d3078da047c7826b68df2464ee18b1909406aed3547b0239f3 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/WhittakerCoefficientCongruencePullbackStatement.lean` |
| P | 11 | 0 | 2507d3b521caf224d2578f1990258cbac50aed879d6bd430a3a25ee66a1c6edc | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HypothesesPreservedByLinearPullbackStatement.lean` |
| P | 11 | 0 | f46de0758a6d8a0992424e8cc9f0e3e234c046052b8c04cde3b93dbf47ef24c0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SingularHermitianCongruentBlockNormalFormStatement.lean` |
| P | 11 | 0 | d0a12c140dee16e48f9140435b063f2f9aa21ee1b993e6d73e643894090b0123 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralEqCoefficientNonrepresentedStatement.lean` |
| P | 10 | 0 | f63a142023d8ad354ba66818bc040d7c02c9d560cb2c44ff26c62e06c694667e | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelWeilRankCoefficientStatement.lean` |
| P | 76 | 0 | 1f357696ab948bb45e97ab933a652bfbe37d99fe612f98b006825a466e379ffd | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralCongruenceInvariant.lean` |
| P | 194 | 0 | cb89417ade0baa38d845f69ac41f6c596bcaa7fb61794d5eacac9166e9cd7c3e | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/WhittakerCoefficientCongruencePullback.lean` |
| P | 54 | 0 | 27e5dc49c5a10a167b2d352fbed87a549db478123e3b41ae403ebf6e8692e222 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HypothesesPreservedByLinearPullback.lean` |
| P | 175 | 0 | f3a31df7921d60fbac087bc0542b00484c0bfd4ed1c5342117b43a354954acfb | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SingularHermitianCongruentBlockNormalForm.lean` |
| P | 191 | 0 | bc5f00a5241e65155546afb62ca8fd82eccdf228c9e4ba212631fe3b7db60ba0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralEqCoefficientNonrepresented.lean` |
| P | 32 | 0 | f37444ab6cfa557e5f26320fa91853c07c0924b26ab5ca0898b4785aadc03682 | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelWeilRankCoefficient.lean` |
| P | 12 | 0 | 3d98966f8944d08a9bfbfec33381753ef015efec6a0eb09e64c5975f1f1c9064 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ExistsTamagawaMeasureNormalizationStatement.lean` |
| P | 11 | 0 | ff9537d97710c386efc1e4a3161e62028e8d3c0f6b8f07ae0f6408d6542265cc | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelWeilFreeOfBlockNonemptyFramesStatement.lean` |
| P | 12 | 0 | 1b0f63a6c0b0409a707b149b1497c2363a7cdf67f6ba17f12ffc06d9abb95425 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralThetaMeasureFormulaStatement.lean` |
| P | 11 | 0 | d1b010ddd7b9cd7622c11cdcebe7fc91ff9294809fee67b208ef56ff756f3d71 | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/BlockCoefficientLocalGlobalFactorStatement.lean` |
| P | 37 | 0 | aba353247f8c4505136784ef9d19facd6d33d146db2c87df7ca67c954a255938 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ExistsTamagawaMeasureNormalization.lean` |
| P | 510 | 0 | f573653edf1e5167c24a693d9b48646a5b950a690311fba0029ea765053d515e | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelWeilFreeOfBlockNonemptyFrames.lean` |
| P | 88 | 0 | 22e57360f8d25ced1e6a4c6d80bd5df88a375d3fdaaf637a5eeb94b1f5c6ffc0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralThetaMeasureFormula.lean` |
| P | 122 | 0 | 9c40adad6acf324f2cdcc0a09879cae2c133efb4a45164abe0eb0de10ac2e812 | `Development/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/BlockCoefficientLocalGlobalFactor.lean` |
| P | 248 | 0 | 6b672f8fce4c0dd53b4e38350097580b8d6d5c44567a23031f92729a81377a60 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/PowDvdOfHermMatEq.lean` |
| P | 47 | 0 | c1db009e6902a0fb0fa5f700e65fdaee509bfdf6aab4308887b2cd7e409063f9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HermiteReductionUnipotent.lean` |
| P | 232 | 0 | 84c72075acc4c16cb2a15fccf902adca3f639058a062f6a62c26f8545617a4bb | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IwahoriProjSurjective.lean` |
| P | 38 | 0 | f8a43453c44d68e2f2746d362270c0c5d13554ac3d66c559d4874fd12bcc75db | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicIndexEquality/CommensuratedOfIsOpenIsCompact.lean` |
| P | 51 | 0 | 9193133591bc1df5280a51ab68220f2aaae278a612a15bdb44b9351449d7d2ce | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/FiniteCosetsInDoset.lean` |
| P | 254 | 0 | 687a99195de17ad545fa247d1439fee34069b84a67dc549240ef05d7129c5b1a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IwasawaBlockTriangular.lean` |
| P | 30 | 0 | 59025cb5cf284ba1575e8fc749843dfa90a2fa2e9586956dda56331ac9d09c5a | `Development/WeilBound/CoreStatements/AutomorphicKernels/WeilSiegelFormula/WeilSiegelSchwartz/HermitianIntegrability/SiegelND.lean` |
| P | 22 | 0 | c22ca98a13f96a00ad1186aacdfb18dcd13378db104a5ba3523441fa0e3b1178 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisCells.lean` |
| P | 38 | 0 | a118277e31542d07d9eafea777846996fdf2e6bbaaa230207acd675f4652846e | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/PoissonHermMain.lean` |
| P | 54 | 0 | 05a429b862d0ff77a899ad9141216c80464b0630f64c9c5ff5df3f6242e9196e | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeilEisensteinSiegelConvergence.lean` |
| P | 37 | 0 | 0fce1a2809b77d52e31790ccc175624768249c8fb34fe600b3f85ceb055d98b4 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/WeilSiegelFormulaOfChaptersLI.lean` |
| P | 97 | 0 | ffb001cf420c928c18c47fa749aae30042f28892ee7c63ce5e1596fbc6abb832 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/PullbackSchwartzLinearIndependent.lean` |
| P | 203 | 0 | c44a8d280297c44a3aa31b562ca1c5497a1b3872251c9055522d88c59c2c4958 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SummableOfTsumEnormLtTop.lean` |
| P | 27 | 0 | 1cb219f3a27c4824db2707133595ce7adc43da27b13fc81f88e155ea055f6abe | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/BigCellOfPoissonSiegel.lean` |
| P | 65 | 0 | 8fdb7d6712c7ffc2171d361e8357f5dc231b2bee83e432b20ef44887bde86df0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ContinuousHermPart.lean` |
| P | 98 | 0 | b06b1c73086cac8cac5c3ed7bfc3acf184c56ffc9cf62786e0d5b913d3b2a3e5 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LeftInvSubtypeSum.lean` |
| P | 130 | 0 | d92036e0bf23d2f6e03ce4426afac32cc9b62a7bc71cf6d265f82078cdbefec9 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinCellsDecomposition.lean` |
| P | 134 | 0 | d0d49116dcb190ad61004b24d1f4a6b20718c74123c061899f8be3c3012a7940 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinBruhatDecomposition.lean` |
| P | 110 | 0 | d4f358e6998c1e6dfb5ea967930dea1815c38c181ae0f462438f671297f494af | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinRationalPoints.lean` |
| P | 170 | 0 | 48dd74ccc04f082cb2b410fcf1faa5e05f8e06ef687158671b67a3cda2264c02 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinSiegelParabolicInvariance.lean` |
| P | 30 | 0 | f1a11aafeeac2d5a3e8fdcd8288134f6dea6f92343df7abf081e89e09a469bf7 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinSecondTermFromParts.lean` |
| P | 11 | 0 | 258eecb6236cc51996ce3b736cc915dd888ab44c557a267b4969c2e247f1181d | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinHeisenbergSchwartz.lean` |
| P | 28 | 0 | 2b8b82541e84f10757b2f611bbb9eecbb8b61891581ba10d2c969fbad56b86f2 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinCovariance.lean` |
| P | 122 | 0 | da00be389c290a15ecbb83dba1560a8c8d924b4bd9a344ab34017a6e44d4536e | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinVanishing.lean` |
| P | 83 | 0 | 3f27741677fb8bd84e3dd34dd6d2d27e9c0f65e3a703f4cdbf48a259b3258835 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinUnfoldingSecondTerm.lean` |
| P | 31 | 0 | d69035191ec2e2ff656d17c8c16366bc8ddcf1b1704d2c0ea6e293ec593cb2b1 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EisensteinThetaInvariance.lean` |
| P | 57 | 0 | 9bc0e53283b2adab728c59eb34dc81d4f1f988f51c00ebf5e3318631831899f8 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SpanRangeComplementTransform.lean` |
| P | 49 | 0 | af17f92778c674a5165560fb7d7fb251a67663faa1d8c7727025f206ff742642 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SameSpanTransferMatrices.lean` |
| P | 129 | 0 | 6c290b15840cc49eaac6136aef60846c8008909f1c0e335809e43a819544d0f4 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HermitianBlockSolutionExists.lean` |
| P | 48 | 0 | 42476bbdf657b3ab0331a0b541a1cbe8ac6f0227160baecc8f610ceaca5fb3f0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSumInvariantLeviElement.lean` |
| P | 39 | 0 | ae6cfe4b7805ccfdcb79cb49d8e17d8fce4ce588395b9f4c44d86df5cd379383 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSumInvariantUnipotentTranslate.lean` |
| P | 142 | 0 | ab52255d981143c8ea53c6abc036a97bbc56bf32f1063dcaa36fbe3db69fbc42 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSumInvariantWeylInvolution.lean` |
| P | 128 | 0 | 12eeacdbf6708d7be4a38c375994247960ee745f53197efc58113ec5450efe5d | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/RationalGroupLeOfGeneratorsMem.lean` |
| P | 81 | 0 | 8f61c816cd4a7dc2ef2a761f9ca09bbad12d8090838d063a11ee135e2b657032 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaIntegralContinuous.lean` |
| P | 216 | 0 | 5f530f875387d4f530bf2704a2ed8e872d291bf1a913f74bbe71ddf141680b96 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaIntegralLocallySummableBound.lean` |
| P | 95 | 0 | d0292ab9aa20ab2c49183e5cd4cd784c2dedb2afd26011ed275d64acb1f1179c | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/PoissonSummationHermitianLattice.lean` |
| P | 302 | 0 | 936c32bc92aaeef7a6d5678a6fdc39dcb3eabe8df4d7dff2561cebe8052a699e | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SiegelEisensteinCoefficientsSummable.lean` |
| P | 80 | 0 | a9754865f8f35a9751bdfa04a498f11e5b8cecc659aa0ef724ab05287066d3f8 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SummableOfLatticeDecay.lean` |
| P | 122 | 0 | e287305190b76cc92bc55fcdf1c96f83ecfc0703efa12ff9af30604824d9fc97 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FourierOneParameterIntegral.lean` |
| P | 41 | 0 | c0b44c28afea3972e9db32ae4dc9b9ebfd73c12a99031913a8c5650b4e03dabe | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FourierParameterDerivative.lean` |
| P | 36 | 0 | 299c026e3f4f9dde97aa1b78b8fcd99c783be5d20ef7f381db814640cfcc0cb8 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/TemperateMultiplierPreservesSchwartz.lean` |
| P | 93 | 0 | c504205cae218400ae8f50ccbd9e4dd7a3f75c5b33e9d6d9178c74d1fcb7fb91 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanMultiplierTemperate.lean` |
| P | 70 | 0 | 5e229f61ec36f4deaf92ca9db62eea6145969f8a6ed072698b141f2963954ef5 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CharacterAlongOneParameterPath.lean` |
| P | 157 | 0 | fa67310e40830db9df72d4cef6e0fc747357ad083dde0c4329c6942f87e6ad3f | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/InjectivePairingFiniteFamily.lean` |
| P | 174 | 0 | fcaed9f9d7916f5cd62658e9679dc7b9b4d8f3e22ba45e839f7cd70ff5ccbf36 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IntegralMultiplePathTrivialCharacter.lean` |
| P | 44 | 0 | 531cd348d1ca3b85d1ed5834617a9d3d291eae63bbf41ef757e5288e54d26946 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IntegrableSchwartzAHaar.lean` |
| P | 69 | 0 | 58bf32245d32c5b91d83315f33df69a47245db29bd4cc02b217338b54b0afcc6 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/RationalAdelicMatricesSelfAnnihilator.lean` |
| P | 70 | 0 | dfa29f9957e6baaf5ce958dd1e003511bc00a83ef79f081ff19ff543810be90d | `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TotallyRealSelfAnnihilatorAdeleCharacter.lean` |
| P | 215 | 0 | 2e2d9fc3b5549e9ce978c6ed011c2097d980069a508107fd4102e6f0cc10c712 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/RationalSymplecticPointsSelfAnnihilator.lean` |
| P | 197 | 0 | 0a753b902c1574b7b2a9b954ed39819bdb192f76ea4d05c3e3dbc8fb22b33268 | `Development/AutomorphicSpectrum/Proofs/GlobalProofs/IntegralEqTsumFd.lean` |
| P | 212 | 0 | 87a662862f7cbfb13a86e0abfb16464bea5dcd7485d476b65b85b7718da79625 | `Development/AutomorphicSpectrum/Proofs/GlobalProofs/EqZeroOfFourierCoefficientsVanish.lean` |
| P | 42 | 0 | 8d9f801c27e8c6a60c8b988cb61d8007537b6010c6b13a846392785529fb0616 | `Development/WeilBound/CoreStatements/AutomorphicKernels/WeilSiegelFormula/WeilSiegelSchwartz/HermitianIntegrability/HermitianIntegration.lean` |
| P | 184 | 0 | a4d413ce8a3074b06544564c3445d90504d97d960c45c2b579f29c6b1b145857 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FrameIntegralEqThetaPartNondegenerate.lean` |
| P | 148 | 0 | 2889cddbc88be37cb0a2056aa6d5366c2879c46b9086ec2776afecd5e7d6d34b | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SchwartzFunctionSchwartzBruhat.lean` |
| P | 274 | 0 | 9e0fd0567e12c1bb5fc576bf70596ee53af95e5869b909d243ddb0abe32489a9 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ExistsSelfDualSiegelWeilMeasures.lean` |
| P | 347 | 0 | 1517f825a7b1866c7c692eb9f63a258cc212db5e255352ea69a76899c8134aa6 | `Development/WeilBound/CoreStatements/AutomorphicKernels/WeilSiegelFormula/WeilSiegelSchwartz/HermitianIntegrability/PureIdentity.lean` |
| P | 47 | 0 | f7386a66768b0a527f3b7c77e491dec640f623e4ec275b271106cc2408364989 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureOfRankSmallOrZero.lean` |
| P | 66 | 0 | ddbd6b8b148a1d704c008ab818b2baf5fe145c890fbe71b40f1f57e9cb00c707 | `Development/AutomorphicSpectrum/Proofs/GlobalProofs/EulerFactorStandardMeasureIdentity.lean` |
| P | 16 | 0 | 6a71a9db9d20bda8be05e71873a19c81141c772d5dc77b4f377dea676ec719ff | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ContinuousFourierCharacterOfMatrix.lean` |
| P | 11 | 0 | 91255980766e67640f49f58841f2690e2fbc9d6e2c29c574fd779bee0176480b | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SchwartzBruhatIntegrableAdelic.lean` |
| P | 37 | 0 | e99ac68a6083a17b61e7ba7189218d9f3c272b38309c81275973e24222b6bcd8 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SchwartzBruhatFiniteSumOfProducts.lean` |
| P | 27 | 0 | 34653865c65af370f2b66cbdeaf06189f0e06f9109ad6608c2bbe8be6eb10a9a | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalGramFibreMeasureStandardVolume.lean` |
| P | 17 | 0 | e662c6dca914bc064252e441a5423bfa16a382724a54af5878e8274281e7d0ca | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FactorizableSchwartzOrbitalIntegral.lean` |
| P | 85 | 0 | a351a92037d9094eeb3e23bf7e257d3e860875ef53a0cb446115d0510f212e48 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/EulerProductMeasureEventuallyStandard.lean` |
| P | 92 | 0 | 2215ebcfa411cd7ba5bc39d5252dfa45572e31fca081d169a44e23e90680ed04 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SiegelWeilIntegralNormalised.lean` |
| P | 190 | 0 | ebb82c9261078602efe3afb446416d41a3ba767654aa09d86992fc652c3ad401 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SiegelEisensteinUnfoldingIdentity.lean` |
| P | 162 | 0 | f8f789759e535f05f5570f6a3c3292bd087835c70f13378fd53f3c2e9e40c791 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalGramFibreMeasureUnramified.lean` |
| P | 287 | 0 | 7e098a7c3a582b3cb2ce720ddf5cdf38a2d861a03d757664c9df5b41d0112371 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/AdelicMeasureEulerProductDecomposition.lean` |
| P | 402 | 0 | 648179a13123f95ca811a8cbd35f2435230ffd1b6a69a0bcfeccb3629f796c3b | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HermitianMeasureEulerProduct.lean` |
| P | 371 | 0 | d1e8b1beb3fe6689713cc65dd4faedab8c6608e39448ef8805e46e16c3077163 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanGramFibreMeasureExists.lean` |
| P | 372 | 0 | d674b3b7968eff465b8ab7b7084098d26ec92bb9c55f9bcb2e6af2502709fdd9 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ArchimedeanGramFibreMeasureFormula.lean` |
| P | 69 | 0 | c4ced023759cc40f7e63affc3b9dc632ae89936b3a041e4b9100145744ff9acc | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalUniqueSquareRootNearOne.lean` |
| P | 77 | 0 | 59cf321a32a8b353ea247a66b36464db4178d68bcf7f2aa118309068f727a5a7 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/UniformLowerBoundNearInjective.lean` |
| P | 66 | 0 | ce5d5e6b2fc0cd93bfa450c307ecf57a6eb545ebb31091c1c567088bcc0778f0 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LintegralUniformNearParameter.lean` |
| P | 40 | 0 | 543c62d9c6af377691ad359dd79ce7b5d4311bd88aa385bd3a9b915a62992194 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ExistsBumpWithNonzeroIntegral.lean` |
| P | 117 | 0 | 5ad36252f6c8bf9db2353b49a59c60176a335890cf9e8e77b5c904178e6696ce | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/LocalGramFibrationUnique.lean` |
| P | 66 | 0 | d763af14eab59f6db327c6c94bf4c6369c59ea48c7aa5fdc622b94d91f19e5be | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HCoContinuousAddEquiv.lean` |
| P | 40 | 0 | fc809bcb78483ed55cc5995702fd7c2dc048fb3b0b20b0fd050b61027cf46345 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HermitianCoordinatesNaturalInRing.lean` |
| P | 69 | 0 | 32473f6bd95e57717259f79fd114b133aab1dfc77ade800667713feb5fdf4df8 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HermitianPairingInCoordinates.lean` |
| P | 65 | 0 | 85fefccd2146a32e61e9ee502585dd6cdc9412c0a4cfd77c0bc21d8341d3795b | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CoordinateFormSymmetricNondegenerate.lean` |
| P | 97 | 0 | 6e76f484add4a171ff176d59590e95c486a88e0dc13fe0ff88dd00a9a90a0820 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HermitianCoordinatesMeasurePreserving.lean` |
| P | 108 | 0 | 90b3d2c78c4610242d383ed4ff4e21f06cb96c78ec7d79a2acaac9524723ed3f | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CovolumeOneInvariantUnderMatrix.lean` |
| P | 15 | 0 | dcdf70ad6d93eb0c5f5922f00553553ffcb4dd0341b3a40d97ad5fa5e1b384a4 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/TestFunctionContinuousCompactSupportAltBis.lean` |
| P | 64 | 0 | 7122b3549d0202cec0b7ef652e0f1592f8f9c7ddd940088347a704217677a163 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/MatrixPreservesIntegersAlmostAll.lean` |
| P | 45 | 0 | f919455c5fb721826aaafca8b1df6e895ece82aef017ad1a2f22914d3340ae2a | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FourierInversionInvariantMatrix.lean` |
| P | 44 | 0 | ba3e0b0ac4009ae1e56805aba5e60218b3d0819f8b74363ecb47c4797f1b1e04 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ApproximateIdentityProductBumps.lean` |
| P | 27 | 0 | 578b813b1a09d040aada734f5757043989e63672ac8c24cf7bffc99cdb573096 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ProductNeighbourhoodsShrinkCompactOpen.lean` |
| P | 96 | 0 | 1e04b0b45d945d24b4085c2c2bf722b05078d8b55365c14081b245adb84e4edb | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/TestTContinuousHasCompactSupport.lean` |
| P | 105 | 0 | 35006efe0adad60589e62823355f4f2fe792f7bc8514f08ddaf9867bfa3d4934 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureRankZero.lean` |
| P | 63 | 0 | dcc07ec926a100a73772ba61dd613c5a38ee4943fc40530d3e08964296a7e129 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianNondegRepresentsNonzeroScalar.lean` |
| P | 95 | 0 | 2a545394823e6b21dbe94b2689a5478c9b106b8ac414fa485cc6d3b59ed3dc7b | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/BlockOneDetHermitianGram.lean` |
| P | 105 | 0 | a7c09519e68767edf920e50b9e6a4131a53012b86046f82a2b79836437b55b76 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SplitAnisotropic.lean` |
| P | 200 | 0 | 3e6abe1a5adfa3713c037eeb32423b603c184a3ae0a0ff52609f656503e19d66 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureAddRankOneBlock.lean` |
| P | 123 | 0 | f33dc24bbbb61cfe83953d0e953aa7e07af70bf4efebf2a77dbd3a63c1cc3299 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureAddBlockAnisotropic.lean` |
| P | 245 | 0 | 41c6180fd2121fc26c3a251cb64d869ece931282e5a98c7eec58a6d83bd99f93 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureOfCongruentTarget.lean` |
| P | 366 | 0 | 08b8a5f587a16292c4e4bd571cf096981a944ecb082ec2bfe543088b2de45cb1 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureOfCongruentForm.lean` |
| P | 39 | 0 | 6b883c682ff0fd8caeb21430a486be049e6a8e893cd18de5a97a20785e3fc230 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/InfiniteProductMultipliable.lean` |
| P | 38 | 0 | 0ba7df578a957e33e3364ce9673f2aac2259aaf7e2ecba340da585245dcda37c | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/EulerProductLocalDensitiesConverges.lean` |
| P | 90 | 0 | 9405eb35ec4c1edb3981f99dfcacb8c9c6bb21ca9720c197467b5dc08bd7c379 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/ScalarMultiplicationEulerProduct.lean` |
| P | 89 | 0 | ae82464c5cc9d57868e097c0d3125501bf8505758a79371f00d0a5e7e5cb9042 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalMeasuresOrthogonalSumAlmostAllPlaces.lean` |
| P | 152 | 0 | 5c91efb9f3c1a46625681991ab9026218e30242c284bb10b3692456a7ee741af | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensityBlockOneProduct.lean` |
| P | 73 | 0 | d8cc28ad9f43a858ff4c5c7d7dd4c9f2b5e365255bfcb6f70827f11a3768dc08 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensityBlockOneEventually.lean` |
| P | 112 | 0 | 4c632cb7d1cbae095a81756e1e557a23f329f01ad2a49ccf25756fc17484eb56 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/EulerProductMeasureZero.lean` |
| P | 117 | 0 | 63f4fbdca3c643ae16e3283fb009756cf56e221c4f690db7e1cd05cc971cb9a9 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/EulerProductMeasureTransport.lean` |
| P | 92 | 0 | a75796f3c88077ef87e514bd3f2df2c460ebecc64e1c1ff2367e6e92b033fb4e | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresChangeOfForm.lean` |
| P | 108 | 0 | 9e348c24ea13305af630373a984889cf519ff5ae0081e3b601636c06217fc71c | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/UnitaryIsomOfIsometry.lean` |
| P | 167 | 0 | 681fe1808ebf63b6124389b71462684527318c8126ad1eb465c43643d2ee187c | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RightMultiplicationEulerProduct.lean` |
| P | 23 | 0 | 756ee07291180fe25c65802eef1a17c1071fd81ab6a1357023d4059bb6d92667 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LinearChangeEulerProduct.lean` |
| P | 8 | 0 | 0b4c386dc8213a752085b9f0b12a8d8340527512a8a0aa682b7cbb052c97efce | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelWeilMeasureRankOne.lean` |
| P | 145 | 0 | 8aba789a559e85f7c9e8ea82cc9a230d8da627c6ae8c58722f60aa4a2d3071c5 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarMapLinearScalingByDeterminant.lean` |
| P | 120 | 0 | 6cad4fb8abeeb8f4553cfbab08f42411a1bab7d8e34503b0cd107c6b742ae627 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GlobalUnitScalingHaarProductFormula.lean` |
| P | 98 | 0 | 005d95f7628ad162172cae71e62d5f5fde556fa42e58d8ce7ef2ac765bda77a4 | `CompanionTheory/AutomorphicTheory/ThetaDilations/SwOne.lean` |
| P | 173 | 0 | 625ad70661b5ec55f03ce6b7bed91ac13c98aa58aca4e03acc85579d30917acb | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/UnitaryActionEulerProduct.lean` |
| P | 343 | 0 | 32041c29b395a92a3cba682cd2a0f3ad67476dc843d2f1d37fe1e01cfe427d96 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianMatrixEulerProduct.lean` |
| P | 374 | 0 | 4dc9df7393d0b1f747a6dc631e4cb7eb1a2e002bf13fd8f7b22da15375ae94da | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarFundamentalDomainOrthogonalSum.lean` |
| P | 38 | 0 | 2e5eb21c770a8f8aabb262644bb9a28e313e5b00fecce17a0d1e677970d283a9 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensityBlockOneSum.lean` |
| P | 38 | 0 | 14382dbcaccd879b8ec8c7b72667a0f55062ebdd58b7fb8d4c25f1f49e2b86c5 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/WittExtensionArtinianRing.lean` |
| P | 52 | 0 | 9c468a18ea7c94b3e47a00f1a19a4ad1174ac316d32be63789758b27b949050b | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/IsFibreFamilyTransport.lean` |
| P | 10 | 0 | ecff7062d831df1747d26e855cc25f51ac66d28c21e1f0b0f094a78450e106b4 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresScaling.lean` |
| P | 58 | 0 | 649f02ca71e9b64c35d812017161a8fe4bdd1861c6b6587ce3b5656a7e0bb04c | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresUniqueAe.lean` |
| P | 145 | 0 | ca42aefd49ac0df164ae80f3b18064c061a3c453d8e28c410f8fd4ff89ebc354 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/DisintegrationDensityExists.lean` |
| P | 95 | 0 | 1044c4c97af1204a507593d15180a9a6600357d4bf79e16cea2596ccf30b7648 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarFundamentalDomainRankOneDensity.lean` |
| P | 104 | 0 | 68e4587f86c140e8c8c39b76cfcf918a5761659d7210dd7a1b35756fed84ca8f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/EulerProductMeasureIntegral.lean` |
| P | 246 | 0 | 7fc6baeed57978445db34990b0c2aa8b79b9dcadca50f811fc0c6f41a3652fb1 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensitiesBoundedAlmostAll.lean` |
| P | 362 | 0 | 7d0db7bace02912fb79b66a9f2d34b633c573cc206d3d21bd19868f45142f78a | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RankOneLocalDensitiesProductConverges.lean` |
| P | 153 | 0 | 4cf526e29d7709594187fcd5fc32379243733ff420825ff99060822429b15b6b | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/QuotientMeasureTower.lean` |
| P | 293 | 0 | 6444b0b33001ef0031d7437712717ef08313c6969172dbcfca829622b6ea2b06 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/WittExtensionGlobal.lean` |
| P | 307 | 0 | 9f2018c7a6d37cf319b9d3a9ff295960f6316398c939f97aa593a4ef5bd0fda6 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalRankOneDensityUniformizerPower.lean` |
| P | 212 | 0 | ec6219a269a658907e3dadc48b49accbdd7b8757705f73740e61b438d057bede | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RankOneLocalDensityAlmostAll.lean` |
| P | 11 | 0 | 5a615e2bf4b69c90fcf7732dabcebdecace4731db1d71562a530825e9c8cfadf | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/LocalMassSeries/HermitianRankOneLocalVolume.lean` |
| P | 70 | 0 | 4d2ea8b448e8ce8dd38ac1c0729611b4f985e4003e140645b69542a811210780 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalGramFiberMeasuresAgreeAlmostAll.lean` |
| P | 171 | 0 | 9d2c2a438714a3bee977ca5ff9bba592c7f374e31c79117ddef862dc3e079149 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensitiesCongruentTargetAlmostAll.lean` |
| P | 224 | 0 | 7ed85cfe8aba6538ff047846e8310b1d54036995ea385421681fa7d6815be3dd | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalDensitiesBlockOneAlmostAll.lean` |
| P | 428 | 0 | b6ef38a4566a6ca45e54648b02d56eed0ce8a037232e2c9973b0761dfd60b9ab | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalQuadraticDensityBoundNonzero.lean` |
| P | 288 | 0 | a3676fdac0a2332e03abbae318a6b1d45947e9c4938d90cbb8c3d5fcf7d75169 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalQuadraticDensityNearOne.lean` |
| P | 299 | 0 | eec075a1ae089f34ec4271e97df48336e0bc754aa42e1cf1ed2bc58fb5f65ba6 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/PrimitiveVectorQuadraticLevelMeasure.lean` |
| P | 154 | 0 | 93be7ba3882318d7ac4e0dd3c6ecfaca589b8b36f229a1ba6f72564c0821a0d3 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/FiniteFieldQuadraticFormPointCount.lean` |
| P | 215 | 0 | 3081094638b9e80b2728d753d61da59443513f9bfdf83aa848045c6da935357a | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalHaarQuadraticSubstitutionInvariant.lean` |
| P | 113 | 0 | 4ca30f309dc86b36ad0f5e1c5fc5dcf06a67fcf07dd00f68281a6e9a05aef30f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/StandardLocalHaarProperties.lean` |
| P | 90 | 0 | b5f8840cd6f70d97f47e347aa745e05dc2b060fce866b5189e7127605f6ee37b | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/CompletionIsLocalRing.lean` |
| P | 40 | 0 | dccda2144e3e925f5dd99b8ff140a8655a4caa7b2050690ae6681a2ff3fe4f0e | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarMeasureProdOfAddGroups.lean` |
| P | 174 | 0 | 49b278a96a96d13338177109fbc10a0d03de94ae10cf71e685b719027e7cdda5 | `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsResidueEqZeroIff.lean` |
| P | 108 | 0 | 1835dd15f82dbc921e0ce6345dc06712b4ea71fdf8a3b76cae604d2c246eab35 | `GroundTheory/GlobalFields/LocalAtPlace.lean` |
| P | 113 | 0 | 868770cc161d255389e6e7251c6bbf72996f3a2c63cf38e27b3e34f1eb2bc988 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductInvariance.lean` |
| P | 105 | 0 | eb7ef45f8469c9e7aed2926dbf9d57a9e377e17d1884dbf3393b18ee303a1f40 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductMeasurable.lean` |
| P | 101 | 0 | 38a40632fb2eedfe72eda02685a97115445156c3f13891a8fe83175a168dafbe | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductIntegral.lean` |
| P | 85 | 0 | ea873cf4e67e45cd99df8381d8a1f644a5f7360ab042f46025ba90064966e18b | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductSupport.lean` |
| P | 81 | 0 | b974fff883bcdc91a739dd9bf6848e0bfe0514758f39ae9dbdd790263b7ebf9d | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductNormalization.lean` |
| P | 75 | 0 | c17ed823c8c73239c2890b223f5567b6158a69def9918db5a1ea11b22f1ed6df | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductDisintegration.lean` |
| P | 153 | 0 | 43c254f1d10703a1fa35b50adf5e86d61f192fdd989cdb832350b5fb6e623070 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductFubini.lean` |
| P | 148 | 0 | 9e6bdf4f18180e5ac9ba525ccb51dbfc461ae4ee5f3f80be59f00824fa116a7f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductScaling.lean` |
| P | 231 | 0 | b92b500cb080c6a7fc8abb8cc0dd9da6ea5cfad028281a576d1921c9fbe7d8a7 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductUnfold.lean` |
| P | 155 | 0 | 9b541682d38f854de9cfebacf6d5cf481adda0259d51fd3bd9efced95d684f40 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductFold.lean` |
| P | 128 | 0 | 1c9d6a6647c1b75c8199e79fd8cd3110ca78d5cad5bf243a91aaf6750fa850aa | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductDensity.lean` |
| P | 233 | 0 | fe34af557142ae8a6c5a36eac1d3ec79660b5fc005fb1a3fd57d43f604ddfbae | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductPushforward.lean` |
| P | 231 | 0 | 10d4ce8d6a7c04a581209e3efe8c488bf217bf9318f724caa3b5dcd48a60572f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductUniqueness.lean` |
| P | 22 | 0 | 1fbd8ababef8456531f0c4f2fbc083265bb0340f84dd594a9495110d2279f0a5 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberConsProductRecursion.lean` |
| P | 82 | 0 | da946399940838af80c3733e070ee1d23e385575af0737f3d42db88739e63651 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasureConsProduct.lean` |
| P | 44 | 0 | 0d56de76ec75c5920a670da2b51c313c6a51e983370f0baec1f88a6734f135e7 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalUnitsContinuousSquareRoot.lean` |
| P | 129 | 0 | 152c1f7adf29d3651793e4b81d7ce5e33031bb844d976e2abcfd22b74616acd2 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RankOneFiberMeasureBlockExtension.lean` |
| P | 110 | 0 | 99ab69dcf639b59487ddd2cc3ab1a7f4c8f4fb98795b2db4280811c79e7e12e2 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GermFormPulledBackCombinationsExpandMonomials.lean` |
| P | 176 | 0 | d8e3069a46f47405f316807976c6a2546f32907ea87ddaf4f1f3ea614e172d1a | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresIntegralFormula.lean` |
| P | 65 | 0 | 794371406cf259fcceab52ca82f0491a036615449a95262b61bec2ed2944f68f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarModularCharacterOfContinuousAction.lean` |
| P | 245 | 0 | efab166735fd9f89bd98ff807e1cb2b8360f3786dae57e4cd6f960cd62d9243d | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/DisintegrationDensityUnique.lean` |
| P | 212 | 0 | 9e8ed4d2a7349f51a2602c8eac169c009741eb56dd8d9863629ba52d4305f766 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/DisintegrationDensityContinuous.lean` |
| P | 152 | 0 | f670f3f97e968c0b7906f399abb73b50f3f2ded6958d397e67d44a2a7b47ae3e | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresSupport.lean` |
| P | 83 | 0 | fe87c00225454657863b9225016bd24cc926bfa18084f813daee9b83f990a06a | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramRightActionIdentities.lean` |
| P | 62 | 0 | cd7bf0bfc07a256e437b30f66047d49c4da395d0858414e04fa04e5265edd01d | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresInvariant.lean` |
| P | 51 | 0 | 5949cac61f8a0a2d25c52c9076579cd9a3c2012bfb736eb98214d5b270eb4802 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresTransitivity.lean` |
| P | 75 | 0 | 7f974cca5b48758fa6eda4e4035d64255d17be8f877be3a457729b1abc6a3bff | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/UnitaryActionPreservesHaarLocal.lean` |
| P | 73 | 0 | e97b1990104e221b9be2d2f91a2e35c6e2d712d55bb63659193f227988524d92 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/AdelicUnitaryGroupLocallyCompact.lean` |
| P | 146 | 0 | d16c30b27cb27018c1634beede0ea3bcd9b44be1cd144323db64fe4739a5a5ec | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/TensorInvolutionAlgebraProperties.lean` |
| P | 108 | 0 | 10029a2053b29c3ede76004d6d220cb8ab48851d8b3d6796672b749542fd97e0 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/MapMulVecEqSmul.lean` |
| P | 66 | 0 | 7563527cee2ad2c38f5ec77d4ec261a83626d4557524574321599f62fe143e8f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/MapMulEqOfNormOne.lean` |
| P | 108 | 0 | ac3b2c8f050f179fe0755207947a946884325c1bf076ff422f1815b127391e81 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/MatrixTransvectionDiagonalDecomposition.lean` |
| P | 75 | 0 | a6e2d5eb683dea3a53cda37938ad877e06620f844e7c654179d4d21c25b2d4cb | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HaarInvariantUnderTransvection.lean` |
| P | 125 | 0 | ecaa78e1c04c9a0bbecf30acacac6e079ea27af32be74e693c813d62e4e96069 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/GramFiberMeasuresContinuity.lean` |
| P | 42 | 0 | 77da50b3aae314047aad3efd6e4f20ae32577f912300d2fdbdee10056554c936 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianLocalContinuousCongruenceSection.lean` |
| P | 348 | 0 | 74b05002b2c93a8b73069c3dc1d5db8d162bc9941333021d9013d615a9ad2b63 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianOrbitLocalSectionSubgroup.lean` |
| P | 320 | 0 | 5058d5375f33aa04d42f50c3caa1ed012bf29feab94dc392fbd596ada7ef6957 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianOpenChartDiagonalUnipotent.lean` |
| P | 32 | 0 | 4c0ce9af794dbb9de67214f7f9746073fb42fbd23411312cf3e0cd5fb320805c | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalHermitianDiagonalizationUnits.lean` |
| P | 170 | 0 | 7a3005a6e5d476a3449a8bb1eecd160fc61633483406a6ed9cf647bddb4ba7b4 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianUnitFormDiagonalizes.lean` |
| P | 167 | 0 | 6a196d253537c433faa13769b6ab44600229f947954c24ee88752d6393d0e8b4 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/HermitianUnitFormRepresentsUnit.lean` |
| P | 98 | 0 | 755d9be86753b3f97224613df2450ab6abfd7a0444b510d9ed528d91a3339959 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/CoordinatePolynomialsFormMemKernelDifferential.lean` |
| P | 751 | 0 | 1a4fdf52cb17d00d432503e8a29b3454fe67a4e60e6367626b21a35aed1bd394 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsUniqueIdeleOfLinearEquivQuotientLocal.lean` |
| P | 32 | 0 | baa430a384a4bf52f057e6045f5b066a6eb0a61eb431fc934abd49915847507f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ValuationAlgebraMapEqCount.lean` |
| P | 876 | 0 | cb6d8494d05c1769f9886a6b1b06a0e8379729d77c53889951437849f0403e20 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FiniteResidueFieldAdicCompletionIntegers.lean` |
| P | 21 | 0 | fc84985c2fbeee62f8b250af7e19de67286a81e40eaa4776dfb01ed6264d32bb | `Development/AbelianVarietyTheory/PublishedTheorems/Landherr₂/ExistsNormTensor.lean` |
| P | 309 | 0 | 30fdc5a4fc81f0cd517cb13ad3549cf3aa950d2f7c24d0f1f7299e9ce1feb6d6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsEqTransposeMulMapOfIdempotent.lean` |
| P | 386 | 0 | aed84f4835374297541dd3199b88293df1e310c64798619d8e6ea5f1bc968e3a | `Development/AbelianVarietyTheory/Proofs/HermitianTraceForms/TraceFormDualOneTraceFormDual.lean` |
| P | 510 | 0 | 6dc41d2089705a1b93c0bd9937f0678ae09ab8f1792425ad385fc16355c15479 | `Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsAbsoluteValueOfIsDiscreteValuationRing.lean` |
| P | 530 | 0 | 9d5a77cab8eab92d917b571cf90076027a2de0ee0c393ae562bb3b14a80f78ad | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/MemIffForallMemLocalizeRingOfIntegers.lean` |
| P | 24 | 0 | a03466b7ca94dd6aaad71f6abd4fd8d25573c179052443d04ea1cc662549e4be | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/BinaryFormUniversal.lean` |
| P | 45 | 0 | 1ce68205972df274eb2ac50a3910051e9945c54dce8fb1583b87073b44d6947f | `Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/PowLeComapMapPow.lean` |
| P | 378 | 0 | 73632eecf4acb7a117f8a2d89e174c06541eb1e96cb295e4a956295a6e83d1b6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIsUnitFormSelfOfNotMem.lean` |
| P | 323 | 0 | c20e19e900404fb876cb33daf12a883ad850dc146bc3479c5a41138250c0047c | `Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/AlgebraMapNormOfBasisOneSqrt.lean` |
| P | 98 | 0 | b5543e82bfbedc1b0cac85acd878d315929b17196a62c7d56d9b8ff8a119e6c4 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/IsHolPeriods.lean` |
| P | 110 | 0 | f94354ab55b4d03594157226b5e9521728a1b2b1f7c9f474cc6a2bfbfbe76110 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/Signature.lean` |
| P | 107 | 0 | a8f309c4d273137d2068be6d17c6f156f4057728388813a81c3e7b9feb5a4d66 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/HermitianTraceFormVanishing.lean` |
| P | 122 | 0 | 21c58e2054165002f18e14413569eb50a8e2b2279594d1a270a7e28e36f77a4f | `ReciprocityTheory/SemistableReduction/TorsionNonvanishStatement.lean` |
| P | 860 | 0 | 4d992e14b8fe9dfc5823f6cdad97d9ff45525572c157e1dc248d098e46adfe68 | `Development/AbelianVarietyTheory/Definitions/QuasicoherentCohomology/MemSaturatedOrderIsoSubspaceSpanSymmApply.lean` |
| P | 34 | 0 | 1b1d43962af1b407a112bd6c6b231196a307cb793392b0239bd91b582c61b311 | `Lemmata/GeneralBFactAltForm/Imports.lean` |
| P | 30 | 0 | 28c22100a1d47845e8ba921242cee86a80edf7715cea95aebf20fed828ee0df8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/ThetaUnifAV.lean` |
| P | 138 | 0 | e012f9cde57d62bef5f654e35453822da210704b0276cc8837dd550f4ce80dfd | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/Clauses.lean` |
| P | 184 | 0 | f8ac842ed19befee9163c542e5872e798fcdd98ef1faaa006f14c07d94cdf38e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FundamentalDomainPointBound.lean` |
| P | 99 | 0 | 81b1b93f3e0ca4f1678cad027d24f10f7d352ad82c793f711a814fcfee58cbc0 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/PushInvertible.lean` |
| P | 111 | 0 | 566e6028443cf9eb94935b8a9d575fa4cdadb17c2496ac6b8e57ecec96d4bb27 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/IsLieBasis.lean` |
| P | 87 | 0 | 5b3ea5a859c5e7ba006378833bffcd1c01b2e941759149baa7e484e8a289f47c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ModerateCoefficientPositivity.lean` |
| P | 18 | 0 | 406ccff3900c98585ef75b4ec1fa95cd58d84c47b3ecc6f140203bd6a73dfb65 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CoveringRadiusStatement.lean` |
| P | 137 | 0 | fa141c796a08b11de2239169b01230d9527924e737330a9384dc89c0b884010c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/TwoWeightEqOneAddRoot.lean` |
| P | 160 | 0 | d5adf46865d7d95478a653812daa472b26bde6a4803e2a2fd3886eb763b557c7 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/ThickTransComp.lean` |
| P | 32 | 0 | b8f6e422e1c9c407eb24601e53b45d7a0e32c8892ee1a39ae124ee16498b8bf6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/IsGrpPullback.lean` |
| P | 37 | 0 | 604f75b3ea7c92e6e2e6113088812bf419551d79b0dd5d16f15ec2fc23f57752 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/ConstGen.lean` |
| P | 57 | 0 | dbbe3823fe6c35a66de02299b4dcca746b0e33ee543edc553ab9b7c99f2252c8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/NonzeroLocus.lean` |
| P | 26 | 0 | 7606229d8ff5fc809c3cd3b043518b3df37d836ac86752b930fbee2f55d24b2b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/IsCompletedStrictHens.lean` |
| P | 37 | 0 | 291eead12e40bd91a1fac8b9c22ca652d2cb1c4e20f8d42dd68b7b83067fd815 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/AbelianSchemeQuotients/IsAbelianScheme.lean` |
| P | 167 | 0 | 1405ac3fce0921f9ff7d34b39fccb0d23bea0d710c3eafb5b04b35f9cbcbf2fa | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/CubicalStructures/CubicalPullBaseChangeSt.lean` |
| P | 143 | 0 | 3f4a79e73c8bde077e61d012703bd77eee5a3334be7264faee29d6e17a72ce79 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/CubicalStructures/CubeSymmetricSwapFirst.lean` |
| P | 41 | 0 | 0b618bbcd8b6b294e8420b6857414230bc9567e84c41f45cbf2cc68ca137464d | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/SplitTori/SplitTorusAff.lean` |
| P | 94 | 0 | c5a7bf794d89e8a18f242ed88d1f196badd8b4714724c4d400259c0685f46bac | `CompanionTheory/SpectralGeometry/CountingDefinitions/AdelicEulerProducts/IsEulerProd.lean` |
| P | 8 | 0 | 7c7172c3dd344bcf8eac33de21ef49a585d1fc991775443287c06f4e01ebc5cf | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/TensorLocallyCompactRingStatement.lean` |
| P | 130 | 0 | dd4317377cdf04ee29caed0bbf4a6ae3632dbd5d6ad6a0ed2fd8f95180595203 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IsUnitHermOfDet.lean` |
| P | 8 | 0 | 91cf02c403fde8aa28b5e19febb6dac9d6e981325d0820acd067c827832bf65d | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/CoordinateHaarMeasureStatement.lean` |
| P | 110 | 0 | d8997f8036cf2475c76c32df62cdad8933e7409069ed58d5181600ab564c55a4 | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/StageData.lean` |
| P | 62 | 0 | dd2a643a3e4bbb04a7cfd3ed1788015c4e0eb66d05a0a4a513c36dd220a69d6f | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/TensorLocallyCompactRing.lean` |
| P | 235 | 0 | 68ff3918b6288929b8da240d1fc8096db577e3a30ca04ee9dbb2b70d5c5219ad | `CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/CoordinateHaarMeasure.lean` |
| P | 33 | 0 | 468c0eb43c006390354360c126ae8cd8db950dd1ec1b3639ab50cb6d6a3a5896 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaPartD.lean` |
| P | 40 | 0 | eb55278519a85f86c57a1abc450d044837ba6e0334dc1b7a1e2fa1855aeef20d | `Formalism/UnipotentAdelicQuotients/SiegelWeilUnitaryConvergent.lean` |
| P | 57 | 0 | 5d7b0548cfb051c5464effb2524b232a202fbf1034c253ab06e4d2081f71ffd9 | `Development/WeilBound/CoreStatements/TemperedRepresentationTheory/WeilSiegelTheta/BigCellDefs.lean` |
| P | 85 | 0 | 7481101fded6c289278b44b5129c597bf8599c24139d14003ebf4fcacbae4d83 | `Development/AbelianVarietyTheory/PublishedTheorems/GlobalTheta/IsSchwartzBruhatOfProd.lean` |
| P | 215 | 0 | cb3d29ccf6a1e7252c2541938f9c435c5ab1167f0976873961e550404d9284e9 | `Formalism/UnipotentAdelicQuotients/SWXSDefs.lean` |
| P | 59 | 0 | 0157d78949d735275f2471ccb1a494933b66b697c580362161d7b8e49f35e2cc | `Development/WeilBound/CoreStatements/TemperedRepresentationTheory/WeilSiegelTheta/ThetaOrbits.lean` |
| P | 109 | 0 | 639ad68bf9485ef4ae06147b6fd893d9b1809258eb3439197b9eae8b53c548dd | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/DensInfTR.lean` |
| P | 43 | 0 | cdb53ec2bb69eb3ed229eef4eacd25fbf2ba1fcfd407ab48cb6e30206310e987 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FundamentalDomainUnitaryAdelicExistsMeasureEq.lean` |
| P | 171 | 0 | 22cc53a32252cd46ed0dfeac82f268ae60c8fe1216a42229d6d12fd1f1b3dac5 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteVolumeAdelicUnitaryQuotient.lean` |
| P | 30 | 0 | 41c74117172b85ae718e5d6686954f793cc52e0909ff5a33b7981ab9517c7823 | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/DensInfSS.lean` |
| P | 8 | 0 | 25e395d5697822a695d0e0a1feefce60cbd443586aaecbcc8796875444feb5bf | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CompletedLatticeStabilizerCompactOpenStatement.lean` |
| P | 8 | 0 | 2fd25e7566d540a7a74cf46cd826f99289d5d889acf06d495f40fc9f087831a5 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteClassSetHermitianUnitaryOpenLevelStatement.lean` |
| P | 8 | 0 | 44b2d81cdf60581f2d3d62c2beff748c25542473646782518bc26d7c78add423 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteCovolumeLatticeStabiliserUnitaryRealPointsStatement.lean` |
| P | 94 | 0 | 2e78442aa46fbb84bf18df633b19949b371193ef303d87760288ffd5f5ec4eaa | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsAdelicSplit.lean` |
| P | 175 | 0 | 9e563ed9f01df4d2c3ff9d3aa7ab3e8bd491f7803d23c9e2c123a6d1023d1f9d | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/ExistsLatticeRationalVectorsInAdelicTranslate.lean` |
| P | 114 | 0 | 887e4fef03a182347c1637caefa11a2102c7a33770eb770ade0715fa44c46b06 | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/LcscAdelicUnitaryGroup.lean` |
| P | 224 | 0 | e12fe2520c7ef59e4b42bff3fafedd85f0ede39fcadbed202980f83fcf3daf0e | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CompletedLatticeStabilizerCompactOpen.lean` |
| P | 319 | 0 | 430039bec1a2b71a6bf0c77bf3a7544746348db30a1f9f79b0bb1d9e1fc2c24d | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteClassSetHermitianUnitaryOpenLevel.lean` |
| P | 81 | 0 | 3a9bbeda3dd6782ada22f89f23735207cf69df2a3809882f987e12be45e74555 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteCovolumeLatticeStabiliserUnitaryRealPoints.lean` |
| P | 122 | 0 | 6a90a691d80d381073dbdad13e2a453ffdf4e091b0a5f24f6c1e810a0c40fb39 | `Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsFiniteUnitaryClassesOfDualEqSmul.lean` |
| P | 134 | 0 | 0903f8268ef52067d619c73f466ec4642ee360ebde0d415a6a99e731c5f37011 | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/IsOpenNsmulAdelicCompletionOfVectorSet.lean` |
| P | 84 | 0 | e176d9fe1de8fdac2f427bc058b432cc71cd42ba42aee4078829650b4021945b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsCompactAdeleRingModNumberField.lean` |
| P | 17 | 0 | 8eb22c5dd5643e9b9ae2033625678218424f5a2d2b1ed5eb01ef6c81b41496ab | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsLeGramEqSgn.lean` |
| P | 41 | 0 | ebd83a167c6a568e619b094e46c27cac5010d749569c4e69b33de11a7520ee2a | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/IsIntegralConj.lean` |
| P | 415 | 0 | 69d4acf0763986d5aa508daa1c213eb93eb7a88fb79ba4a655a7e8cec2eb9bb7 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsBoundOrthonormalFrame.lean` |
| P | 198 | 0 | 171c8b05d68776a0dba760ca01dbafb9b4210e6ed9364a209f11bda1e780d482 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsDataLattice.lean` |
| P | 177 | 0 | 1e181ace6032259c301d0934d13f4845d17976011c57b1eb0a530e4e5adb7c34 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteCovolumeRealPoints.lean` |
| P | 184 | 0 | 925fb7d301c2b43a434519c6114acf074f9d934abd9565e27232768b219b1a77 | `Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsFiniteRepresentatives.lean` |
| P | 316 | 0 | 98494717eb2b3d016856f37baeec9d95d6ce25e888f50c543700c99f610e77e7 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/WeightedSupDriftOnOrthonormalFrames.lean` |
| P | 189 | 0 | 0bad6b8a845cadb0762a6b046a4d511f6e068c28cf3d61510f61c28eb9f581f5 | `Development/AbelianVarietyTheory/PublishedTheorems/AdelicLattices₂/ExistsFiniteOrthogonalLengths.lean` |
| P | 72 | 0 | c81dac6a448b18a85d14e417605dcaf46dd5a349b434de6ef2e23b4dd2abcc97 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/WeightedHeightSupDriftOrthonormalFrames.lean` |
| P | 74 | 0 | 3949d23871855afd49fcb963961d6e9c03d4f5f070087f670f0b44993e7fa84e | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsDriftFunctionOrthonormalHermitianFrames.lean` |
| P | 140 | 0 | 29e9bb353cde0944e89ea17864991595186a23b25c2c7f792a9421e208754d79 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsDriftFunctionRealUnitaryGroup.lean` |
| P | 24 | 0 | 60acf263d0406ef0a27f7af24338731ce98c53fa5866a3b981d7de3ee9500df7 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetInequalitiesClosedForms.lean` |
| P | 45 | 0 | 524d09348ae60c27bac21fd1aa43d0cfc1705847eb7284bcf5a8afe49ced172f | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetContraction.lean` |
| P | 57 | 0 | 03293a12e7f2baf2ee78774660fd20ac96e8db579b5e56f05d9993bcb677c3fd | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsRpowNegSumLeOfSumLog.lean` |
| P | 152 | 0 | 258cfb5d3c20865ab9f88e97414f0a9ef26bf5a6a106088cff426a3abe0589c0 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/UniformLogExpansionOfPointwise.lean` |
| P | 57 | 0 | 1202f4059e0bccaaaa5869f26f0379618ef3a76cc491960f074088f095bae6ea | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/OffDiagonalMatrixUnitsIrreducible.lean` |
| P | 173 | 0 | 433279509c705a3fac910a434da3ed9979e3d182148789e5f9b1e4cbeef1d1bf | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsFiniteSymmetricIrreducibleRotations.lean` |
| P | 102 | 0 | a37e0c69265c7a5aa39456a9395ac3a1c81ec9a921ecac50c7a9177c4aec25fe | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetRePosIffInjective.lean` |
| P | 67 | 0 | 597e7b179885b01919d8ba0036a3c6e44867556dec877ebfbe4b17c9425bcdf8 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetCauchySchwarzOfDetMono.lean` |
| P | 94 | 0 | 6923667d52c03d213f96265949edce9ae99f9a07b34dab2fe5bf634b2e998d28 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsDetAddEqDetMulDetOneAdd.lean` |
| P | 142 | 0 | 158564a2764921a1496b6426ca16367e06efc1fe04054b0acd60f7108638b0e7 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetFromColsEqZero.lean` |
| P | 51 | 0 | 76cc7d792d7f34d4c2c5e7b9f137c6f30267bc2f8eb1b47ce8a9eb1099048386 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsScalarSubPosSemidef.lean` |
| P | 63 | 0 | 430c9a03f2fd184437eb1eb6d5de951da5c832aab3952e01007ce0e1ac459a2f | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetReNonneg.lean` |
| P | 65 | 0 | e63d89087ef1c5450b46e1e18f0315bf3f304f8c34b89a1eba9373df5245eb81 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/HeightRpowNegDistortionContraction.lean` |
| P | 33 | 0 | ab7b7962f386192d2e67521375fa4e6de6416347b4b6fa6ec70d4b335dd796a1 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsSubspaceHeightGramDeterminant.lean` |
| P | 59 | 0 | 34f1494feab2440a4d0696c8d1f706bf32346bb945d8f7ba6176da7747a5a6e1 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsPosLeLatticeHeightAtFrame.lean` |
| P | 87 | 0 | 69e75829b993e5a44ff05c39ef39d7abdde95ca675cd5341cbfb26c9a8d71ad8 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/LatticeHeightUpdateFrameComponent.lean` |
| P | 83 | 0 | 097ae71dbb95792f99dde7887fcf679ef6b7322cdad02d929f68d94fcf78219d | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsPosLeLatticeHeightBotTop.lean` |
| P | 9 | 0 | 574839e3df5a82f1b799fe97e98555e7881a9c0fde6f44b141c018b2c8828114 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsSubspaceHeightGramDeterminantStatement.lean` |
| P | 9 | 0 | aaa57f4eba027bc59d291dab85512d09c1d0c5c5497bdf34e537269e42e1773d | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsPosLeLatticeHeightAtFrameStatement.lean` |
| P | 9 | 0 | b7597c6434fd4c902986dab83176d80f88cca88f24de976742279cc7ce309864 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/LatticeHeightUpdateFrameComponentStatement.lean` |
| P | 9 | 0 | 8687b6d81d032455a7d9145185b39465bb2fb44604f70daa7d16e6ec79ee1eec | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsPosLeLatticeHeightBotTopStatement.lean` |
| P | 33 | 0 | 982e68539d8739a88358dc8be3dac16bedbc0b3e81cc04d74ed4e186f681e836 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RelIndexSupMulRelIndexInfSame.lean` |
| P | 48 | 0 | 9cf314ec9d812aacdfb4313a34067b5fa89728b3bd28fb376dd97980090d291b | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RelIndexSpanNeZero.lean` |
| P | 41 | 0 | 2f710160e874a512a4a8717aa91c8b7d09668ad1655e8dceef141e379c345415 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RelIndexIntegralSpanSupermultiplicative.lean` |
| P | 42 | 0 | 4d7a69e78a4f2ddcb4eb735ee27050b3dd443a8c9837eaed7fc0e1525ab4b039 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/SpanImageInfSpanImageOfLinearIndependent.lean` |
| P | 9 | 0 | 45ce9a779e89eea4852576820b18633dff9188110bad9b93e09a42e383cfe48c | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RelIndexIntegralSpanSupermultiplicativeStatement.lean` |
| P | 25 | 0 | d59f17ab087d573b7cb1d275d8b6c89565557d0d07e8b8893fcb78626c1533fc | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsBasisMem.lean` |
| P | 76 | 0 | 503ffc4eb487bf34e7849f8bdd3deb4e70ab4b431bd9f5b89113ea122fed677b | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetDivIndexEqOfSpanEq.lean` |
| P | 169 | 0 | b85d70e8db91b08418cf5e2a51128b3d98c9cec55c26661e861325ad6be7b3b4 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetMul.lean` |
| P | 9 | 0 | 735f18c8e34d06f4c6b9109698d164c362fc27f87c8a77f4decb403664255047 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/GramDetDivIndexEqOfSpanEqStatement.lean` |
| P | 29 | 0 | 03b4ad92ad361865b94e1a3cff11ad11dbb42cdc4d2a4b44c5fd8c68fa51d1c6 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/LatDen.lean` |
| P | 46 | 0 | 5c8b3d4dd04af43ac4ca078c23045ee276ba0ffcb8736b1650e05fd5b424d1b7 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/AbsNormEqProdCmTypeSq.lean` |
| P | 41 | 0 | cca3ed8147c7436daf9104d969f7fe3baa024037eda3d2010eba27efcf468507 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/IndexRangeMulVecLinEqAbsNormDet.lean` |
| P | 32 | 0 | 702da072ef48589f8c302f3229ed92040f6405b9ccfc0a1a3d8fe8b9447e2a54 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsMaximalMinorNeZeroOfLinearIndependent.lean` |
| P | 30 | 0 | b235c1b37935cda9f3e364752d2d84f457115a0f29fb9f54806a93c7be11be49 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/NormDetSubmatrixSqLeDetGram.lean` |
| P | 85 | 0 | d12b854d6252f1ae1be312498ba88f38fe686aaad761b0b2e61a458db287c699 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RelIndexSpanLeNormMinor.lean` |
| P | 98 | 0 | e1dd017449389ee35cfea6ef8bef8fc4e1f3c57f806a9a38637b77ec9ceafcaa | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsIntMulIntegral.lean` |
| P | 57 | 0 | 9d22abfef4fb892874de6c12f4fca8804074a05a5b3a7f35828cb46c89f5f591 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsBasisAdaptedTwoSubspaces.lean` |
| P | 36 | 0 | 7aa3addf0384e9c58b4a06cd27a70a94fb5c2fcfd71f3648c76fef23afe51326 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsBasisAdaptedMem.lean` |
| P | 33 | 0 | ae8ef589d586651091534e765a1ae8c002d664ca5046ada5243440027ee6accc | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsIntMulMem.lean` |
| P | 30 | 0 | c898f9867fb8a848957664684965a6f79e3cd5b28195e24f2e077c76f0597bc7 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/LatticeHeightContinuousOnFrames.lean` |
| P | 9 | 0 | b4ebd082a30c2492bd1a9aee1d79721bae3d504161d789a0158ac7b3502c6b30 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/LatticeHeightContinuousOnFramesStatement.lean` |
| P | 42 | 0 | b4cdafa21aa5b8bbeb7ba147ed253664e478da0b5f398bade77981d3a1c90399 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsIsLUBHeightRpowLowerSemicontinuousOn.lean` |
| P | 91 | 0 | f6a16e5f624e6071c6f2a3c940337aa13c39b3651fea1a5b7b43d7a8c04d4886 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/FirstMinimumLowerOfLineHeights.lean` |
| P | 9 | 0 | 3b4d5af7cb4f502c8456eb857f3fcf6eb2f33770d733fa768729c297b8befa89 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/FirstMinimumLowerOfLineHeightsStatement.lean` |
| P | 78 | 0 | 9bd3fe47a08792007a088d55d792fe35604926b241edc7b63c2ce0973a0a6db9 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/MajorantEqSumNormSqOrthonormalFrame.lean` |
| P | 9 | 0 | 17137e436a8219ea51cb1c4d88e659dd43416c45c68202956e157c4ee94008b8 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/MajorantEqSumNormSqOrthonormalFrameStatement.lean` |
| P | 39 | 0 | ed649e145bc8f62c4a689e13e72f9b00e9dc5f70fb4bfdad5e5547adbdd64374 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/CompactModLatticeStabiliserOfLeFirstMinimum.lean` |
| P | 9 | 0 | af492a3a4b716c041443211a4698fe0fd31f5824a5530384f21dca823f06a892 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/CompactModLatticeStabiliserOfLeFirstMinimumStatement.lean` |
| P | 13 | 0 | dd4303162a181f502c4ef2a13510ea5f9345ca929017be99019159514ec1383b | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsUnitaryElemOfIsUStab.lean` |
| P | 33 | 0 | 2682b837ebd70cb245aa28a99f6dbad6c628c983f4a5f9e36dce24ae18fd1c49 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/IsCompactOrthBounded.lean` |
| P | 34 | 0 | 6bd97d67c5a450b2e513e9ceb7b445e91a8c82c861b97e234f654f5ff629e7e3 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsStabiliserImageSubgroup.lean` |
| P | 49 | 0 | f517d892bb30e1967271d1003b2e5864589d3e1447832ece5f47acfb939f517c | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsBoundOrthonormalFrameMahler.lean` |
| P | 9 | 0 | 99ac82072ad066818cb20394b07b4887ba4af4e976703bbb5e3aa2b99fd07cbd | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsBoundOrthonormalFrameMahlerStatement.lean` |
| P | 74 | 0 | ddcb282ca23bb1e814c7497957c91e0a0ac0e13d688f456a5e4c017e6fd91b1a | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/ExistsContinuousGramSchmidt.lean` |
| P | 101 | 0 | daf6c254979e597855ca13c26ea0afc0e959804e9d1e5c3ca7407a9c43378dd4 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/UpperTriangularPreservesDiagonalIff.lean` |
| P | 579 | 0 | 1c2c110043abdcb49783ac020ac30b169c9ae0aef23c86ca0dc48d51f1bd213d | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/MahlerCompactness.lean` |
| P | 154 | 0 | 236b0861ca593724d0ac854698f5d0f159cec61aad65c2b066a3b5bb129c8008 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/HermitianLatticeMaps.lean` |
| P | 159 | 0 | 8467361ecb989a08ce3ab32d7bad09a6ebfae28f8a87cf1c383cc0535251008e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IntegralBasisReduction.lean` |
| P | 26 | 0 | b4691e563a393737a9642776a15ed97d7fc92e70ffb72b05e9f388912cc3e3c8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CuspidalExponentialDecay.lean` |
| P | 337 | 0 | 96a94efedd3b33fa8c7587ad361582ef469e17fd899ac52e7bf011ad00321ec9 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MajorantNormalForms.lean` |
| P | 62 | 0 | f37e44a7b7dfa343ac0564bd7f472d46f65cc80473044295a7a5114e142da96a | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/IntegralModuleBases/DetToMatrixSq.lean` |
| P | 154 | 0 | b03f443aa37008c0902890b4792dd0e7222f9fbf8b283ae2fa31ad39f5e7bafe | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/QuadraticLatticeForms.lean` |
| P | 200 | 0 | 18be91cd285f42ed849e8ed11a16faaaaa1a6c1e99c482062dd1137df5b2f2e3 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/RealPlaceEmbeddings.lean` |
| P | 59 | 0 | 59eb75449ef99851fbfe2c7bbcb4e992e510be1da93056bef9384a71606547fe | `ReciprocityTheory/ReducedBases/ExistsRedOf.lean` |
| P | 111 | 0 | e8e60e9a655004310e1e6cb5b91f65aedab4e050e660d8999a4e46a6ca580b39 | `ReciprocityTheory/ReducedBases/PrefixProdGeOne.lean` |
| P | 88 | 0 | 2df69502a694868c19640a9b9f27e12a1db7db26613baf5ff7fa2be9b403d5b1 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/IntegralModuleBases/IntegralModuleBasisStatement.lean` |
| P | 166 | 0 | ab5304d5014ebe6df67f443c52cca681451e3219618d8321ad6e2115a30094fb | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/IntegralModuleBases/NormGsoSqLeTwoPowMulOfValEqAdd.lean` |
| P | 136 | 0 | 357a8613d7319a85c9e672bbf558508158070d78f668528157dcc8dff6a43104 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/TraceIntegralBasis.lean` |
| P | 201 | 0 | 2e9327b8fcab2be56cbd67a9dc001a87edb01f6a76f0da394bcfe802fe9a2ee4 | `ReciprocityTheory/ReducedBases/SizeReduce.lean` |
| P | 203 | 0 | c0081a91fe7cbd9bf0e57ffa17b54bf57b4b91b488bf3caad3447ea2502f5f86 | `ReciprocityTheory/ReducedBases/NormGsoCompSwapRightSqMul.lean` |
| P | 168 | 0 | 0d062c70cc76f7fd9923512b540119b3bec3abb64fbaffa108ba44e2c9f9127e | `ReciprocityTheory/ReducedBases/TBInjective.lean` |
| P | 197 | 0 | 356c57ab4a5529b166d422ff4a9f17de6fce4af8e13ed38b9d9b00e0032490cb | `ReciprocityTheory/ReducedBases/LatticeReduction.lean` |
| P | 121 | 0 | c92f65762e6395b71e8ca0bcf03fdad82b71202bdc5cae9b46cd37b160ca0a7f | `ReciprocityTheory/ReducedBases/GsInnerBOfLt.lean` |
| P | 15 | 0 | 03d3a98439a7d1dc6a3fc5bcce8aeab79da593be107f83c47f30342ebee70819 | `ReciprocityTheory/ReducedBases/LatDefs.lean` |
| P | 15 | 0 | 8c401f34f9e4676ed47ef1fdf748fa0333a7e164d8bbc11a16c1ec5e54174b69 | `ReciprocityTheory/ReducedBases/ExistsBoundedBasis.lean` |
| P | 250 | 0 | e251f030f28147056a47ed6a8fb0c74dd1f914f483da736429beb695b2efc6bf | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MajPos.lean` |
| P | 165 | 0 | bd4c21741b2449acf64cee86fdc4129a29a94f5b3afa135be195dd2567f812c7 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/UnitaryComplementMoveOfIsotropic.lean` |
| P | 421 | 0 | 55b4f1df6a25ff07c27b913141aca8e40d436f51af11d70b1fa1e4ce8bbea239 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/LminorSubmatrixCastSucc.lean` |
| P | 161 | 0 | 6ff499f5578ee449b7ca810e819c5f328b0bb2a7392542fcf47a0fa8db6b23cd | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowFixesComplementOfIsotropic.lean` |
| P | 182 | 0 | 834d7dd15b284768055b5e9e5c1e6769cd18cd7a3f0d8fe186f9d32abe134955 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsIntegralCc.lean` |
| P | 97 | 0 | 062acc3e37e59e911501950207b2270c91a44d9019a6023306e39f2b23552e8d | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowMatMulVec.lean` |
| P | 22 | 0 | 50c6be8e2b07b355500681d8210e2e509f76a37eea7ffcdc5526a3041ce61f89 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/FirstMinimumInvariantContinuousPos.lean` |
| P | 370 | 0 | 9337c5c74a6b3a2840f7e56c1c1a04abbf67c24e3de2b9600caffc74cab21381 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/FirstMinimumInvariantContinuousPosOnFrames.lean` |
| P | 112 | 0 | 7957ee825c6d4f7415b216df018bc83a2834b10998fbce72a28014406cf25182 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/MajLactRmul.lean` |
| P | 62 | 0 | 874a14f28fe0a6b72b758c8ddfbcac56006066452d2ab5fc77f6e05d4dc518c2 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/RmulOneFrame.lean` |
| P | 33 | 0 | 0599c67c59e7fd81e12adfa8fe195bf4a9e9fd982546dca7d6c8e13eb22a0c12 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/ArakelovInstances/PnormInvStatement.lean` |
| P | 131 | 0 | ab7886a5e5c4db67db718acd2ed736d7f027d03824cc2cace9a9c76cb7a25aaf | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MinimumGrowthBounds.lean` |
| P | 174 | 0 | 439c1c2274bc541e024eda9cd9b1db569eabd8d73ab1f9e1b709a1af23542364 | `Development/AbelianVarietyTheory/Proofs/TorusHaarMeasure/EventuallyComparable.lean` |
| P | 310 | 0 | 0c6b30c438bcf72af0ade6eaa33f0a6c8fa65624ff62ab033ff837ba13fd297b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/WeightFunctionOnFrames.lean` |
| P | 104 | 0 | 93540773f8c823235062b79c9e7501c6b0dc3d26ef1f3ede018eb7a0c45f977e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/BasePsiLeviLowerBound.lean` |
| P | 43 | 0 | c9dbaa66dbe472a1bd7c0bae0d1999a2e32da2a3d696c29a22ed3560d40ef7c5 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/ArakelovInstances/IsStrictDom.lean` |
| P | 194 | 0 | 10b0b2b2050743bcd3504e8d891f328a9add9cda2af553caade2809285f381e2 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExtFStatementPfA.lean` |
| P | 121 | 0 | f81f50a295f02b5354fd32dd9a06cc6f8367d7750d7695d063f06263c65cf822 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FourierCoefficientDomain.lean` |
| P | 116 | 0 | 7f46f5835d90da097071241dfb2ce88f13eb96beeb59dc1f87da66503951b776 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MajorantConjugateTransfer.lean` |
| P | 108 | 0 | be71f626a45d4fe4dc82a8c6788556834e6588b443fa2be5c1da72f938061b10 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/TwoSidedBoostBounds.lean` |
| P | 157 | 0 | ed8b8ac7d6b8aaa93dab0ad6277e0e3cd0ea08950887261452847796faf655b8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowMinimumLowerBoundHolds.lean` |
| P | 67 | 0 | 71c71cf3cae41463453510a1e98b843a661c10e6c290fa38d23416d64943609e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowDomainCriterionHolds.lean` |
| P | 116 | 0 | 15a6b5611507a9ab136868786400e973ff6e98975f74a0789cadb96ba5c67d17 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ImaginaryMajorants.lean` |
| P | 112 | 0 | cfcd5d7b3523127a2cde02dd7d6ad9170b09d8e95cb77f3d16da1ada334a2114 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MajorantFamilyNorms.lean` |
| P | 251 | 0 | fb9d03d936ac11488e7d74f97585dbd88443131e7df354e6e5d667ec7a97a3a3 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/BoostLowerBounds.lean` |
| P | 85 | 0 | 5d58f49e9ce54f5e211ada3187d73a3b751e701c4b34dc6d13b58e37b4a52aec | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/GramFlowTransform.lean` |
| P | 58 | 0 | e80d9143d70deb53191d5ebc1167fca43fac0289299a022802090beb0a6ccab5 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/RankOneBoostIsometries.lean` |
| P | 158 | 0 | b09531f875b00283efda90d88a00b97c77717a2c851f2ac485b92d4bca00b90b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/PositiveMinorUnits.lean` |
| P | 281 | 0 | 9da3107dfe194749a7104a9a312241b0aa76435ff6a6e594784f0f0f2bb6c52a | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowMatrixMajorants.lean` |
| P | 224 | 0 | 88eb619f01e86a083d61e08ec9b6fc6a1c899cb001df0ae2c78a85d356f59535 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/GramDeterminantReal.lean` |
| P | 198 | 0 | 7075acbcf12254fac9ec2c0a0114606da4eeec38123d98eccddc48a16ad0229e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FourierCoefficientMatrices.lean` |
| P | 160 | 0 | 654802f0f238832f314da83abf02a2fdae552ed53dbe9e8ac5f669868020c190 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsotropicOutsideLine.lean` |
| P | 270 | 0 | cdf8044fc2c8041b5d1c308260e34337b9e2a6bf72eec1b42fca3d48b618a302 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/RealEmbeddingCharacters.lean` |
| P | 160 | 0 | f247cc5e4aa53afc4cb2d27ed4f9da8f172d485afd5a3448ca4c934b527e5948 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/TransvectionPeriodicity.lean` |
| P | 155 | 0 | d9af2beacd39870fe359a845cda75e9e74b1cdf851a26d8ea66a42a392abb864 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/AdmissibleHermitianColumns.lean` |
| P | 100 | 0 | d48d4fb79cc3457f54fd6c1506d6aa6ffbc36a2e3ce3ebf700787785ac3ee141 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/EmbeddingHermitianPairs.lean` |
| P | 173 | 0 | bad3aad37c9643b01fd382e2356c363275ada26599d07c646aa11f83b5ed3dcc | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowCoefficientBounds.lean` |
| P | 140 | 0 | a427cd0f9ac87afe8eac7ad0841735112542104d510b748db1a654253e78d016 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowIsotropicPairs.lean` |
| P | 251 | 0 | f417347bd7e2faa2aa2f7f879bfd23fbc2703da58e91ff77e369b10ba4401db8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/M3bNormHolds.lean` |
| P | 104 | 0 | 6c97b87f6ca82e81749273e2b800cfa3d89c71871679f219a4b2325fc8ac7576 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowMajorantFlags.lean` |
| P | 86 | 0 | 833370095205dce2426b9c3bff7f9d1d8357dbc25b2b527394d86ebda2ec44b6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/TelescopingWeightedSums.lean` |
| P | 155 | 0 | 598d5c57cfdcdf4702635181d8a606ac2492ee5364ec095911b3738771480671 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/OrthogonalFrameDomain.lean` |
| P | 202 | 0 | a36343696da7590d713a16bff16af911216951a40eb399139acbf55db3b5ad36 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/OrthonormalFlagTranslateHolds.lean` |
| P | 178 | 0 | 6db922527a5b5152cf8b6d7bdfd0f8aed9b819ed4330c589867052dee49653f1 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/SignTypeCancelIdentity.lean` |
| P | 171 | 0 | ed7ce3bb448050296091e068bd4ce6b5a331b13eefe80a58022c285de8857468 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/LogDOfPosBound.lean` |
| P | 120 | 0 | e1304f5fdbf9c0ccfe03201faf9cd83b39a4a4e4de6f21f7107487a46567e950 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ProdCastLESucc.lean` |
| P | 45 | 0 | a7f0c7b1b692f6fdc659cb1b38021bd34b657b802c2cf4463da8aec50946802c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/PosDefOfBound.lean` |
| P | 130 | 0 | 0adabdd7b0c748812eaa6699e2f366c0a9c9b35bdc182590e969fb8edbdaa24b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/PivotNeg.lean` |
| P | 70 | 0 | f428e00b267487c8ec6b240c2401f89d263c03d52368593fe4f8fc632051d9ef | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/UMatUpper.lean` |
| P | 136 | 0 | 9850b26ff0e27523fdfb4fdec84977383dff79f0b16dc6cb6def7d0912629d8f | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/LowBlock.lean` |
| P | 179 | 0 | 9ecc5231f18241cd405e3232c17f7ac01820f995d9769d21fea08808420f719b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/BfSubRight.lean` |
| P | 60 | 0 | 8cd625f9fa668292e866099cbb2536749d6471a9d3b658a1c4c85311f020658c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/DetSubUpper.lean` |
| P | 61 | 0 | 6ac5b6a734de033eaecb1252fbdec8a8832d689492de64462a34289a8e6f3165 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/NsqMulVecLeOpN.lean` |
| P | 110 | 0 | fba14c9a48a01e08eac1ab06c088fbe05d6786e4f3827e746b1d2c5d07c87258 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsotropicCoefficientSplitting.lean` |
| P | 108 | 0 | f31be87d755eb4c7cb63033d7ac37500dc375a633073563edc2f78b6d4354370 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsotropicCoefficientLemmas.lean` |
| P | 39 | 0 | f7765c06dd444127215b9732688ed817f419adbd2d56acf6d4da78bb0cbfa4b6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/OrthonormalChartNormControlHolds.lean` |
| P | 43 | 0 | 405e0242b93696b8dd274ad11e19d31d011d9584149bd574ed6304837f6e87c3 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/SchwarzLemmaBallHolds.lean` |
| P | 16 | 0 | 381e331761f4a3d5def512e01e3d61274ed7364f15248746590d02993ca4b747 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MajXZ.lean` |
| P | 175 | 0 | 325171eb2e31b278ff9cd9b80a98feaeab53c09d105a91d28296f185c429ed90 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/RealLower2.lean` |
| P | 178 | 0 | 64a1253d94d9af09939e7f124be7635831066866d8c04befc8d4f991622f8c31 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/HermCOrthonormalCoordinates.lean` |
| P | 155 | 0 | 3d1b1f8d3193afbef5b3ef1de9731599ce306e4228844f6eebd87ad858938343 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/OrthonormalShortVectorBoundOf.lean` |
| P | 139 | 0 | 6d5ff841d43de2c97e9eb8a33eb06cfb2ca91554643b4a2b7b7737243c0de6d6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/GramSchmidtEigenframe.lean` |
| P | 124 | 0 | 5b52e013688c2a4eafa9865f76a1155ca7fc98b68193eeb006b2d51db859a7ba | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/UnitaryFixingIsotropicPlane.lean` |
| P | 52 | 0 | b67db92e4233911f7f6faf46c9dc636a1d53854c80c8f5fad1d568a4b838748d | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FinrankEqTwoMulHalfDegree.lean` |
| P | 280 | 0 | 3776c2c4a9b462e7d7049935c4f85fd8cfab865247e1533bf5cde532a0ddb90f | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ReducedLatticeShortBound.lean` |
| P | 29 | 0 | 381b495ebd0030040859041335d30d4270b7fe6f04dfdb70d22c89110c7bc2fd | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ExistsPerpHermitianReduction.lean` |
| P | 28 | 0 | 45695d11f354a384c4d43c19ab437ed1abd52bbc3d3302b6d6458f506794bc07 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/ExistsUnitaryBasisSameFlag.lean` |
| P | 120 | 0 | 478fc02467eeca0ede4e433e8dbe235119ec3e57ff1d908de7a20ebe88ecf937 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/QuadraticCoefficientForms.lean` |
| P | 131 | 0 | 590961045a14ff4b1ff689dc0107271654e96f9cb9e6fbc7ddd5e95d4b348bfd | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/MmatUnitary.lean` |
| P | 112 | 0 | d90ccaef36c740d47005640570d8e91e634a0d28572673895f9322b04b4866bb | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/LowerBlockMatrices.lean` |
| P | 163 | 0 | bb85be713f675e3229238168fb574166da920adee1ac9997a18e6b41314422dc | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsotropicCombinations.lean` |
| P | 120 | 0 | 971079f91695970096778d9c1d5058c94d107b928e2a4dd83356bcdea9fbc753 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/HermitianPairingAlgebra.lean` |
| P | 176 | 0 | 3d13a4eaf7196e12142f8af37229c4985323d934557d2300c6b80bda1ca9828d | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/IsotropicIndexSums.lean` |
| P | 35 | 0 | fd882f13f194f060bbea3981cce29937b5cce5d2cb7b87565e5a4d885f4bedd8 | `ReciprocityTheory/SemistableReduction/LatAll.lean` |
| P | 9 | 0 | 773977be04aec449a71d357e0f55054d037e45d449ccd1fb5df2c13f09ef2e04 | `ReciprocityTheory/SemistableReduction/ApproxGraph.lean` |
| P | 175 | 0 | a43c17143531e7477dc4a53bcf8635c20c8decc6bb0dce766a0b35c80aab475d | `ReciprocityTheory/SemistableReduction/ApproxBasis.lean` |
| P | 137 | 0 | 627cfd857904bc7227b8e82c10848a12443ad8b9a204e374560bcf4f6ec412db | `ReciprocityTheory/SemistableReduction/ApproxGraphC.lean` |
| P | 192 | 0 | 22699386fdbdd0c3c98c56feebd1ad820822266b692f185527a96923cd82f0e7 | `ReciprocityTheory/SemistableReduction/ApproxBasisB.lean` |
| P | 151 | 0 | 1a738bdd28d4b7454a9f9170718d753f042beee5ff018f2cf6a8e4606e909610 | `ReciprocityTheory/SemistableReduction/ApproxGraphB.lean` |
| P | 183 | 0 | 66319108a3ae446273f352f2519401d8283e969d8885220881c0e4c17b594b75 | `ReciprocityTheory/SemistableReduction/ApproxBasisA.lean` |
| P | 146 | 0 | 09bd96c7c881fe328c9fff9ab40601b31ae1d0d539bb0ef5053b1d9d0c0e7e32 | `ReciprocityTheory/SemistableReduction/ApproxGraphA.lean` |
| P | 148 | 0 | 180e27ab7d85cdb9b01140b3dd4c21dc8ba1f098be6efdde9dc35b198c9cf5fd | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/FundSetMeasStatement.lean` |
| P | 87 | 0 | 3e6f3a55467fa7520120f0dca2a53a542b6f029b1ad296e2bd2dbddfbe70ed18 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfS.lean` |
| P | 154 | 0 | cd11d47d91ead6732f4155816b93db513cfb3ddde42f98c7753e053b360a69e8 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/UnipotentCoefficientShift.lean` |
| P | 227 | 0 | 8f73396fbf78c2576c021e154c7be3ab2159cbe9443ce7d0ef78c651f50ae6c9 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/FundSetPf.lean` |
| P | 120 | 0 | 07cb579db626d6ca16a7825d5bc2e08f05aa59c02fd6b7f7d922184af747710a | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustFStatementPfD.lean` |
| P | 371 | 0 | 6053abd500a58c6b516a249fc6d6c18d93eda53ed44e404ec0c51f2e40be035e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/InterpStatementPfH.lean` |
| P | 148 | 0 | 06e83ae6f8a455c7ce6642abedba99c430023723821e21822790e1fd9ff41710 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustFStatementPfC.lean` |
| P | 24 | 0 | dcd5523015ccb0c5509855a6e08fca94b7165ede475473bdfcdeed49ee7c48e6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustStatementPfC.lean` |
| P | 297 | 0 | 091ca7b372d526c467db36daf8a7f25d37d45f3ba01f66d90d74fbb149a49596 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustFStatementPfB.lean` |
| P | 150 | 0 | 4b8c1b5d77d901aaadad6dd20214b7289b34e97091db8402af1f2fe3263d436f | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustStatementPfB.lean` |
| P | 108 | 0 | 398dc744343c2f9b69ee15e73ea389382f18ccc7b64d364ecb5adc36a551fbe3 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustStatementPfA.lean` |
| P | 230 | 0 | cf2b67906f158c12c11180e3b27434f9e4ef923aa79c18fe9b566218133f070c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExhaustFStatementPfE.lean` |
| P | 200 | 0 | 4c8a84a2422dee66063031963aaf2c31b8359cc4bc2884c52f84e47d82d41539 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/InterpStatementPfE.lean` |
| P | 222 | 0 | 91dc87a134908e431d433013eb5540de730fec236e6540011a83a9a5ca3e76f7 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/FundSetMeasPf.lean` |
| P | 9 | 0 | 5106eafa76bc512708ab222691869d3133e6b447b3f3550926b8b78506e8c398 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPf.lean` |
| P | 33 | 0 | 637e0a918aedeb771461106119bb0098340187b768ad5cd8a0d127edfbbbb0c6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/LiftFactorization.lean` |
| P | 8 | 0 | d3c36b71ab2b0d99f57b26893880ad3c9eff3f34c2e9c96c8e9d9b8a037ba629 | `ReciprocityTheory/L2DbarEstimates/LeviForms/DetMonoDetOneAdd.lean` |
| P | 10 | 0 | a856881d736b74634dca0e99991269c3e9dbfd3be8b27e01e9969c06106af287 | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/HoloSmooth.lean` |
| P | 25 | 0 | 8243a7ba9c73cf37786a8a02e427e742de706781fdc2f8b224ded88f1b8ac2b0 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/HoloContDiffAtComplex.lean` |
| P | 73 | 0 | d75e0d921fe6a311abf1aa241c4b067d56790cd805ba270cf08ae5602046a81f | `Lemmata/DetMonotoneStarMulSelf/OneLeReDetOneAdd.lean` |
| P | 103 | 0 | 577c8664a498d41542fb4b3d60f22108e63bfa326814795fe788c0c669987580 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfL.lean` |
| P | 197 | 0 | 358b0ef006ff5a6f972a76b77808df5a0aaf57e7476c977dce29ffa2b4c592b0 | `ReciprocityTheory/L2DbarEstimates/LeviForms/BergmanExistsStatement.lean` |
| P | 116 | 0 | d57a5f94e0bc452264f4547cefaafda36ea7f9946cab5259e6322cb4dc607085 | `ReciprocityTheory/L2DbarEstimates/JacobianInterpolationStatement.lean` |
| P | 87 | 0 | 0e5d9281a65c8ff88b63a2000566bc124470e2a03b33137b915277b59c7f2c67 | `ReciprocityTheory/L2DbarEstimates/IsLocalHomeomorph.lean` |
| P | 51 | 0 | 9190aa3303f5086c70f09b3019e8fc04e0555f9f59d23dd13915c9aa161450ff | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExistsClmOfI.lean` |
| P | 76 | 0 | 7ae360e2f846cf8044639d8c15d0a9687b9689a560a3312468f702af6ef2d0af | `Lemmata/PosDefOfRealQuadratic/QuadFormRealSmul.lean` |
| P | 113 | 0 | aa32652d6015aca86bdb64d813f0d006663faf1fbab9cf90fa49a02e932ec6ec | `ReciprocityTheory/L2DbarEstimates/LeviForms/LogNormSq.lean` |
| P | 226 | 0 | 4408b2ccf52d1e808fb8af974f2883c1780aa18c42489ad2845ff7a720843908 | `ReciprocityTheory/L2DbarEstimates/LeviForms/OfRealNormSqSumMul.lean` |
| P | 191 | 0 | ddea219fc4bf42c3b49aaa6b9494d45e21cffc3249cbe6647aeca486e7a9fe86 | `ReciprocityTheory/L2DbarEstimates/PlurisubharmonicCharts/DerivDerivNonposOfIsLocalMax.lean` |
| P | 172 | 0 | 24fed9809e665d622b04d5315a5133d3eee33e1474dc5c6faa575e1c960e37eb | `ReciprocityTheory/L2DbarEstimates/LeviForms/EventuallyDifferentiableAtOfContDiffAt.lean` |
| P | 50 | 0 | fd94a84a37716569071a6300e5f3488b5a74b383d4d28c1ce6e0199869bfc986 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/MollifyEqConvolution.lean` |
| P | 146 | 0 | 3c20457a69433d1260226a7e25866a6dc3c596b33b109e057875919a17b867db | `ReciprocityTheory/L2DbarEstimates/SkodaWeights/Matrix.lean` |
| P | 352 | 0 | 5818edcb33459ca51b408b1587b1032b490bbd004efc96d900116ac167a8f713 | `ReciprocityTheory/L2DbarEstimates/SkodaWeights/LeviVA.lean` |
| P | 118 | 0 | fc46c67c312a5cc7af3ba5c865d9819b13a8cc157ba15d971eb59d6eee4bc47c | `ReciprocityTheory/L2DbarEstimates/SkodaWeights/SkodaWeightStatement.lean` |
| P | 15 | 0 | 7e365a6c85a11b42cbcac0e683ea9e0f01a25e36726d40836de3ed37d48075dc | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/HoloContDiffStatement.lean` |
| P | 177 | 0 | f87a6cafa0ec6af9665ad99ffd4089b4e9bfdcb9da6416d540c0137b07cf0985 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/IntegralMollProfBall.lean` |
| P | 178 | 0 | 340bafc90a0956d7f27be425a3f644113dfc0cc822ce03f68e468ccb92bcb8fc | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/MeasurableEmbeddingRotAbout.lean` |
| P | 84 | 0 | 804bf72533f9b4041227e8bcb452cb7b45ec8d2b3b3f0ababec3afeb52f44ef7 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/IntegralBumpProfOnePos.lean` |
| P | 122 | 0 | 8b4fc8138f1bfe47798625f7872092f1535999ebb99848250d9597af0f8ecc4d | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/Circle.lean` |
| P | 58 | 0 | 99d3a81bc0ead4b63405384418fe23b97ca156fd9dc19d969398e40dd3540e20 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/HoloWeakStatement.lean` |
| P | 102 | 0 | 45bd9bb6fa33c6d7c6d8cf72ecafb02d9ff8ec38719f2182e4b8e1b5740bc629 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/KaUnfoldPf.lean` |
| P | 185 | 0 | 51fcd32a0deb8aeeda274bb8a89d3a72433787e8c92c3060a253db11e745b628 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfK.lean` |
| P | 301 | 0 | c0f2e690d0e9fdaf35b84bba599157f1cc036751cde836f1fffd840396854775 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/DivStartPf.lean` |
| P | 133 | 0 | 2aba3b2d8c79c3edc1efe387bcf746e8042b23e2e57b2992deaeee8465a9890c | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/KaUnfoldPfC.lean` |
| P | 112 | 0 | 7da6de66283f00e8d5ca938116c7b368c9b531210143b16476b0800595fc61fa | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfJ.lean` |
| P | 5 | 0 | 2b92730765730cfa47c37f980fd30015c10d9d75fc631ecc1769ee5ff248710f | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/JetsPf.lean` |
| P | 402 | 0 | 507beea2e5c59c0662e052a01043fb1684c5b0315ce73cdb09ae84fe0b31fb06 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/CoefficientConvolutionOfSubCoefficients.lean` |
| P | 207 | 0 | 956f43a7cc0d1ba70418ec1a8e6ff6ae71dc0f92068e1ff1a01d88ca84bb73de | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/KaUnfoldPfB.lean` |
| P | 286 | 0 | 2cfd250a89614df3f30b5f827b2dd1921acc774e1c488b08459ccbae4d95740b | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfI.lean` |
| P | 19 | 0 | b644680318f67cb4ded78c9567c4f100cdda83e5e9aaefa81c3791cfa197c780 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/JetIndepStatement.lean` |
| P | 204 | 0 | f03431b8d3dc33dc723a090d834f2693202aa951632c180bcf436e9343d4f1a1 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/FundamentalDomains/FlowMeanContinuity.lean` |
| P | 164 | 0 | c36e2c78a0618314d83cc8ec123ca057584f69f9b463202dd4717761b28a8514 | `ReciprocityTheory/L2DbarEstimates/PlurisubharmonicCharts/FourMul.lean` |
| P | 264 | 0 | dc8959655ed08503a70e3027ab25bd93fbb936b32676b10913dc07281ecd8ba2 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/KaUnfoldPfA.lean` |
| P | 219 | 0 | ac6dbc2a4e46e72ba512c4c84f74e2d6c78e67c737a90aa5bd76350f90136a06 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/ExtFStatementPfB.lean` |
| P | 55 | 0 | 332436a2166c5223c0a5bd509fd419de9e486d5826325ad1882b0f375ee05edc | `Lemmata/GeneralBFactVariant/Imports.lean` |
| P | 81 | 0 | 137917ccc9966d94ef464f2d8a7e5a500e016af5bca2f6dbb0b02997de828220 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfH.lean` |
| P | 24 | 0 | 1d860e1d83d6b4d0eb5ec9fe864536b28ef90d4d221cffb50ebb4e4ba73c75c1 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/IsOrth.lean` |
| P | 95 | 0 | ffcb5a0821401f52446911b3e21bb830b51674425a235cba6fd42d7c7dd5711e | `ReciprocityTheory/L2DbarEstimates/PlurisubharmonicCharts/FourSum.lean` |
| P | 65 | 0 | 63323ec5a27bd7b769227bd594a4f948137d2562b03bc8695e82e4a30a5a2e64 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfG.lean` |
| P | 256 | 0 | 59c7f291ceae48a27787753b7e1d4912327ac13f00444da15de266938a3924d8 | `ReciprocityTheory/L2DbarEstimates/PlurisubharmonicCharts/GROWCountStatement.lean` |
| P | 93 | 0 | a780a316eb79ea271e0a31bc7561f6bbcb7ff188442a9bf11aba99e20469329f | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfF.lean` |
| P | 110 | 0 | cc9e54d8d885ffd08cb858089d9d941e4d2a4cba218c9039c967847e6d5ad568 | `ReciprocityTheory/L2DbarEstimates/PlurisubharmonicCharts/FamilyLeCoords.lean` |
| P | 173 | 0 | 25f0a27dc476c3ef846313e25a88d840266d3349fc417e0e15cced2e5e8a8bad | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfE.lean` |
| P | 87 | 0 | 6d2aa755e3ae9e5bf31e1fec1b59d2f1e9add215647d3ea5fb90c040d3226bcf | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfD.lean` |
| P | 122 | 0 | 90a38ba99975c7e8e1a655a0cc360908b8f0f74789933c499e2b4c50507de932 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfC.lean` |
| P | 182 | 0 | f6786d961e89462e5c1b54fccc44f35c7b52b279f23185e2b6c29fca900412ce | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfB.lean` |
| P | 188 | 0 | 14105930513106e3b094428ae78c94b58a09c45e52e82b4366fc8bc78d9eb0f7 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/MeasInvStatementPfA.lean` |
| P | 71 | 0 | b43ed003593c8624d79c29adf4c158f36a6d6f9a0bd232a496ac77588d76046e | `Lemmata/GeneralBFactForm/Imports.lean` |
| P | 166 | 0 | c12f56b94cd8705f87d68812d95f2382b83f3f5ee9e76fc59cc8885d8313b1ba | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfA.lean` |
| P | 193 | 0 | 436416d03c656aebb7623fe51a8f21dd2280b60ba8ff1a0f90bbee885fe9dcbf | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfB.lean` |
| P | 87 | 0 | 62fc6e6b0b7f0167feaf219cbc3336b44ef8b727d10217ed41bb11ed881b6176 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfD.lean` |
| P | 134 | 0 | 05b29209065769f8abfb4a2163279b2c28f10791499e5e7a540256a8d4b76969 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfE.lean` |
| P | 101 | 0 | c5b6f1f65fb0a03df533126a69005e21b4ce17986e22e4e5f1a1001c50f13cc6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfG.lean` |
| P | 243 | 0 | 486c7b99617bc7389f8ce1d4951e5b5732b2182f36754b316a4632ebfa451c8e | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfC.lean` |
| P | 135 | 0 | c3474d18a8a0448da7c6617858d3a545bdfd0d8d76c421bc37bfde92767d639d | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfF.lean` |
| P | 254 | 0 | 24a10dad88cd0e6a8ecdc9222e0287e9aeba724ec57f103270b38d8d207d9714 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfH.lean` |
| P | 161 | 0 | 15ca908649133602e618e1464613b9b2dcbbff56d4d37a0733d7123a77aac7f6 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfI.lean` |
| P | 88 | 0 | a66c0665f07d060b5bd17b553bada3a5288f213dd7ceea636aab595e100e7d50 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPfJ.lean` |
| P | 205 | 0 | df977665f420eaf2cb64b2a95ac2a9cb638bcbcb0d3161007d485ea3d2f44d73 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovVolumes/UpperBounds/OntoStatementPf.lean` |
| P | 103 | 0 | 8b49a6e61ed96e82037c8e89dac48616175a6914178a787f9e77f1b466f801e7 | `ReciprocityTheory/L2DbarEstimates/HormanderEstimate/Hormander.lean` |
| P | 217 | 0 | bedad6e30960cfa66a6ed7409ae1e2338c096b4c2733651408e48a2b38e921cb | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/MeasurableSetImageOfIsLocalHomeomorph.lean` |
| P | 81 | 0 | 8296b51469711ceac9e4a174dc2502ab44952b1f9e84aab1be0741d5ecf56262 | `ReciprocityTheory/L2DbarEstimates/NormFibrations/MvBlowup.lean` |
| P | 39 | 0 | a17bdbcdcea14fe5714a4118654d023ea6d9a226ce322ce5e018c397532ae256 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ImportsAlt.lean` |
| P | 298 | 0 | 3a71c432977f9130c69f5b94f8c9a20b2a5c106c4eb0cdfcc44aa134c5de2d0d | `ReciprocityTheory/L2DbarEstimates/Localization/UnweightBackStatement.lean` |
| P | 9 | 0 | ebb31e25cb5693eac7fdae41613183e9e3a4d75e2c3a0e575d17ca2e4daee14b | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/Imports.lean` |
| P | 14 | 0 | 7b7fcc045a7892155c2d46e07961c2358a05dc929d9acca933888286dd7cdf88 | `ReciprocityTheory/L2DbarEstimates/MinimalSolutions/HilbertLemmas.lean` |
| P | 530 | 0 | 63b0c7cf4b38c531da1f40f05785798108325b0821039ea36373502da0bcf9b4 | `ReciprocityTheory/L2DbarEstimates/HormanderEstimate/GmSingleIsTestForm.lean` |
| P | 179 | 0 | d992d7f0e7e2febe8dab114ad5dd2a7e73835a7868bd42491ba17e7eebcfebf2 | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/ChartSymmEventuallyEq.lean` |
| P | 4 | 0 | 7faf3f168ab85782880460c54dc28de93b8e0fcc6feb6b20fcd7d1390673ba1c | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/Imports.lean` |
| P | 99 | 0 | c777fe5021b7f6f9516ec05f6a6a2b2fd8832814d517f67f88543873a84af671 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/MvDivIntegrand.lean` |
| P | 88 | 0 | be646290ae4b5d6135d8d947e46bbb93e8c21a74fa9ca91f8712331864df2d7b | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtNull.lean` |
| P | 82 | 0 | 738463db0c97b0b26d11ef209643bf9066d4f0cfffb6bccaa6cccf35c2c02261 | `ReciprocityTheory/L2DbarEstimates/MinimalSolutions/MinimalSolution.lean` |
| P | 47 | 0 | 3e210f1d0871225d076d1ebd827d933cd81ce65a967587be71b7188aaba43c8b | `ReciprocityTheory/L2DbarEstimates/MinimalSolutions/MinimalSolutionStatement.lean` |
| P | 404 | 0 | 191f8677f4b770f58f0e3b9ec323f56b20e02bea51de44febb5fa184e79f383f | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtWeak.lean` |
| P | 73 | 0 | aa0dfcbf589a5513534eaf4d81776c8c28fd47391ead04dc750ebb01a54382c8 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/RegBall.lean` |
| P | 208 | 0 | f3fee43e4ec63f5f2585bc91ef22f91ff15ab7ba4cd50cc9a9b45f650297b63a | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtCut.lean` |
| P | 70 | 0 | 7c703b00433c9167b29d8a14e00103fb5c3b18d53a74a272044ba045c36e70be | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/HoloWeak.lean` |
| P | 179 | 0 | 3c6817f16f776a89c02a21bab1e73978e4f08be71c57435d7bb4b3f72986dd50 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtWeakA.lean` |
| P | 232 | 0 | 6a83064fae4b2c6260236f7c39f588114f0728f1ca94c6cd1b17c3339d29dacd | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/RegIndep.lean` |
| P | 54 | 0 | ddb85600ccfd7b851cabb2712b5152da790d362c95aa3070df1a0314cb226039 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/MollLeClosedBall.lean` |
| P | 52 | 0 | 74dddd443882627ede2842e091f43f081d143b6c167d57cc604179a883701972 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/RegGlue.lean` |
| P | 248 | 0 | 8e8c472bd6f74bfec6dd6d1b439e35baa6587ba0ac68bdbf7f41bf218176b949 | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtCutB.lean` |
| P | 99 | 0 | de6b3f9e57d20ac0ef7109dc906ca2147bd6e98f13f0374a7a5700d8afbb713f | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/RegConv.lean` |
| P | 57 | 0 | a01dfdb517c9fb4f0a4c7f53d2f27728292d319702144a06e6925bbea5a1779f | `Lemmata/MiscLemmasF/Imports.lean` |
| P | 184 | 0 | 921d4d1a62ddbaa497a97745d28d3bbaaaa629cc2ffc7a9e8e606387137c7a8b | `ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ExtCutA.lean` |
| P | 336 | 0 | e41a70cdf9b8bdf7169026bd74b26da58e053f282ad8b01021de00c6085c7f51 | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/TsupportDbSubset.lean` |
| P | 232 | 0 | dd6c4883acf7dc742549d673b279067dfd2d5f6496185e5b9554e9a83a1c67fa | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/IntegralFderivApplyEqZero.lean` |
| P | 156 | 0 | 431efd0d1ad1f7b46dcbaab713fc2df1bf6d891cb4cc07da4596467085e3ca2d | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/DifferentiableAtChart.lean` |
| P | 164 | 0 | b1fe44f7ed4771e9bae41d5ca610e55a459680cf44b001d09cc397a2ea2fcc66 | `ReciprocityTheory/L2DbarEstimates/ChartDerivatives/ExistsChartPartition.lean` |
| P | 47 | 0 | ba3eb5318cdca7d1156e1692a66022f1792e8fe61785735195d77dba5aa7df8a | `ReciprocityTheory/L2DbarEstimates/NormFibrations/Hormander.lean` |
| P | 42 | 0 | 9b660c33ada68f4679cfde10dc9fde1187904899be1785b2d30b508da292f309 | `ReciprocityTheory/L2DbarEstimates/HormanderEstimate/HStatementOf.lean` |
| P | 129 | 0 | 0f2f84d07912acc88fba2d7376eccceec7ef926998ebc208d80df247bc042d2b | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/Imports.lean` |
| P | 140 | 0 | b9c2e4368cbb77d860f62faa2d34ce9e7b77d98012b9a391b1a2fde48c2fa171 | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/TstarNormSq.lean` |
| P | 98 | 0 | b3ecb24d2e9056f805a07dca20cc2e637128030cd41527eeeae12cac005ccb2b | `ReciprocityTheory/L2DbarEstimates/NormFibrations/Imports.lean` |
| P | 13 | 0 | 54c3226aed48abf06a6326eac29d3bfac395a8e73beae7fab167ae660323b6af | `ReciprocityTheory/L2DbarEstimates/Mollifiers/MollGraph.lean` |
| P | 67 | 0 | 4102f0318f8801d3cc4e8c7ddf5ee13d175756b19acf8800370b3f53a61850e5 | `ReciprocityTheory/L2DbarEstimates/Mollifiers/HasCompactSupport.lean` |
| P | 128 | 0 | 885c3c01dd0991c6b867d9a12522802bf821af7a6aa228369fb4b42e6d62e608 | `ReciprocityTheory/L2DbarEstimates/Localization/SSmooth.lean` |
| P | 213 | 0 | c52b2901fd24ee10001387dd65e99d037c73c65b7298ab42193b1a97176ce772 | `ReciprocityTheory/L2DbarEstimates/Localization/MultAdj.lean` |
| P | 269 | 0 | 18d1d8500779e61ad7c84820390646684f1742fc166ca97274e3c5630bd3a5a8 | `ReciprocityTheory/L2DbarEstimates/Localization/Cutoff.lean` |
| P | 328 | 0 | 8f1a59981716aa4046afc791c71179c5512d2c4273d67c8b162b91bf37e16fb2 | `ReciprocityTheory/L2DbarEstimates/Localization/UnweightRel.lean` |
| P | 223 | 0 | 537943199980f4a53d171d24c93f952a2bd420fbb1139aa509411f3509a2da1c | `ReciprocityTheory/L2DbarEstimates/Localization/UnweightBack.lean` |
| P | 125 | 0 | be246775c968269b081cf8d8ff1350837c2aa356d3ad7367e2b2f0bb08135e5f | `ReciprocityTheory/L2DbarEstimates/Localization/Localize.lean` |
| P | 67 | 0 | 40bf5787129cf4c93dc4162bd49e3601cd9875144e4a33c4ff9322b5325a7fb6 | `ReciprocityTheory/L2DbarEstimates/Localization/Extend.lean` |
| P | 200 | 0 | df63fda0c3fc1ea406dbbdfe2262cff74f0180a0b9d849e052f7bb73e5f2a8fd | `ReciprocityTheory/L2DbarEstimates/Localization/IntegrableFd.lean` |
| P | 50 | 0 | d81dbd7907f2ffe5dfac2e06d15f51212ffe3a3a2cf11d857a86d73803765e1c | `ReciprocityTheory/L2DbarEstimates/Localization/ChartFlat.lean` |
| P | 19 | 0 | a28f961339059ee5b0d998a7b837df5af506c0d5fadafdbc804b24ecf44e9bf3 | `ReciprocityTheory/L2DbarEstimates/Localization/Imports.lean` |
| P | 154 | 0 | 832e691c23ef220a7c27441dfebb63e2094b63d412628c332b16ea0594c52f7f | `ReciprocityTheory/L2DbarEstimates/Localization/PrimZeroOfNonpos.lean` |
| P | 203 | 0 | 9b603e57e1cb4764044cff5f14f6599577557316844cd2fb60633bd0c8f3d99f | `ReciprocityTheory/L2DbarEstimates/Localization/DerivSmoothTransitionOfOneLt.lean` |
| P | 173 | 0 | 23f8c88d54461b2fb8deca1c791481562ad2a50476f232b8fb4c003efc618f48 | `ReciprocityTheory/L2DbarEstimates/Localization/ShellCeilEq.lean` |
| P | 152 | 0 | cb03ae38dded7209f92217f4410752d08b151937326011da963f8dce9131f9fa | `ReciprocityTheory/L2DbarEstimates/Localization/LeviZCoordChart.lean` |
| P | 118 | 0 | 65a7155e1109fc8a7fdbd987ff52f735734041cb34426f8e3c692115bcde5a9d | `ReciprocityTheory/L2DbarEstimates/Localization/Choice.lean` |
| P | 150 | 0 | e146d3c657d9081e96d150ea17c101141bb058d32f765e2b66c316d17016af38 | `ReciprocityTheory/L2DbarEstimates/Localization/Primed.lean` |
| P | 310 | 0 | c0211f2eb7ce20bc0adcc1cadc43bc1449a3309b8c1c7b63c30f36168efa55bf | `ReciprocityTheory/L2DbarEstimates/Localization/Closure.lean` |
| P | 99 | 0 | 0df56461dcf5be5617d6a0c9150f8982f2ac29328372f353bb55fb6e94ccc5fb | `ReciprocityTheory/L2DbarEstimates/Localization/KPsiHasCompactSupport.lean` |
| P | 278 | 0 | d0215b6c297d8cff4554b7b03f465e74bbca0dafe9c72e726955a2d63fdde98f | `ReciprocityTheory/L2DbarEstimates/Localization/SplitTest.lean` |
| P | 62 | 0 | 3ffae76ec362f12b8bbb6e3f97ee63a49a49132daec3f655076e14028797f435 | `ReciprocityTheory/L2DbarEstimates/Localization/Locality.lean` |
| P | 138 | 0 | 60a7a32884716c9268a5c5c69cc74ae9968a5f17bc9aff284fc6715695301e97 | `ReciprocityTheory/L2DbarEstimates/Localization/TestIneq.lean` |
| P | 228 | 0 | 241feaace404a9c973304ba1326cced2a4fb55177d17dda528f3b96b77427ab4 | `ReciprocityTheory/L2DbarEstimates/HormanderEstimate/RegMDbEqZeroOfNotMem.lean` |
| P | 393 | 0 | 7678cc6555a2462801ac7951c983af71299a9fe5c2b65d77d325f53f0a81d7b6 | `ReciprocityTheory/L2DbarEstimates/Localization/CutoffA.lean` |
| P | 100 | 0 | 8b9a944678e93c9e4dea1e6116e87a1398fa213a77cf9f90ce597c53d706822d | `ReciprocityTheory/L2DbarEstimates/Localization/IntegrableOnCompactOfLocL2.lean` |
| P | 499 | 0 | ef0325cd72a17a5bd9597b38e7b7a8af748beb70696d726bcd741db3c612f49a | `ReciprocityTheory/L2DbarEstimates/Localization/LocalizeA.lean` |
| P | 188 | 0 | 28b51a2bfb8b338ea5991f41c294d86b8a5ea1dde8872fb2b04d7c4737fde460 | `ReciprocityTheory/L2DbarEstimates/Localization/UnweightBackA.lean` |
| P | 132 | 0 | 73f28be29214f80b1330378e66a13e16fceade685dde7fbba6dbb6427da90664 | `ReciprocityTheory/L2DbarEstimates/Localization/ChartA.lean` |
| P | 354 | 0 | 9f9dd041db8b1967ac0725687aeef85d7f4b587666bc8f8195c9722d5cda6235 | `ReciprocityTheory/L2DbarEstimates/Localization/ChartB.lean` |
| P | 109 | 0 | 179cdfff43a7dcb8213ffb951c9a48d4da6d3dbf3a644ae39c1b620644811625 | `ReciprocityTheory/L2DbarEstimates/Mollifiers/MollifierL2LocTendsto.lean` |
| P | 166 | 0 | 799cf572cd74edfd6aa29b854c692acab19becbda15388669c5dc87101d81fc4 | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/HasCompactSupportDTw.lean` |
| P | 50 | 0 | df30f44f1d29b70c585bd9c474ba7bf71474ea156c70696981babb5332c172a3 | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/HalfSumNormSubSq.lean` |
| P | 114 | 0 | 8def6bb13c1d1d6698f231b5f233f148b84ea217ac85b6fc0d395f2899b9f32d | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/HasCompactSupportOfVanish.lean` |
| P | 101 | 0 | cc9416cbfad54a32eb6341d5902f0de03964b499727bf9ecfe1b5fc9b634c761 | `ReciprocityTheory/L2DbarEstimates/Mollifiers/MollTendstoOfContinuous.lean` |
| P | 107 | 0 | 9f8135ef95c62f19e9d1225ad1a368a495677979ad7d7d8a12edcbbea2191930 | `ReciprocityTheory/L2DbarEstimates/Mollifiers/FderivMollApply.lean` |
| P | 66 | 0 | 774b4201ab7283d436b3b4d59f3f43e58ae99c00f07f7ec87af98b5c36c8e946 | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/ImportsTer.lean` |
| P | 124 | 0 | 0445f55fa8d118f205cbee24c5fcef9fbd7326140989c27e41d57ecc77530a04 | `ReciprocityTheory/L2DbarEstimates/Mollifiers/MollEnormSqLe.lean` |
| P | 67 | 0 | 3c630b97489d29571e94abfcc5f5335719530f4a6127a265292d9204e9537ac9 | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/WIbpLeft.lean` |
| P | 177 | 0 | 488fe588037cf98498cae9234305c9f65782d486bd6a45bfb9701c1331a0e73a | `ReciprocityTheory/L2DbarEstimates/BasicIdentity/ImportsBis.lean` |
| P | 17 | 0 | c54730981efc24ee67d48a84a7b40ee00355c9f673516eb45bdfe2e984ea05b1 | `Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/WeilThetaConvergence.lean` |
| P | 24 | 0 | 7ee5d1eae58deac28b85a9517f3b151853c706f156ec265375ee701bea647661 | `Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/WeilSiegelFormula.lean` |
| P | 114 | 0 | 04597b25881411e28930346de07aaf735e3092359e3326937314a58822fafe78 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsSiegelParabolicConjDoubledCompact.lean` |
| P | 97 | 0 | e3a11f7647d68f7579c0d801259a597ba962933b62c455f885b60310fc259c9f | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsStandardUnitaryChartDoubledSpace.lean` |
| P | 52 | 0 | 416c9609f7b77c22733d3cd5484657445959a571477af89921305322216f7592 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/StandardUnitaryChartMemRationalIff.lean` |
| P | 101 | 0 | fd6f73ea5bc4874f322bf7757080c22738d2b7949464bc9a4a8a300501d06f98 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MemDoublingSiegelParabolicIffChartMemSiegelUnn.lean` |
| P | 67 | 0 | 7291116fd37dfa05ce1fb320627a65cd50d5a49cb4b0f074cfa686aac6546453 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsWeilDatumTransportSchwartzBruhatStandard.lean` |
| P | 23 | 0 | 0d0f1393181c369e7a127f5bcc0b24ecb08e76f5c0fa36e1c328b6b62dd06cf2 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/TransportedSchrodingerStandardLeviAction.lean` |
| P | 57 | 0 | 96e007271430e3ba5f3125054cbd2cdd7748ae741bb34313b4e1b5e5030613e2 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/TransportedSchrodingerSiegelUnipotentAction.lean` |
| P | 34 | 0 | c645c5f6c350c10c5506aef816a365e2c47d7513d622ca9f2636b8dbd12b6ae1 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeylFormulaStandardUnitaryGroupWeilDatum.lean` |
| P | 72 | 0 | 04771578cf9d9700e74a5f928265cf7da5aa237af5420d0dd182729a107d1620 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ShiftedAdditiveCharacterArchimedeanParameters.lean` |
| P | 15 | 0 | 546ae20696283f3204f9fde4d873ebeed32bbeaad06e5e89868074f4c3313c29 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsHeckeCharRestrictionEtaInv.lean` |
| P | 26 | 0 | 5680b5a1f5a9f6f3bf8df18442e89cb4a189dd92348045d9b671f26f76cc6ee6 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ThetaKernelEqTsumSchrodingerFunction.lean` |
| P | 98 | 0 | 22adfb4e8c44d937aed689052015809f5e6b42046a4af049e9471ab12d51f670 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/CosetSumAlongMulEquivSubgroups.lean` |
| P | 29 | 0 | ae3025b58513fada525fde717e0a9ff901b3258b49516a6fe330bb01d9a78276 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledFlatSectionEqTranslateStandardSection.lean` |
| P | 35 | 0 | 31e6be9c6c0bde95d6f15a7d827dc1ee72a14ca52395edee651a5a67ef6fe5d6 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchrodingerThetaEqSchwartzBruhat.lean` |
| P | 78 | 0 | 2ed1350b77fed1e8c23f6aa88963f5d8bf805e223967445b119e0198d1b97ccc | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelWeilFockDoubledPairOfWeilAndIchino.lean` |
| P | 93 | 0 | c22ac510530a5eef2f36017a51bc7587c26e4a925796c0860a7d8760b06a9165 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelParabolicUnnMatrixBlockUpperTriangular.lean` |
| P | 31 | 0 | e0645ed16d3408bcce06db532d52d3c49465da2e45f6cc311f4ca28635e18aa0 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IwasawaDecompositionUnitary.lean` |
| P | 82 | 0 | aabdbae33a18d9965a5209d9854ddc8d651bb14d2df58d093baf1f15153db0e8 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ContinuousLeviBlock.lean` |
| P | 65 | 0 | 2211f3eda28c0a0bce8210d8d62d1066dd28421c164aa06923fe0cf851f228d9 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsArchEquivEq.lean` |
| P | 74 | 0 | d017d86ffd5b1370b6a8da4511720bb2c752366350a942066d8a2d55989ca7f1 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixSDblDecZero.lean` |
| P | 113 | 0 | 09b56465ee6c6d160640594ba8f8fd8dd1d6b14a995d1e667d611cfde9518c4d | `Development/AbelianVarietyTheory/PublishedTheorems/SiegelWeil₂/LeftInvOfIsSection.lean` |
| P | 46 | 0 | 308d572cd90ebf68a91df18d47500b7d448519864fc723ffb5e1ecb7f0ef0b94 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelWeilSectionIntegrableAndContinuous.lean` |
| P | 50 | 0 | 8f6f2cc293529c67e612253d21d36ef492638cbf1b6d2c1ea752e796792773fe | `Development/AbelianVarietyTheory/Definitions/LatticeFrames/HalfData.lean` |
| P | 12 | 0 | 1a1228ce5010201c90ab4e3ab5d4f9e7a7dc29ecb596fc876a285d946f5a8b02 | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/AbsoluteThetaIntegralLeContinuousSeminormStatement.lean` |
| P | 12 | 0 | dc9041a4e8b74ae68b18dce736cab5f73afa7c4756997993e9fe4806b278b44b | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/IntegrableThetaKernelWeilRangeStatement.lean` |
| P | 114 | 0 | 307af40088438c4c48d51f4468df6f8669dbc2e04e5b1dee468ab21c74839d4a | `Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/WeilSiegelFormulaUnitary.lean` |
| P | 43 | 0 | 3573a39c7ff5cdc951c9a2a405c8b1c614fc0d313d23440704dea8b806bea4fe | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SiegelEisensteinConvergentStatement.lean` |
| P | 44 | 0 | f0dfcec83f01dc9f8293b7155deb1e87208aa0fbb2408f1f442b132ea14537d6 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/WeilSchwartzParabolicEquivariantStatement.lean` |
| P | 43 | 0 | 7e08768b129f8543c08c98a9055c6c50dfa88df5546654800a49e6d32ac29e20 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSectionContinuousStatement.lean` |
| P | 40 | 0 | d1ecedcb29f87b924aaf787db16a8e63768f0ab6ecc0f8d1f4c8c172dad28d8d | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ContinuousSymmUnitaryChartStatement.lean` |
| P | 100 | 0 | 02900c59f8766d3897c0162b4c5ccc36df16ca5700bf13cce3a699bd24feb4ce | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SiegelEisensteinConvergent.lean` |
| P | 53 | 0 | c3a9fb3a6b2c23dfed385844ef70f1f536f0aa48ec06306fb349c495934d540f | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/WeilSchwartzParabolicEquivariant.lean` |
| P | 45 | 0 | d43e83636ed8439a0be421d75eaf783bfd465ad1c2dfce7ba54f076efa5abe48 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaSectionContinuous.lean` |
| P | 108 | 0 | 7b5bf9b6ced4bc0aec255be619a3095c6d60c021d0215d233f71164951a37f99 | `Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ContinuousSymmUnitaryChart.lean` |
| P | 116 | 0 | 369fcdd3f8616e96468203b839dcc8f33e1a434bf48b511405e8f6620483f03d | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/AbsoluteThetaIntegralLeContinuousSeminorm.lean` |
| P | 32 | 0 | 5f18bfda4bcdf43b93a0ba0975a8de60cb39d6e1044b7a5712d42f7fb615651e | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/IntegrableThetaKernelWeilRange.lean` |
| P | 205 | 0 | 594fa508230296c88df83a9c484c847a585c2149ecff3cbb2458df27bd34ce0e | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/SchwartzCoordinatesInInfiniteFamily.lean` |
| P | 122 | 0 | 1b9dab08f4441376190faa391fb87c5d92440fd81f9ea338851051692138590b | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/SchwartzMapBarrelledSpace.lean` |
| P | 72 | 0 | 37de79a070e135a0deb06ff67276901fd1328836b166628ae928de0e17e6caea | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/MeasurableThetaSumOfSchrodinger.lean` |
| P | 15 | 0 | 896485a8d2086fee386428fad5cf4517f409de76379e9ae26c68d4f907e2b015 | `Development/AutomorphicSpectrum/Proofs/TwistedProofs/ExistsIsCovolOneRatMx.lean` |
| P | 109 | 0 | e3378c17eb7930ba63b7f841d6fc49de8d95549e10104c56c36c36f9a5352eea | `Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsLinearIndependentSqrtEqSuccMinQuad.lean` |
| P | 11 | 0 | 27754c1e48e5b15083d733f54accfe47a831789105c72201c77431ea3450dee5 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsAdeleCoverModFieldShrunkCompactStatement.lean` |
| P | 11 | 0 | 339dc76ed68860b52fd9b610620dd97f95a6cad4073431b4ae364954d143ef1a | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/CompactAdelesRationalPointsFiniteEventuallyZeroStatement.lean` |
| P | 11 | 0 | 4bf2c5f3c2962d877504c11af1953c82054a446284c0c40fa02bfaffc6a1c741 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/SkewHermitianAdelicCoverOfAdeleCoverStatement.lean` |
| P | 11 | 0 | b13fb86405fec59d8bc5b7ca2b682df7e5e9f66594e0ff15aaccec7c17a74156 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/TensorIdeleNormalizedAbsIdeleHalfAtInfinityStatement.lean` |
| P | 111 | 0 | 082a7a830a6f57af3c287aeadf7cc51b380836a50dac8c0091bdf3cb484d7039 | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/ExistsAdeleRingTensorEquivInfiniteProdFinite.lean` |
| P | 13 | 0 | 904a807f34bf65a11a49d4e48976d92d576fd9abdf7508c9d7bb10ed15521eac | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsCmAdeleSplitComplexFiniteAdelesStatement.lean` |
| P | 132 | 0 | f9b010e8daaa4314353a100fcfff3204e37ef2251e53879ce792e9a30c1e8605 | `Development/AbelianVarietyTheory/Proofs/CovolumeBounds/DiscreteTopologySpanOfLinearIndependent.lean` |
| P | 137 | 0 | 74d4ebf870ab5322a1caf6a9f77c5daa08bac1085609fdc5945dbbe46d092f5a | `Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsOrthonormalOfLinearIndependent.lean` |
| P | 139 | 0 | 6c45049411199e0c3868b54c92720e6a03d8ad3a931e3dc9afe7bfa6a94751f3 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatDoubledPairSchrodingerFunction.lean` |
| P | 15 | 0 | 24a70e6f40867485ee8ad95f5e1fb4a81dce0014cf2a365bb612daba3c38ad3b | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledPairThetaFunctionEqZeroOfSchrodingerEqZerStatement.lean` |
| P | 15 | 0 | 319b320ee21dbc275e91f077ccfad448eef3723a025b1aefce11ecb1b474c1a3 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledPairSchrodingerFunctionContinuousIntegrabStatement.lean` |
| P | 15 | 0 | 7699d531ea654b44a4e5bb766da1c4e46b74b216cd058e324405dee5733d0584 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchrodingerFunctionUnitaryLeviRadicalActionsStatement.lean` |
| P | 15 | 0 | dd91d2660c7d51978c360f7d4e237c7c1acce7c26e0ebb528b35fd376368b428 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledThetaEqSumSchrodingerFunctionPeriodisatioStatement.lean` |
| P | 150 | 0 | cb284e69fcf773eaa6f39c72ef16978cfb8aad8ce6b8f34a56fb75a614c5feeb | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/SkewHermitianAdelicCoverOfAdeleCover.lean` |
| P | 153 | 0 | e7ee96e46694d554892da8428c5ff8a7c7d0edafcb6afb3da6548f781723b64d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsIsArchimedeanAdeleChartOfRealChart.lean` |
| P | 16 | 0 | 618c0c3d15ebaed77e218fa9a6b8e1023e0b789197a19c409d2731a469fe97c8 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsThetaFunctionSchrodingerFunctionEqStatement.lean` |
| P | 16 | 0 | 84a45e481ee1bceab589fcafa311d3d08b9414e5ea40deb15568de2eaf214ecb | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatDoubledPairSchrodingerFunctionStatement.lean` |
| P | 16 | 0 | b8cfbc8387d206f86800007ccac4f57ee292223ea5970175f5ed3e079424d708 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatIffMemAdelicMatrixSchwartzSpaceStatement.lean` |
| P | 162 | 0 | 002789e4635bc03d7c23fef9c27ac375db751f0ec2874b9d411ffb029471759d | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/FiniteAdeleStrongApproximationModNat.lean` |
| P | 172 | 0 | 31c1328a591a7801bc09aeed4b7c241a2dec091969435abb9abe08a476b94731 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsLatticeAdelicMatrixIntegralTranslate.lean` |
| P | 18 | 0 | 198e168bd55eb6349a6929e5b66883b19712eb84e4a4c0b6faf1c071cb5b4fc6 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ThetaSeriesSchwartzBruhatContinuousSchrodingerStatement.lean` |
| P | 18 | 0 | 29a9168d7dad6c5ecd95067aa1b25ca3d0dc14aba748d8161c520564bd780df1 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixRealSizeBoundsAlongRealParametrisatiStatement.lean` |
| P | 18 | 0 | 3e69f6b5a855b7cf889f0566eec8f18a3f58feac487c4daccbb09c18ec5fa6d7 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ContDiffOfHeisenbergDerivativeClosedClassStatement.lean` |
| P | 18 | 0 | 79639241b1871cec8f65160b9791211d6f4faa7d40baa4da9e6f00cc3f80655c | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasDerivAtHeisenbergThetaSeriesStatement.lean` |
| P | 18 | 0 | 8094118252203485cc41b7fcfd9678b8465b244055d6371b289ed1174bc77faa | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchroedingerFunctionHasDerivAtRealLineDoubledPaiStatement.lean` |
| P | 18 | 0 | 9aeb878eb71956fe5141934e99ae5a81792c7fc263023547cad371ebcde5eb99 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledThetaSeriesLawAndLevelStatement.lean` |
| P | 18 | 0 | afd97bdf4cbc0521925e4805ec4e903a2cf0f140d2889e6d293e92d252a669a4 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatAdelicMatrixOfMemAdelicSchwartzStatement.lean` |
| P | 181 | 0 | 15220fdbe3343f705ae3f3e79fd9fe951fa33ecb860c0d8b2bbc03079a3ff462 | `Development/AbelianVarietyTheory/Proofs/CovolumeBounds/ExistsNeZeroNormSqLeMulCovolumeRpow.lean` |
| P | 20 | 0 | d9dbcd7921edb852037c114e994358c5034b233d31f893e20294114b47d45414 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatIffMemAdelicMatrixSchwartzSpace.lean` |
| P | 213 | 0 | 188fb160eed889c3f983f9030955f00ff256224d4368dd03f5e36f760c956c9d | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/InfAdeleTensorBijective.lean` |
| P | 219 | 0 | f730faebd1ab60d6a7d38bd0bc18452c3656f9ad5f5209555d7e03e28a404691 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MemSchwartzAOfIsSchwartzBruhat.lean` |
| P | 229 | 0 | 8871f8a81de9025a35fb285369dbefed316b7f7b3c6cdb80a7e5c8256782f27e | `Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/ExistsLinearIndependentOfRatIndependent.lean` |
| P | 27 | 0 | 4a303c45978b8bd7cdcb5e18a2835a1edc76aa36ede5615c835e5c4e3fce8779 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsNhdsZeroPrincipalEqZero.lean` |
| P | 28 | 0 | 60f08192e3f121ab2409308806cf5cede244192edd49ed5f480f38838d11fd8b | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ValHalfInf.lean` |
| P | 28 | 0 | d96b083201c57fd383229617e09f285c7cc7aecc8b86c8062d5276577c83b804 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ContinuousSymmFinite.lean` |
| P | 282 | 0 | 9232005d3566d1faff07da52ada4e2e65ce295dd3dc20c83cb0ef847554061cd | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/DetGramSmul.lean` |
| P | 307 | 0 | 544cc15f2555d527ffb72917768ebcd7f9aa335c81621f2b30112c3a1400783a | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsFiniteAdeleBaseChangeEquiv.lean` |
| P | 322 | 0 | 1d989bdea35a11c823fd9679bbf68d6709fb23ed684df1093ef96ce4ba976078 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/OneMemEntries.lean` |
| P | 36 | 0 | ee4d5d3e8031cf9a35d407a60f4afc4f085099c56b4e12fc57087c89bfd08ce6 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/MatrixInvEntriesBounded.lean` |
| P | 38 | 0 | 60902b8f11764f3d2cd66a57f3c7fd5408269e4e54868e64626c2fcd05742ae4 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsThetaFunctionSchrodingerFunctionEq.lean` |
| P | 40 | 0 | 09dcf950ed50ad307f22fb47691a7d33902aeb05e5f9e9886da04f144c1b1b3f | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueInfEmb.lean` |
| P | 40 | 0 | 38fb01144a659520b072ef48f8b871de1504c79269e545e5c8de438566ee00f6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsTensorFiniteAdeleEquiv.lean` |
| P | 42 | 0 | 6c7a3c2c51c4a3715336d49d14323ec7d32735210a4920b8ea4b534e9fb2e3e8 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/TotallyComplexSpanEmbeddingsAndFinrank.lean` |
| P | 42 | 0 | 9bafd4e597d2275aa10c9b755daebed8c170bcbcbee4ee3899e47e4dd9fdd584 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HeightOneSpectrumPlacesOverFiniteSet.lean` |
| P | 44 | 0 | bc8bc01b4e9a582f57b793e8fd9e670bbc43bd72c1757ee779597c9e48ba8800 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledPairThetaFunctionEqZeroOfSchrodingerEqZer.lean` |
| P | 445 | 0 | a75d80d22d2ef29e22a3c65dfb917cb8614dd4b54ac3646756b76253444156dc | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Levelaf.lean` |
| P | 456 | 0 | fa04f80e9f4fb4a9085432849125d95b08edb9cba5de5766fdd885d6ca611355 | `Development/AbelianVarietyTheory/Definitions/ThetaMetrics/ExistsLinearIndependentNormLeSuccMin.lean` |
| P | 46 | 0 | 94388d40be397d6ce8449fed653c9025b8153debbe183c6992a966caf27d4685 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/TensorIdeleNormalizedAbsIdeleHalfAtInfinity.lean` |
| P | 49 | 0 | f1d68681d5cb1d9fabd9dd77b47bf181cb3dd1081c2f189cd69c2b2571c5a6ef | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsRealChartInfiniteAdelesCmType.lean` |
| P | 51 | 0 | 7b362661021cf7d0e09041a40d43320edde30e47468a82acbb237b7b850f6303 | `Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/IsInfEmbUnique.lean` |
| P | 54 | 0 | f92e171de298895e7506d168cbdaea6f8b1e5a4dffc356e37f1bc3faf25f5803 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsIntGeneratorsCardEqOfIsLatticePi.lean` |
| P | 57 | 0 | a233b3b95f62f7fb2e70eb81df677f09186a467287cff492e216b3ade3ff2427 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CmTypeRestrictRealSubfieldInfinitePlaceBijective.lean` |
| P | 6 | 0 | ba1dfba83d3b9d65265af768b17f851f21053f2b7650f3bbffce29f990228259 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/SummableRpowOfFibreCardLeStatement.lean` |
| P | 60 | 0 | 0b04a619710029eec5324e2ce49eb28cbf8f2990668a5895b60d2775297f9bb7 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchrodingerFunctionUnitaryLeviRadicalActions.lean` |
| P | 61 | 0 | c4e1813d1469790a6401c24b03f5abeb0f4bf40a50496d5c40560364be28546c | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/GramDetIndexSublattice.lean` |
| P | 62 | 0 | 6bc51777370ec6d7a20cbb3b8bd9eedffc7f0d05837a002e4f9333fc83f3f136 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/SummableRpowOfFibreCardLe.lean` |
| P | 64 | 0 | bee99ce882d6906bf8417deec7c4e785b3103dcb5993b8b9f2fa25579adec9cb | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsCmAdeleSplitComplexFiniteAdeles.lean` |
| P | 69 | 0 | f224846df26625c7888a5221fcf6a03b1b41faee6d31dcf62d98e69667db2cac | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/LinearIndependentVecMulOfSpanRat.lean` |
| P | 7 | 0 | 2d5e1fa72d671cb57d25793f8d75ce1273888692094778e8019f5d008f044734 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DerivativeClosedFunctionClassSmoothAndSchwartzStatement.lean` |
| P | 71 | 0 | 35e684119af25876beda09f80420d7662b35f1117aa84b4a271736cd20097668 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsInverseChart.lean` |
| P | 8 | 0 | 02e6a25c5c0483c92e53202442e35404406ed1c2ba1a77d85e52527a53f11eaa | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/LinearIndependentVecMulOfSpanRatStatement.lean` |
| P | 8 | 0 | 08ef84586e073dedddcc7f7aea9e08264ced94d294778c7e1b9c865c804a7e0f | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/MatrixInvEntriesBoundedStatement.lean` |
| P | 8 | 0 | 8ccaeab9ec72969bc35e18e180fa610b5e0a9c487874fde79f39f8dc09db502d | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/GramDetIndexSublatticeStatement.lean` |
| P | 8 | 0 | 9c7754ad5a5017b49bd54efa8ffa7556332ebbd7908206b9a22c3a35c022d162 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsIntGeneratorsCardEqOfIsLatticePiStatement.lean` |
| P | 8 | 0 | f97b14abc43a7f75af79fafc462a017d82094f3da8a05e9a9bbc8ba232ceaf81 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/TotallyComplexSpanEmbeddingsAndFinrankStatement.lean` |
| P | 86 | 0 | 8481960836651ced8087d48a3b22465ba1b181f5f0d756b6c12599137f977fdf | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsArchAdeleTensorEquivComplexCmType.lean` |
| P | 87 | 0 | c34f928fabc67eb5f316ceb32465006cd0e2df95affc82ac6f5120783c790761 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsAdeleCoverModFieldShrunkCompact.lean` |
| P | 9 | 0 | f0edf5c07e881065b012517fadb64d584e17c0b88a7323302dccaa0cf3a199d2 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsLatticeAdelicMatrixIntegralTranslateStatement.lean` |
| P | 94 | 0 | 8e3116ef45f62535939f017b805b965ba1ca5fd1111ff837201186d2b44cb78a | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/IntegralFiniteAdeleCompleteSeparated.lean` |
| P | 95 | 0 | 9ade3dc33a5397cf6552648452ef0348925fcddef96d8c0d11fa0efc0ca2992d | `Development/AbelianVarietyTheory/Proofs/CovolumeBounds/LinearIndependentRealOfIntOfDiscrete.lean` |
| P | 95 | 0 | b081cbb79e5bbfed5b79ff3d36b56a5ec2f867202dd2644dc31a2de560af89d2 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CocompactTensor.lean` |
| P | 96 | 0 | a2fda6f93bcaa2b8182e83ef159d213d1531a5d23370314001f0fb215feb0b1f | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/CompactAdelesRationalPointsFiniteEventuallyZero.lean` |
| P | 155 | 0 | 110b9d8a4e65c5d9ab3976e65ce8debfa2b6eec490b6ac39f1e94d59d2dc8d2e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasDerivAtHeisenbergThetaSeries.lean` |
| P | 34 | 0 | 99be1025362bff493bac6dfdb1a4525997452eadf767b653d381c0339f6beb97 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubledThetaEqSumSchrodingerFunctionPeriodisatio.lean` |
| P | 194 | 0 | b71e59d8882016936787c657f4366c9960692221d7fb3453a09e8d8ffa8e0be0 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatAdelicMatrixOfMemAdelicSchwartz.lean` |
| P | 87 | 0 | 90aea28bf01470a44381e203c1b0e36864a4e5c3baadf4bd5c30830c788a7efe | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedCoordinateDecayRealEntries.lean` |
| P | 31 | 0 | 2f1067d6a13bd95b796f9e4486c4bbb8df0d7d809537c4052f174c914cde599f | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedModelSourceSupportFiniteComponentInBox.lean` |
| P | 77 | 0 | 67b6d24cd7c73148e3d4a9fbbf37ed0dec016c151233a3c02df2839a696f2bf3 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeisenbergOperatorThetaFunctionalMixedSourceMode.lean` |
| P | 33 | 0 | 7d9a0664ff26a0a7debe38d915ddff95e707ce790186bb7f4affa67569d692e8 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeisenbergSupSobolevSeminormThetaLaws.lean` |
| P | 42 | 0 | ab6657497034ef7c3274d76f5693c1e565a24486d695f6bb36a7e48e22015b90 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedModelFormulasWittSourceProof.lean` |
| P | 18 | 0 | 47b000cdb2c53efae763662251b4dc1d0e60ea3738c3efb96900d6eefa778e48 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchwartzBruhatAdelicMatrixContinuousLeMajorantStatement.lean` |
| P | 18 | 0 | ccd05e6481c12782f1ed42e747395c16f51fd223575f91e9864ea670cee46737 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsSummableBoundSchwartzMajorantRationalTransStatement.lean` |
| P | 18 | 0 | a86418f6aac1ecf78bb2ffaa971fafbee58b4fb09bd241b96f9054fb505e9cb8 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatAdelicMatrixClosedDerivLinearAddStatement.lean` |
| P | 17 | 0 | 721a747c9cc4b9553d77fbedb58cff92a9b0c5669d5a49644b95145b99b77c1d | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeisenbergSupSobolevSeminormThetaLawsStatement.lean` |
| P | 18 | 0 | 71536cc5b462352684f48593b58d1f3a875c518d90da0c3fe61b37d7d0793c20 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DualDirectionDerivativeMixedCoordinateBoundStatement.lean` |
| P | 18 | 0 | f1c4e1c194d003066e71f90c088fc941d9a486af2e3c4338ce68028aa7a12c13 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixRealSizeLeRealSymplecticPairingSumStatement.lean` |
| P | 17 | 0 | b7c01494b5ca27cf2a36c15430cdc13b71fb7e80365e0392ea0d77b6af3ae48f | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/FiniteAnnihilatorOpenSubgroupInBoxStatement.lean` |
| P | 14 | 0 | dffa9b47dbac51d5a88858b90dbaa286396ab156d27b5de43ac87732c98bbc04 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeisenbergOperatorThetaFunctionalMixedSourceModeStatement.lean` |
| P | 14 | 0 | 69fb353f87dc64f12ac7091232d2bda3cbae067d4ad2d7ee97edd3008c8906dd | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixQuotientPeriodicIntegralContinuousPaStatement.lean` |
| P | 15 | 0 | a819cc8b27619dabda490fe2b1183c73d1e14b02a903b1de031a12391cdd387e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittSourceMixedCoordHeisenbergRestrictionStatement.lean` |
| P | 15 | 0 | 725b831e02789b9ce0c70165d41e4ab48baf2ae9097843ac87c53740e3265cde | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittDecompositionMixedCoordsRankZeroStatement.lean` |
| P | 15 | 0 | 7f6187c2754cc8bfdaed8d5ac125bdf4fe06f5db8eb5e2fe0d0315f6e4f92763 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilOperatorsWittParabolicOriginToPointStatement.lean` |
| P | 15 | 0 | 77c3d88dbf64db98bfc91306f0bd2b6e8e892a2de7a91e6f496fe876cc89a8b8 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittMixedModelUnipotentFormulasStatement.lean` |
| P | 15 | 0 | a98843af6824be89793026f75c7026fe475b60f81a2eb217188aedb67a60735a | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilRepresentationValueAtOriginLeviFactorStatement.lean` |
| P | 15 | 0 | 222777582eb62b3ecb111e3bf93aadea7520a4f97633c30f6e42a7a6b9ff2291 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedCoordinateOriginWeilRepTargetEquivariantStatement.lean` |
| P | 138 | 0 | 3d4aa5698448433be13dcf216685619411890572d2d5261eaa04ea8aa13e955b | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SchwartzBruhatAdelicMatrixContinuousLeMajorant.lean` |
| P | 75 | 0 | 8631abc881b283d2497d90f77be99181e89900bb55526aa67031b5f4e25a15ee | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsSummableBoundSchwartzMajorantRationalTrans.lean` |
| P | 203 | 0 | f497e80cf993f308397bb947c97c5d2686e4650496960c8fc0eae386365b3172 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsSchwartzBruhatAdelicMatrixClosedDerivLinearAdd.lean` |
| P | 121 | 0 | df77b5f85c1133567976f1dfb1d34ba6e5c19c3000f70b6128a9efbd1a665ead | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DualDirectionDerivativeMixedCoordinateBound.lean` |
| P | 66 | 0 | b505e4028c51ecacdc248eee768728ba995226493027458972cf3bdd792192b2 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixRealSizeLeRealSymplecticPairingSum.lean` |
| P | 118 | 0 | 8af89c2b00a6ca65618d75a8d3b25951a85b75a0dad8fa7af7fc44654137377d | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/FiniteAnnihilatorOpenSubgroupInBox.lean` |
| P | 79 | 0 | 24bc73e98941049f2d53a893fbf81a0735dd7eb29761410d4a83efab20a0749e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixQuotientPeriodicIntegralContinuousPa.lean` |
| P | 110 | 0 | 942d55bd40229c57a08ba1e0133f6abec99d5b6b226cc57dfab18d3b57b3d6ce | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittSourceMixedCoordHeisenbergRestriction.lean` |
| P | 50 | 0 | 5f4f3ba49dbde1f0d386356fc9263906a40057c6e2e03fe7cf8e073b8bd2f3a2 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittDecompositionMixedCoordsRankZero.lean` |
| P | 30 | 0 | bb33c36625398438e2fbe5c78b7c10545badf7da2316524cc284c2fc4f9e6c9e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilOperatorsWittParabolicOriginToPoint.lean` |
| P | 98 | 0 | cbbbf0a153da906276de6942fa65db1fdcdc306a26a5c6764606b4f168dadfc7 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittMixedModelUnipotentFormulas.lean` |
| P | 143 | 0 | 994a748f3572d18ca54a896641852a0ef1c0ca6bca2f6e9cb2fd437012c18f6d | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilRepresentationValueAtOriginLeviFactor.lean` |
| P | 29 | 0 | 5cd3239a25c5b777f11b10cde0c971271447e0a5ed9c644819cb49d258f91c02 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedCoordinateOriginWeilRepTargetEquivariant.lean` |
| P | 177 | 0 | 5ca194cecd47d66e4defdfcf4e523d68d68cda7e2baf08be765228427efd6d4b | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixSchwartzMajorantMeasurableRationalSh.lean` |
| P | 155 | 0 | 16818f1f65f25c04fe16fc29ad28b5c3621d65ec325619cffb449d1237018943 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/TsumAdelicMatrixSchwartzMajorantRationalNeTop.lean` |
| P | 62 | 0 | 76a6f7511d6b2573ae75bc73952c52e716f6a1fcd0eabc50546134f088d20a5b | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HasDerivAtMixedModelSourceDualLineLinearForm.lean` |
| P | 145 | 0 | cc997c60c37692df9429c37bdfe796eb690d13d5c8712deaa98078daecd949c1 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/StdCharAnnihilatorOpenSubgroupFinPartCompact.lean` |
| P | 38 | 0 | cd5d913ffd0b03153a860105f8e2dc0bf873103f6cb1267906a71b00bbd33160 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedCoordinateOriginUnipotentRadicalInvariant.lean` |
| P | 48 | 0 | 39ebf9e83fb83dbb9a7c5aaab7948145dfb328620e5f3149c6f16ddb6a5bb703 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilActionLeviOriginEqCharScalar.lean` |
| P | 58 | 0 | fe47511785c97b2fc9a2f845e4f22380a0f9cfd60a0a7eaa406712d66c5a098c | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicGLCircleCharacterTrivialOnDetOne.lean` |
| P | 38 | 0 | 3ccfcbbd9cb89202ca3b182f6639f719086b985cfbdd186d7861e103c614b502 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HeckeCharacterEqOneOfTrivialSplitPlaces.lean` |
| P | 111 | 0 | 2fb968f8cacb00d949ad4684c2b0cbf08cefd0d1d3a00b7cdb9bcb4c22cb8343 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/LeviFactorCharactersSplitPlace.lean` |
| P | 275 | 0 | 475a99258962fd0ceb08a655b9aa25c34c73674b93e60d38f8292af36ef2ead1 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilDatumTransportSourceRationalIsometry.lean` |
| P | 20 | 0 | 28217f15887ff240b770924fc8a5b0b33f28cb6ead278d094dcf223adb2f46ae | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilCompatibleOfSameSplittingCharacter.lean` |
| P | 109 | 0 | 11147bd79688e38184884fe6324609d3f0d4dac9997056f2413236732c6deb0e | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/AdelicMatrixRealSizeBoundsAlongRealParametrisati.lean` |
| P | 247 | 0 | 3fd9bb4d5ee0ac7de9ca7c12a2c69231a6c22d9977a05f45e47f5386a5352242 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IntegrableMajorantCoordinateCosetMeasure.lean` |
| P | 43 | 0 | 9b89179af8551da7ee1c71007c1f08708f75ba17a80abae260313261f26d022a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WittTowerRestrictionUnipotentRadicalInvariant.lean` |
| P | 199 | 0 | 4b5c8e42c2eda7428ec2a39c42c5b6c3ccbfa1df26ceecb48156614d1a1a43ce | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/LeviFactorScalarsAutomorphicCharacters.lean` |
| P | 216 | 0 | 9c633ac05e11201d4079ffe6590d872002ffa7c94cf45477c807f5a1bb3b3f88 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SpecialLinearGeneratedByTransvections.lean` |
| P | 167 | 0 | b8e5e05d1b05f568dc466fc91446ad96b144602c9d756ed71c4f5632a3f9c130 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/StableRangeOneAdelesCmField.lean` |
| P | 22 | 0 | ab714cd1737219099caf892d243f312412f83e53d2e531c3916e31b050783532 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsCongruenceModulusIdelicCharacterTrivial.lean` |
| P | 298 | 0 | 497b77528d655286deb95a84af98a61d781470f3a14ffb3edc57a3dce28c10d7 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsFinPartOneMulInvMemHeckeSplitCongruence.lean` |
| P | 417 | 0 | e49bf9353b5e5a45b7fc24415def87b055f2678dad0b4d88211d4cdc7780b253 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MemClosureHeckeSplitCongruenceOfFinPartOne.lean` |
| P | 43 | 0 | b1dfadcbc5ebdfaace88ac73c0568482ab271d7e55c872c45f11726855a0c7c4 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MixedCoordinatesOfThetaFunctionAreThetaFunctions.lean` |
| P | 37 | 0 | 740584dfe39e39d1beeb73cea3ede38ae3916b412623fbb241a9d7365209b2c5 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsSplitPlaceInvariantFormOfWittCore.lean` |
| P | 134 | 0 | 47a8fb2f0c0242c26bc1b20f8e750b9f98a79850fc5fd45b9994e03732928839 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SplitPlaceDeterminantsWittLeviFactor.lean` |
| P | 133 | 0 | 6f78f7382249391da5329c37439b569c72cca9fd0a3757fe49b8c66ecce93a7e | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsSplitPlaceHalfHeisenbergInvariantForm.lean` |
| P | 227 | 0 | 7fd3eede8ba078c11f7443c8a9ce6531dfef8ee9c3cc8430e4865dba373b9578 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WittTowerRestrictionIntertwinesWeilUpToCharacter.lean` |
| P | 60 | 0 | de24cd8f3ea9abff4657aa77e1f178b84dc1f65727a587b1c40d4cef0cb80d5c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ContinuousWittTowerRestrictionWeilCharacter.lean` |
| P | 111 | 0 | c877a33ad46e4fa7f03049c6e01a4da3df2ab15c54516474b1c1d592b67321d5 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WittTowerRestrictionWeilCharacterRationalEqOne.lean` |
| P | 208 | 0 | bc20fab6df49daf88a9a6775613aa102bca82371e0957028bae61337df5e0fa4 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictionWeilDataTwistCharacterTrivialSplitPla.lean` |
| P | 117 | 0 | 5e084611ecbd64f564c1bd33a73a9273ed6dac70d28f5442999af27c3db69b1c | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HermitianAdjointSymplecticActionThetaHeisenberg.lean` |
| P | 15 | 0 | c20b8cff20ec11d0c5c116ec34f7a88a947b83be265558f0aa073da2ef3df8ac | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HermitianAdjointSymplecticActionThetaHeisenbergStatement.lean` |
| P | 136 | 0 | b0068f6ecd31154061f93adc408d406a5e229ba0b3a535595b016ce73a08e0c9 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittMixedCoordsConjHermitianAdjoint.lean` |
| P | 15 | 0 | 04bd5cd04e97095ea3f29a86a8c91ffe28107ddb8bdfd3b7403a66ea78e7c192 | `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WittMixedCoordsConjHermitianAdjointStatement.lean` |
| P | 34 | 0 | 35782909ae1a93111e6bdabf2c25af8bfadbb668a2a5fcca8049c102c0993663 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ContinuousRestrictedWeilFirstFactorApply.lean` |
| P | 12 | 0 | c4ce5013e77804308fd324767430f785d46f957cb15c4379b38eec4259ebc4d3 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ContinuousRestrictedWeilFirstFactorApplyStatement.lean` |
| P | 62 | 0 | 101307e5cb2c563a6e457907c2eb35344dc21448616d1c0dbdef49e0feaf3c84 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsHalfInvariantFormIsotropicAverageNeZero.lean` |
| P | 8 | 0 | 9d8467a99fc1af4c783fbbf4333c06c7ac4d8ce262a8236adfe36a4b1d3c46e2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsHalfInvariantFormIsotropicAverageNeZeroStatement.lean` |
| P | 138 | 0 | 0a0df89fd31520b3281a72c5ff9527cc073dfbd61737a527a1fd4c5a48dc8f9b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsHomSpaceDualIsotropicMiddleDecomposition.lean` |
| P | 9 | 0 | 36e9c4245a943f49c5ebd8923b2d1ceb763799e89572ed3961594fc6c8fdc2ab | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsHomSpaceDualIsotropicMiddleDecompositionStatement.lean` |
| P | 47 | 0 | 89687aec2fbc4b189ed7ae397d386854d7db52bdbc6b215f439274474c70b9bc | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsIsotropicDualFrameOfSplitEmbedding.lean` |
| P | 9 | 0 | 2c64e3d98683e0e4031d0ae2dde5348158ca4ec5f4f826977cb7c14eb9243363 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsIsotropicDualFrameOfSplitEmbeddingStatement.lean` |
| P | 46 | 0 | 3fd0a0403375557eeb921b3d9bd19e6e6ad5a3e710a567f7d37977ca96938efc | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsLeftInverseIsotropicFrameKillingEmbedding.lean` |
| P | 8 | 0 | 86b2def0a61e134313133345a83e6625214b30fdc8c149d61f655f61b1da0909 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsLeftInverseIsotropicFrameKillingEmbeddingStatement.lean` |
| P | 149 | 0 | ac1af54d6084b9edcfb2c3c9f54c182f330e60a1148552298bb98846124783c3 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsOpenSubgroupHalfCharactersSeparate.lean` |
| P | 9 | 0 | 16b51f53d2fa36f1ef27f70be5f27fd9b1e46d4b4337430a980c924babdd1899 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsOpenSubgroupHalfCharactersSeparateStatement.lean` |
| P | 38 | 0 | 19510a6b2391a418898d24c52d850724ded2e4ad884d43ac6b2691c6ae3b2a0e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsPosIntegralHalfAdelicMatrixLeftMulEq.lean` |
| P | 8 | 0 | 4a0543f06d2fb2d5b402149930bbc37eec14f5b7d9383b5fa5f17619bedb730f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsPosIntegralHalfAdelicMatrixLeftMulEqStatement.lean` |
| P | 135 | 0 | ad9fc0968bfb96fc6fca86a8cbf03b6dc4d08be13a2c85dae2a0b43a4bd0c053 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsRationalLeviScalingIsotropicFrame.lean` |
| P | 10 | 0 | c198aeae19fee5841cf1f8ac2dde627acb0815d1334be2885f5917ab68b756e7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsRationalLeviScalingIsotropicFrameStatement.lean` |
| P | 142 | 0 | 9255e2bb52b0c8b4bbc36ffe07fc8e6415c2f92aa002743443ca36621d6589ef | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsThetaFunctionIsotropicRestrictionNeZero.lean` |
| P | 10 | 0 | 3a221e4032f75552245c90336e47f9874d5c08d98ddd1cc54fd74a79b0cc6f65 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsThetaFunctionIsotropicRestrictionNeZeroStatement.lean` |
| P | 80 | 0 | 2b089f2de78e21e50dac3bf5c840089f475ffbddfddb08bb8e021b2f2550a6e2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsWittDecompositionIsotropicSplitUnipotent.lean` |
| P | 10 | 0 | d2ab28af2c41510e1375906ac3417c8e4be494c162f45a752db216e7d04311eb | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsWittDecompositionIsotropicSplitUnipotentStatement.lean` |
| P | 105 | 0 | 9767822097325c4174960fc19ff1fb54979a2d2279b5cc623cdfb254a523c0c4 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FourierInversionZeroCompactQuotient.lean` |
| P | 6 | 0 | 82cefd76a8c36a6cfc7557f9ca88ee9124d7b74ffd04a913614c6462ed4b4431 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FourierInversionZeroCompactQuotientStatement.lean` |
| P | 130 | 0 | 97b2ac546de3dacac19222335ddb9c0ac146dcae8a063408478f4912ad256a62 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FourierUniquenessOfOpenSubgroup.lean` |
| P | 7 | 0 | 199cb2d899dfb826a1c2146d74a603a096118bc56a67c2eb433ed75c8de4e96a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FourierUniquenessOfOpenSubgroupStatement.lean` |
| P | 89 | 0 | 53a0ef06588472bc61d73cef3848e4204e5af27c1decf0d8f86827e6de9469f4 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HalfAdelicHomDecomposeIsotropicMiddleComplement.lean` |
| P | 8 | 0 | ac56c2093cf269d9390a61688f720efdadb0f15cb9d9dfdddecc653e0cdbfa9c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HalfAdelicHomDecomposeIsotropicMiddleComplementStatement.lean` |
| P | 477 | 0 | 926f55aae5179dea00f0374d17bfe2eece35a2f32b61877e44912f86060e7895 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegrableMatrixCoeffAdelicIsotropicPart.lean` |
| P | 9 | 0 | 897f3e2a98ac199c2ebceab54b8b983c523b749ad275f5b2688662b1b412bacd | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegrableMatrixCoeffAdelicIsotropicPartStatement.lean` |
| P | 55 | 0 | b9094ebd4a51a98c87ff7d88700f8f2faf949de233c5fcb3632d452d158d3ee1 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralEqSetIntegralTsumRationalTranslates.lean` |
| P | 9 | 0 | 47ff646c30891a2c16c0bd35e378cc6a85a5621a51847faba5cb41613b58c3ca | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralEqSetIntegralTsumRationalTranslatesStatement.lean` |
| P | 138 | 0 | a923180ce9fb643d419b97fa643c99f8b7dd057e237282eba4df84bfbd7bbc98 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralHomFundamentalDomainIsotropicSplitCoords.lean` |
| P | 9 | 0 | 1c7d42f5d0015082323a711c677614fa0b3b5ae26ef799f267586121440f7a9a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralHomFundamentalDomainIsotropicSplitCoordsStatement.lean` |
| P | 75 | 0 | c66669b2b1fa5a59462a1929b129ec6abb103a7a40544d4137cae7631c762ec7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralLeftMulUnitaryMatrixAddHaar.lean` |
| P | 9 | 0 | 0697bfcdbcc53bd385a7720772a08e5b091afbfc080d0a0eb5d7381ba57048f5 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralLeftMulUnitaryMatrixAddHaarStatement.lean` |
| P | 53 | 0 | 35d974f17e8ce3a6ae31b97b45b7221eab046791f9117db63f3a1a8f4bd4f140 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicDualMiddlePartsSymplecticOrthogonal.lean` |
| P | 9 | 0 | 8a037ad8d5b6676981c0190c2033707bcb0dec21c3a9464c147316790154559e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicDualMiddlePartsSymplecticOrthogonalStatement.lean` |
| P | 72 | 0 | a2ab31102e283dcdc5ab8624031b91fc6c3d6abd7245498ad0ac65df309676fd | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicMeanChangesByScalarOfTrivialAction.lean` |
| P | 9 | 0 | b77cd2801d0167689e0e435c0d38d348ec1bb2b9d971a3a33e3e4fd45347c666 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicMeanChangesByScalarOfTrivialActionStatement.lean` |
| P | 137 | 0 | 5592e5674965ddb2d43b438ada2c7380c72c11f77f52cd0bc04ee5cfd294cf62 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicMeanThetaProductConjEqRestrictionProduc.lean` |
| P | 9 | 0 | bd9b6f77c98b1c990e2e96f0f2caa5b0ea6414d028038a7ad9e675c54fd926b3 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicMeanThetaProductConjEqRestrictionProducStatement.lean` |
| P | 112 | 0 | 2edc76197a26b7c1f5d63c5cc04ef76034c9a725b34197529d566af4869dcfc6 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicPartRationalCharactersAdelicMatrices.lean` |
| P | 9 | 0 | 19c1888da25df8245c52c39a1c2eeaade70b17a541f1ba3874fe236c66031bc7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsotropicPartRationalCharactersAdelicMatricesStatement.lean` |
| P | 99 | 0 | 78f72aa0df33fda45c851595d03c96acd2a301bd482849784dcafbaf04843ee9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/LeviElementScalesRestrictionNormSqAbsDet.lean` |
| P | 9 | 0 | a784f3b757c0a10279f9ebf1a66c92c88642db2b1727ece806b39544ea8bdddc | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/LeviElementScalesRestrictionNormSqAbsDetStatement.lean` |
| P | 52 | 0 | 34ebe2126f6c903d1b75be6fcc256804525d64e335305424ef7849790bedbb99 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MatrixCoeffIsotropicTranslatesEqFourierCoeffs.lean` |
| P | 9 | 0 | 8e1b9f816fd8dc6e30e56afad4e91d24a3e1db490c685c1c27c873b140662c7b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MatrixCoeffIsotropicTranslatesEqFourierCoeffsStatement.lean` |
| P | 46 | 0 | ba44e289336e930849c4f5d61f02963c330872f0114eaca95b841aa5f23bf831 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RationalUnitaryActsOnThetaRestrictionSmaller.lean` |
| P | 13 | 0 | 1116efb16a91f776e817d0a20df33e9504c3bb74e7e9565bc963ee5ec90e471e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RationalUnitaryActsOnThetaRestrictionSmallerStatement.lean` |
| P | 145 | 0 | 5e4c1971ac229e8aa931f8a34116474156480bb702fb01b64a513db18591d88a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedThetaCoefficientEqIsotropicIntegral.lean` |
| P | 9 | 0 | 88918cbf56366697a40520d50acd4a5f30a08d14018572c3934781a7ffa8265a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedThetaCoefficientEqIsotropicIntegralStatement.lean` |
| P | 203 | 0 | a34cece77218cfc3f456838b7907f8c47e181944b02d7415d35037832d8d8ee4 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictionWittTowerIntertwinesLeviWeilRep.lean` |
| P | 9 | 0 | 561a1322963394e3c3de327b3b085cd14c2955efff3e1836503f3b1d98241f50 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictionWittTowerIntertwinesLeviWeilRepStatement.lean` |
| P | 124 | 0 | bc7309fac422d327284c93492253859211feface57a0ebf55ef30c3412820d0c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticFormIsotropicPartAddMiddlePart.lean` |
| P | 10 | 0 | 1b155d34ba6d18def0e67f37277dfff5735010ea42d4d16f8bb812ee6c8da668 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticFormIsotropicPartAddMiddlePartStatement.lean` |
| P | 58 | 0 | f5bc16432b8dc0034e6c309ce03216a82fe45dfef4a6490451d91bfb3881d660 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticRestrictionIsotropicPartEqPairing.lean` |
| P | 9 | 0 | f96e5e4ebc32e96974838ac17640ff97b727e1fade1fc77d21dec323503f6698 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticRestrictionIsotropicPartEqPairingStatement.lean` |
| P | 90 | 0 | 0892ef6bdd340f85e4164844099477611b7d4d74acefc7d8b37c21a6ddd5e6f9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaProductMeanContinuousPeriodicDualVariable.lean` |
| P | 9 | 0 | d0d0c7bae7c071c47b78decbb81b7b2523d6fba33c1b297527dcf3192d536bc5 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaProductMeanContinuousPeriodicDualVariableStatement.lean` |
| P | 164 | 0 | e5441dfbd416893e2ed9406c16599180c06a04b96e89df7e2a15c031a1be8639 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionComplementTranslatesLocallyConst.lean` |
| P | 8 | 0 | 0a022c2989fd83d42aafb4d0a996eae04bba6c5d68a0c32cf8653f0f25bddbc8 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionComplementTranslatesLocallyConstStatement.lean` |
| P | 184 | 0 | 87ac34ccbfa29df895c88672c74bfd6168d09052519b1ad8e29eb929efa740b3 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionDownWittTowerSurjective.lean` |
| P | 9 | 0 | 968a1fbcba186858ce75bbc67331ccbf7e98b105e629f3445b2482b89326c13a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionDownWittTowerSurjectiveStatement.lean` |
| P | 80 | 0 | 56b459deb7f8af8eaebd4de729cb87c642f78233874d1ea1f204233c2cedbaca | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionInvariantRationalLeviGL.lean` |
| P | 12 | 0 | 93bb3a414199903a14d5aeb092be7a0c3c6668b383880561e2a684846c2ee6f2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionInvariantRationalLeviGLStatement.lean` |
| P | 160 | 0 | b75acd2eec3d7cc869ca1fa3735270dab54134e2ba76085255718e0129fbedd2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionInvariantRationalLeviScaling.lean` |
| P | 10 | 0 | 15efa93a3ebf79ed9ef738a25c97cab595dda0b45c9bdff2e064c3f04759414b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionInvariantRationalLeviScalingStatement.lean` |
| P | 201 | 0 | 7ce5b2e10264837d839add025c82ac55cda0ce78dac81fb36b27e48132d3893d | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionIsotropicSplitSmoothRealPoints.lean` |
| P | 10 | 0 | a71586ad7971716ffca31c75b848fe6d6021d108630a4d52a454ff7c6a6f93c5 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictionIsotropicSplitSmoothRealPointsStatement.lean` |
| P | 15 | 0 | ad489b945d2e652202f434dee06268ce3c1af3621c77aeb86314535ea7c4969b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictIsotropicIndepCovolumeMeasure.lean` |
| P | 11 | 0 | 450612f692c69b60ff12b00cf79cf5ebb18fff94b2b04e9d068387ebca58c1c7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictIsotropicIndepCovolumeMeasureStatement.lean` |
| P | 155 | 0 | 423421408af68d16186db5ca9c73963f627b7363f1c6c321b1655d7c4f87447e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictIsotropicQuotientWittTowerPropertie.lean` |
| P | 9 | 0 | 5865b93c17a1ff8312682ff5cf15dfa1b6149f02bd1112bccfdd129fd43772ee | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaRestrictIsotropicQuotientWittTowerPropertieStatement.lean` |
| P | 438 | 0 | b05cc394945a9ae3d102c3641003f5d0d890f35401af94e71e35356d760f5505 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnipotentLeviMatrixActionIdentity.lean` |
| P | 10 | 0 | 77770e997631d32bdfa3b261d8ca62d1b59003e8f3c8ce3a3fdd5f7458e9c047 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnipotentLeviMatrixActionIdentityStatement.lean` |
| P | 168 | 0 | 00fe85cbfd5c688f0da9e8910fac48075a1ebfa56d6c3afc9dba0b69f51c6b88 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnipotentRadicalStabiliserScalesRestriction.lean` |
| P | 10 | 0 | e933633a5e631e9c4ae8f419a627c270de376742226269c7b5dab62edfb5b25f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnipotentRadicalStabiliserScalesRestrictionStatement.lean` |
| P | 152 | 0 | 99357b0a4ae056e81b5a32c653fab88aa5caab3f3f872715fbf1ed4415f1ffb2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddHaarLeftRightMulAdelicMatricesModule.lean` |
| P | 9 | 0 | 3d6fde05265e0a91e4e38f017d04fd940955f184042889aad20266b5b8fe311b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddHaarLeftRightMulAdelicMatricesModuleStatement.lean` |
| P | 40 | 0 | 7984127348d5d0d94c2570319fc3df7b39e7462eff64367ecf3f9af1c9326292 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqOfLeviPhaseCharacterIntegralsEq.lean` |
| P | 12 | 0 | e186bc1264d488a1712313b8a407b85256806bdf623dbed7d36712e936eb6462 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqOfLeviPhaseCharacterIntegralsEqStatement.lean` |
| P | 257 | 0 | fd68c10f7cad0035866d0d7b20365d195da778060815315f0877c0ca478ba3e7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqZeroOfFourierEqZero.lean` |
| P | 39 | 0 | 992e9678276d79023373c2920a1534ccebdb1663fffd5eb0b59f8806f500aa36 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsConstSqNormTwoHaarFundamentalDomains.lean` |
| P | 12 | 0 | 62999e03316fe7f8b62584ae55bb3a0adba3d8fdb056c70bee40932c840870a9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsConstSqNormTwoHaarFundamentalDomainsStatement.lean` |
| P | 67 | 0 | 6fdcc9ba39638eadfdea16955165d81b14a86fd291a58ae8579812ae9589adc2 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralLeviPhaseChangeOfVariables.lean` |
| P | 12 | 0 | aff231b559c8218d3446fa6dcabd5e58d24bed365cf6737cc5c25aab61c3fd4c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralLeviPhaseChangeOfVariablesStatement.lean` |
| P | 106 | 0 | a0057f25c190da3d515b452c7985e293b8db73e45048df4cac078eb47e9b5284 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralParametricUnfoldRationalTranslates.lean` |
| P | 9 | 0 | f6a5f007a404bf55c2510f8d93fbdc810064d57e8016b43e44f8c849f280e631 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IntegralParametricUnfoldRationalTranslatesStatement.lean` |
| P | 147 | 0 | e944290178c55153310040c24fb1ae4c14dd82f614379822f0907e979095f55f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MixedModelParsevalThetaInnerProduct.lean` |
| P | 9 | 0 | d9fce2a83f43705aef86ae41893de6d81e6214d7bd9eaf1e122bc34001928228 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MixedModelParsevalThetaInnerProductStatement.lean` |
| P | 187 | 0 | c6abef23b88045e7c2aa8ffeb53f115c8db236c9a9ad257da74b1e74389f1515 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ParsevalMixedModelIsotropicThetaProduct.lean` |
| P | 9 | 0 | fe11e2e9e8322f7b9a53c08101a3726d0a1d245d79b90712374a693eadbdc7de | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ParsevalMixedModelIsotropicThetaProductStatement.lean` |
| P | 60 | 0 | f086fceb9e27a0fae05dfcfab3463c3381bc5111c3bc30939a789c322dcf6b82 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedHeisenbergThetaContinuousBounded.lean` |
| P | 9 | 0 | c8b6bd0de7cccb3b75c3e03c419ec5e5fd13fc815adb398166d2645eb1e6936f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedHeisenbergThetaContinuousBoundedStatement.lean` |
| P | 37 | 0 | 4fcfe58640aad74a08ffe5a3b375982cb0de2ff2d2f675ddc9049fcbabc3ca79 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedNormSqFourierEqIsotropicMatrixCoeff.lean` |
| P | 12 | 0 | 9d5a9f3ee36d6f036ad05a262be8ad339efc04677e0fe42b1b886b5477d50459 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RestrictedNormSqFourierEqIsotropicMatrixCoeffStatement.lean` |
| P | 40 | 0 | 6d834aa86ea57473815e1145a027822c106ba138bbc733f0d6cda2e0bf446070 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticHalfIsotropicPartsAddSelfEqTrace.lean` |
| P | 12 | 0 | 2d95a068b7a79e93d7c01bd1dd8fd1917f97eb030372b6731c8790204e1c64ec | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymplecticHalfIsotropicPartsAddSelfEqTraceStatement.lean` |
| P | 34 | 0 | 8511f613c4544d0e84d80d7dad497fde1945d213375ea52c99dd6a8210e80cbb | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/TensorIdeleAbsDetUnitaryAdelicEqOne.lean` |
| P | 12 | 0 | 17388a6406ede754e48a5befec17a51e5a242a4607f66d12684fe93aeaccb569 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/TensorIdeleAbsDetUnitaryAdelicEqOneStatement.lean` |
| P | 39 | 0 | c9e7d6d14cd7fdd957e75bfbc7c2d11c2d27dd5e3376a9b81832545f91f10eb9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaFunctionPeriodicNormFiniteSqIntegral.lean` |
| P | 12 | 0 | 2a4a02f530bc1c7698436ca589e9d848e7e4c3d75ed41e4657c5785d728d893f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaFunctionPeriodicNormFiniteSqIntegralStatement.lean` |
| P | 29 | 0 | 60248bb72ab1b1d9ea38109399c96d4dcb7ac99d63480781e557d8828aa7f51c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilActionIsotropicPartHomOfFrameMul.lean` |
| P | 12 | 0 | f5b678d86de153db2db37bdd6dec7d6341b21acf78ce2f0a8e6399711096afcd | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilActionIsotropicPartHomOfFrameMulStatement.lean` |
| P | 17 | 0 | 28cc68e4a665c1f912a5149506d5317b0c7d7aef45cd1d1f90cbc364bf9e2414 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilDatumTransportsHeisenbergMatrixCoeffs.lean` |
| P | 12 | 0 | 3b2b6813c47124d7e0cadcfe71a9f942e145d63cace4dbb8eff6ac2261126d58 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilDatumTransportsHeisenbergMatrixCoeffsStatement.lean` |
| P | 115 | 0 | 617ff09df6bfd9407c83694781fea0306bfe3dceefe1ae724870e5446755aebc | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaSquareIntegrable.lean` |
| P | 164 | 0 | c765f3d4f1f3efe4a4d9483514eae7abfc0228467ac2f046af03930466f2c3d1 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EventuallyWeilMatrixCoeffFinitePointInvariant.lean` |
| P | 98 | 0 | e2e06ecc9fa48ebc82431e62499af046b6128da066a096d67db30e6794ccb2ba | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/CompletedHomLatticeMultipleMemOpenLevel.lean` |
| P | 53 | 0 | f823bb2fce5b8238261a55fc9bd8c4daccc4d2da05b696dc035894d632e88859 | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/CompletedHomLatticeFinitelyGenerated.lean` |
| P | 95 | 0 | e564093d79336aad4d9a516819f0468f1e66bcffb4342e7e80e3e94796a5d14c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsOpenNsmulCompletedHomLatticeFiniteAdelic.lean` |
| P | 240 | 0 | 74a8529115114c261182bc145c47384d708fc97e29adab3f2747b285ab11f61b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSelfDualCLatFrame.lean` |
| P | 614 | 0 | 4505a2edea91e5561103c459dffc581d9a2b3c7ec1e4421db78dadffc0b0a23b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaSeriesSummableOnCovolumeDomain.lean` |
| P | 48 | 0 | b788e18710bef88ad689a059b1558b0826804c8f545df152900add255dfd03c8 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharEqOfIsOpenEmbeddingRestrict.lean` |
| P | 10 | 0 | 99a92b9030a9122bbeedbb517cd2233656d364fe71ca8db254a0596b587a7d42 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharEqOfIsOpenEmbeddingRestrictStatement.lean` |
| P | 40 | 0 | 3876a89c5672271e63b3229404b765066066582f67c81325d9e930c05456050a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharProdCongr.lean` |
| P | 10 | 0 | d7a2d0766ddf40ccec0826693845f317f70939f37e63c9c35583241a2eb9ed64 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharProdCongrStatement.lean` |
| P | 47 | 0 | d3db7228c26082a21d93be0c491c4707caade7eecac6659e1f677acf047aaa5d | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharMulVecArtinianReduced.lean` |
| P | 10 | 0 | ded9f7a3ab1ba8b441b743a1be44802e46aa9e822a3555074260f7916ca13c74 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AddEquivAddHaarCharMulVecArtinianReducedStatement.lean` |
| P | 49 | 0 | 0aab831923732f3e844e54a89f7fb2b3667534ed3524fdfb76fe989837a36bf1 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HaarModulusOfUnitCompletionsAtPlacesEqProdNorm.lean` |
| P | 10 | 0 | 289370e34ad6a2c255dcd47dbb7fbf5863b3c383b723b299630959ab16ec1032 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HaarModulusOfUnitCompletionsAtPlacesEqProdNormStatement.lean` |
| P | 67 | 0 | 397d531b86fb4243054eca6431e655dd20fcb4723ffbd3f8b0efd60dd19ee7af | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsOpenEmbeddingFiniteAdeleOfSPartAndIntegralPart.lean` |
| P | 10 | 0 | f02d93c92d43adf3705b2fc9ef86d8888b5a4e6095f3aef2ebc2cf3551ac2f78 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsOpenEmbeddingFiniteAdeleOfSPartAndIntegralPartStatement.lean` |
| P | 19 | 0 | 0a7e61b34334744a717b9c63d5fe1c632e3aeaa2872802bf23993399e709ac7c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FiniteIntegersTopology.lean` |
| P | 10 | 0 | 9886dfe44aac3f266937957b9119183e9541c53d39025a55cf96aa186c7e3600 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/FiniteIntegersTopologyStatement.lean` |
| P | 23 | 0 | 13d73a24e43e63d941b980c2ed620d10033893b5166c7d792d1f23ac8e984d8e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsFinsetMatrixPairIntegralOutside.lean` |
| P | 10 | 0 | 16d04eb50f3a469e17413d49717b5321e8caf4ca16de8e0a7f690f01c3974ff9 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsFinsetMatrixPairIntegralOutsideStatement.lean` |
| P | 21 | 0 | 35e6ff2d1e08692409814bee03d8149e19b7883677c2306a45fbb5817aaed02f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsOpenEmbeddingPairOfTuplesToTupleOfPairs.lean` |
| P | 10 | 0 | 205f09a2e85d43bb16a76b6479b18f2835149eb0c6f178bf223c3fb840a888a5 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsOpenEmbeddingPairOfTuplesToTupleOfPairsStatement.lean` |
| P | 19 | 0 | b8a934b05707a00d2a8e941aba840e236ea60d8ad0bfbe3cd9ef0fed843fc9be | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AdicCompletionIntegersNormEqOneOfMulEqOne.lean` |
| P | 10 | 0 | 50f906e4326b5e3f49d11c9996990c21519f4df6d9b96b24f3c53fd3cf45732c | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/AdicCompletionIntegersNormEqOneOfMulEqOneStatement.lean` |
| P | 125 | 0 | 3095eaafe8d87b2f38d8e71a25055c0beb20bb653b0091ef28c43dee55a214bb | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsRestrictScalarsMatrixLeftRightMulAdeleTens.lean` |
| P | 10 | 0 | 6cb340085a8bdb7bbe3e2ac3654e37729be52a536f134a63a57dd3db28a5028e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsRestrictScalarsMatrixLeftRightMulAdeleTensStatement.lean` |
| P | 22 | 0 | da1dca54c8b98da35e0315fb772fc2dcd4c50d24c66337c081a8995e7b54506f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/TensorIdeleNormalizedAbsEqAdelicAbsNorm.lean` |
| P | 10 | 0 | c0180485b2243f4e1a11b9a2ef4b65d13e7ed6587de5f0aa44735e270e58573f | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/TensorIdeleNormalizedAbsEqAdelicAbsNormStatement.lean` |
| P | 286 | 0 | 13587c5bb27b7221a12b152fbb053452fe4935645e819d45bee4c4695e9ae9d3 | `Development/AbelianVarietyTheory/Definitions/Foundations/T2SpaceTensorProductFiniteExtension.lean` |
| P | 127 | 0 | 6955ade5f26e7845be6b6fdd730542378645096a699170f4932d0960d034d427 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/HaarModulusProductFormulaTotallyReal.lean` |
| P | 174 | 0 | b581a2a9d308069f932865030ccad05fc422f6251c8e3a5835c37ec509bb3edb | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/VectorTupleProductMeasureTwoSidedAction.lean` |
| P | 71 | 0 | ee9f5dc6c71d62cd6a9abd7ceb5c7f6f2dae4be5fc4e5f98417d63e9154506f4 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MulVecCEApply.lean` |
| P | 67 | 0 | 24c852113a12d8de7836b44d97bb1d0e6d1085936b25f3524279cd24f702ff76 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/AlgebraMapNormTensorEqProdConjugates.lean` |
| P | 66 | 0 | c885e49b5915d6c70dbc6ada3510e7f813f89f3a3fdabe40502700259108225d | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsAdicCompleteAndCardQuotientAdicCompletionInteg.lean` |
| P | 91 | 0 | 88576eab220a1e72ac88c0c89e4acc3f98974bc70207bebbd3de134b9540888d | `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/MeasureRealValuedLeExp.lean` |
| P | 78 | 0 | 9ae3ddcb914ee7cb4439c310799502b5ff5649875e0ea87250a7b1250047853f | `Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DistribHaarCharTransport.lean` |
| P | 177 | 0 | 8d3cc595252bdfeabf37ff9e9f40203735f911df562932d8ee1b8c25264f65a1 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/T2SpaceNumberFieldInfiniteAdeles.lean` |
| P | 100 | 0 | 7d4baaceec85afcbe7d7be95e3d11839112c3450c3aaaaacc9e8a116aee2e2b7 | `Development/AbelianVarietyTheory/BlockTheory/GlobalSignature/SelfDualUnramifiedPlaces.lean` |
| P | 290 | 0 | 27f9a1ae918399d445b6bcec6ea3f23a0b819422a557d8a5c9d2cebf83dcbf2e | `Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean` |
| P | 222 | 0 | 39cc7ccffe666908d101e506a2cbf8804d5dfe33e55cdeba3c36307169dcae0c | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EqZeroOfCoefficientsSeparatingCharactersEqZero.lean` |
| P | 113 | 0 | cad9161c3a25415142b2ccdebc0c78ba1560e92c963cad83e3bd8fb62779da1b | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsThetaFunNeZero.lean` |
| P | 101 | 0 | 9e2563c4033a4af34468087468259842f79f0fe21ec0d7dcbbbdc6d3ff7fa9ec | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ThetaFunctionEqUnitSmulOfDiagonalCoefficientEq.lean` |
| P | 351 | 0 | 1668888e70fa227353e1014f1b0f1b0ba71c9faa5fe9ddbf190185dca2d2f384 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ThetaFunctionZeroOfInvariantFunctionals.lean` |
| P | 76 | 0 | 7ac5e3fdb360a2bae375c06980fc40426348cb0d2325d10e83730914db69cb1a | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/SplitPlaceAnnihilatorRelativelyCompact.lean` |
| P | 37 | 0 | 003a21014a7ecc1928406a8a11871b3e571dead821185e1226083a5a3aed2ae7 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/StandardAdelicCharacterLocalComponentNeOne.lean` |
| P | 75 | 0 | b72399d9bb588079f15e97b13b9f60a20fcab0dbaea96f83d88699dfbc0dc0c6 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MeanSquareAddFundamentalDomainOfCocompact.lean` |
| P | 86 | 0 | acf213ec4bf3997e8a15233f423d32a8cbedfcc9d2bcdd0dca07e6e3410a3658 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EqTopOfTranslates.lean` |
| P | 10 | 0 | 1c3bc4f810ad2e1e58fc3109bf21d90b1b03138db98786937aed0ee59ace0c95 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/RationalSymplecticPointsSelfAnnihilatorStatement.lean` |
| P | 52 | 0 | 3356555e00639d04253e53864791e1393cf20bda6b1e4bf01adff4cc7eee167b | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/InfPartOneSubEInfSmul.lean` |
| P | 63 | 0 | f2229891d8b4641388b8b7ca113f476ba27bb1108a5373d8e8fd9c27353702b8 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsUniqueIsStdChar.lean` |
| P | 190 | 0 | 4747522dca7e6346f9808d806021675679d2da28c773f3a2b21ade7431f641eb | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/BesselDatumAuxiliaryVectorOrthogonalImage.lean` |
| P | 34 | 0 | 393c7654bb63811197e9be574687b8e729bb7be7274e540148c15d6a7be55a79 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ImportsAlt.lean` |
| P | 341 | 0 | bc3d192144b52fba87838e735a5a44044f61cb59378150c92b2479afb62624c9 | `Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/ExistsSplitIdempotentsOfRelTraceOneModTwo.lean` |
| P | 459 | 0 | 497ff8cfc5057f54fcfb832a243215274e62a3e610b5516eb6d0e5bcdf059fdf | `Development/AbelianVarietyTheory/Proofs/FlagMeasures/SumPlacesEqTrace.lean` |
| P | 129 | 0 | 8be9ab3264722e640a17f8c1e9effff3d6b0d17f28f0addabd3cd1ccbfbac4db | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIntegralSplitIdempotentOverTwo.lean` |
| P | 49 | 0 | 87c61765839dd9a18861ebd570e48a935972565be3d0c588b19b06fc00e823ad | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/OneEqSumPlaceIdempotentsOverTwoAddTwoMul.lean` |
| P | 117 | 0 | 415d44b56e94391bc9b56936a1e7bb46fd41e855f13017ac82df0a2d8c3ff5a9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/MemRangeOfOneTmulMem.lean` |
| P | 29 | 0 | 7b8aa439141712cfd2358b800bd1b270a38d42472c2f2d9cbe689f05b998c8a6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/AddCharTrivialIntegralFiniteAdeleMul.lean` |
| P | 132 | 0 | bbeead60809829c59c94e6d3c427168f63f39339ceca5818ca2aef14e484cd49 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsCharOfTrace.lean` |
| P | 372 | 0 | 0dc2817b2027b194094c3691e16e2abe77dc04e1d36a2ee954d7b7a7c3cdd3f1 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HasDerivAtZeroAndIsTheta.lean` |
| P | 250 | 0 | 9f9127280640afa4f4a0b2815ad8f6198b11acca70b45d723c32bbc42cc8976f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SmulEqZeroOfInf.lean` |
| P | 233 | 0 | b7f54507cad3b31df756a85c3bd90f974e39eb8df63f63d2db5060350d2640b6 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsIsWeilOnOfCoord.lean` |
| P | 28 | 0 | c5090a6fdac16f2b56d3b6ecde76e5e345d4c9b98c868ad9a338a3c0837fadda | `Formalism/LocalToGlobal/BesselHermitianTheta/AllTied.lean` |
| P | 174 | 0 | 74d7401c8060ab04cf86c833177caa6e1b6d036511a62749e47c53e6a142f345 | `Formalism/LocalToGlobal/IndefiniteReal/DatumVec.lean` |
| P | 76 | 0 | 6a798f821953c4aa9bc662c5fee8ec1b7a69d3a0ae4bac0dcb1439803de6a11b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ContinuousOfHeisenbergLevelAndSmooth.lean` |
| P | 36 | 0 | 296eaca67de3cbd61f07bf5c9f1c8d3e5330c3cfd0832b81dbb7085193df21b7 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SmoothIffRealCoordinatesAndRealLines.lean` |
| P | 75 | 0 | 3750e85d978326e83a28cdac26b163b9f3648b9022b1b541dce04613cc738b8b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SymplecticRealPartVanish.lean` |
| P | 85 | 0 | f5519fbb455d5d5c4d90297ef3161e83f8ee135266ea773f73e45e7d43b9e91f | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsOpenKer.lean` |
| P | 92 | 0 | 9a6cc586b6478b60050135910ce9108e42050ca54a520f0aec60017059a394af | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/SumEqTraceOriented.lean` |
| P | 94 | 0 | 504818b731b972c364de7f9e990d00c6fb6dcecde0cdd099f09e539d2577d08a | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/StdCharFinitePartRationalEqExpTrace.lean` |
| P | 39 | 0 | 73db74bd5e3b12cdbe3df7a9bcbb09dbeb0ff1d5bd2202cd09290e9489dd2991 | `Formalism/LocalToGlobal/LatticeGeometry/CmTypeMeetsConjugatePair.lean` |
| P | 49 | 0 | 8d3a6a035eaafb15ffa64a4d76f17f53efced801bf9293c73c55b20f7e5ec021 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsSubmoduleThetaFunctions.lean` |
| P | 98 | 0 | 39dd487071acf6848820f575eedec28d21153f4c079338c9427e439a691fd70a | `Development/AbelianVarietyTheory/Counterexamples/HeightSurvey/ExistsJunkLiftNotVanishing.lean` |
| P | 171 | 0 | fbb93ba8cbd375be97d734f4ae7e80ab256186eec7cb76a2c04b349d21f14f69 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsTopologicalRingAE.lean` |
| P | 144 | 0 | 685a887f87498b741e5e5ecb03cba79d1ee691d8f453e6ecc3c761fadf18b729 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FinTensMemLatO.lean` |
| P | 139 | 0 | 0f7fff3d81182a5116df651e88861653458e0a77b2e72815437418941e381205 | `Development/AbelianVarietyTheory/Proofs/UnitaryExistence/AdelicCompletionFractionalIdealProperties.lean` |
| P | 246 | 0 | 1ef957b81076622f22e4c2b45d762ea20aa628020fa588d98828960aa628aab3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/EmbeddingXiZeroNeZero.lean` |
| P | 189 | 0 | 5ac9e417c27f019f9244ea3721d214697d1364c074f8878978b8376563b82144 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/MapFinNeg.lean` |
| P | 265 | 0 | f3542d293580ee9761a3cb22473a7158b66c825fbf18dd1cd626dc092364e9d6 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ContinuousBicharacterWeilSetup.lean` |
| P | 78 | 0 | 1b3b61e4e413280b1c5bf05cd062b1d75c0c359cbd818b6284671826653777a2 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsRealPlaceSymplecticFormPositiveComplexStru.lean` |
| P | 61 | 0 | 8eb306816c7f512f1706ebe5f2289c4deb85a5efc17851f2a79007944ac0648c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HomSymplecticHalfFormAlgebraicLawsContinuous.lean` |
| P | 114 | 0 | 2cbf8e344b7fee9b24af7517b633eec3599c2e402962e964a5617fa50969f981 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FiniteRationalPointsCompletedLattice.lean` |
| P | 171 | 0 | 60fd662d6824042e1bd8f6ac9fca64d19ffacf1f9ea30039d514f7c20048518b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsSemicharacterCompletedSelfDualLattice.lean` |
| P | 36 | 0 | be9c0f7b90f2a8d670f790997e764413d13d0cdc83f4b2277df2ee1124172752 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsNormaliseMeanSquareOfCocompact.lean` |
| P | 6 | 0 | 6dad0d4b66cd39d64e8cd6cb4381e042ccae50db4b851f189933103f47144d38 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ContinuousBicharacterWeilSetupStatement.lean` |
| P | 10 | 0 | 2ba2c09469690f5af59c307d72ee8c7e84bdcdefe32d5084b1ce9a1534a3666b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsRealPlaceSymplecticFormPositiveComplexStruStatement.lean` |
| P | 10 | 0 | 685d6d24f8fb1aa9d0f4ba584cb25a31499f7a8739bc36d354be384c7b676518 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HomSymplecticHalfFormAlgebraicLawsContinuousStatement.lean` |
| P | 10 | 0 | 781c25b0852d989cfb414aa251e57b1ead3e61b95de8967617dba5f5f409b5c1 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsOpenNsmulCompletedHomLatticeFiniteAdelicStatement.lean` |
| P | 10 | 0 | 8eec6bb1d1c0cd8e978169f5bfc44be24faaa4f806fdc92e887daed5bb96b871 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FiniteRationalPointsCompletedLatticeStatement.lean` |
| P | 10 | 0 | aa30062d2f35acde733459edd2d8f005124e888d06676c31d6dc31f4748822aa | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsSemicharacterCompletedSelfDualLatticeStatement.lean` |
| P | 7 | 0 | 941f4d0a8dbeb9d92f5655e8fc9435f4b83071eb121d052bdc0694d4c7d14895 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsNormaliseMeanSquareOfCocompactStatement.lean` |
| P | 37 | 0 | 37e96100bc460d33fbb6e57356ece9b17aa6aa04d9c5dd855e1392382bbab0e3 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsPosMulNormSqLe.lean` |
| P | 82 | 0 | 3270d705910da689f6aac259e6104a7fe606417a6c4933b209129879ceaa7b07 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/CharSeriesExistsNeZero.lean` |
| P | 128 | 0 | e7f3bcbe81668455c96cd483a4494106e8a9a377c1355b02a4d5d0d5516ebae8 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SummableGaussianCoset.lean` |
| P | 131 | 0 | 6de15ef8b7eea63035fa9912bf10d42d773286b249b3be4dc41aeecc1afe590e | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExpSeriesContDiffAndHasDerivAt.lean` |
| P | 81 | 0 | b8303ee400af5b973818b09592a695afb43125285c569323d8c001fd67830d6e | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/StarTraceHerm.lean` |
| P | 48 | 0 | 158183ce0d23a2ec8e027b5852c2bc7c4d2d27612758eaefa135bdcb802b5c13 | `Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsIntegerMapEqHalfOneAddSqrt.lean` |
| P | 9 | 0 | b77e795f3dd34de5652d75654cf08428e740911e9406101c09ee4be648b11206 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SelfDualLatticePairingDualStatement.lean` |
| P | 285 | 0 | 281c59a84d9d53d87a37a3e513fd443c3867b567968b6528703c635ece98ea62 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SelfDualLatticePairingDual.lean` |
| P | 374 | 0 | 577596e01b3b00befdab03937670c2cd15071669dd06d5d39fdd3d6b68547632 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ComplexEmbeddingHermitianQuadrupleSum.lean` |
| P | 9 | 0 | 9a4f6fd51563fcea85f22e62cbcf28877274dedf18a555ffefc4db2ee22e4a7c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/AddCharTrivialIntegralFiniteAdeleMulStatement.lean` |
| P | 9 | 0 | 262dacc941778d37f6c00648226f887a3bc365003196582763a2774835b7e8a4 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsDualFamilySelfDualHermitianSpaceStatement.lean` |
| P | 9 | 0 | 2af777d55c911beb484629bf9d9eaa51f5df608d5ec9d710476aa004b96311b7 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIntegralSplitIdempotentOverTwoStatement.lean` |
| P | 9 | 0 | 62cc50734d0e738ed03297aea9da86bc6362a0aec0b1ce8301b1d1e1271c8ad5 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/OneEqSumPlaceIdempotentsOverTwoAddTwoMulStatement.lean` |
| P | 9 | 0 | b4fcb75e0be75022b06b090aaf45d9d9d3d36dc2589c13e01185dd550809654f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RationalHermitianRankOneLatticeSelfDualStatement.lean` |
| P | 9 | 0 | 9283762545634dc485f8a390f7199b41f5490549299d7ef4cdbecffb4d3f4065 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ScaledMatrixMemRationalLatticeStatement.lean` |
| P | 9 | 0 | a9957b1cb27deb9109b0b034cc68ae8d6a8cf2335030ffa3cb66dff836bec253 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/StdCharFinitePartRationalEqExpTraceStatement.lean` |
| P | 31 | 0 | 6f9aacc32aeccd39429a82c07026b05f030dd1ccef60873623ab3d6d22515319 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ProdLeftEqMaps.lean` |
| P | 46 | 0 | 87224290612f21152f04d28566923d65c11bac2089d3cce2948760634416a4a5 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/RealAdeleExtAndStandardCharacterFormula.lean` |
| P | 53 | 0 | 7213d91303bea2179bf08401565d5171b817ab7457c78a52e8b6c7eb7b5efe22 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDirectionalDerivFormulaAndSmooth.lean` |
| P | 63 | 0 | 1ad58d817b2c62ffc23ea1213a4b89c1395338119b98870b4fa255a68900e35b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SymplecticValTauCompat.lean` |
| P | 91 | 0 | 5cfcfe3a7ffa3edc78f83720e394066703f185500f6cc98592c2d57fd3d05c97 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsDualFamilySelfDualHermitianSpace.lean` |
| P | 163 | 0 | 8b4cd41047cf30247ac05444113a53a23f4bb72417d7fdbabc066135bac23fb8 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RationalHermitianRankOneLatticeSelfDual.lean` |
| P | 132 | 0 | 1dce489946916b1f95d8551b4b1a52bfc311a0b9759c3a6d83cf086c96c9b0e9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ScaledMatrixMemRationalLattice.lean` |
| P | 515 | 0 | feaca6be9c82f6b188b2824edff9ec69f0a1cfeb46000ccde8b3e1cbbc6d5607 | `Development/AbelianVarietyTheory/BlockTheory/HeightDefect/AdelicUnitaryGroups.lean` |
| P | 142 | 0 | 53319867a10f31060441234a73440530b390e8552fc559119b7146242f71cb57 | `Development/AbelianVarietyTheory/Counterexamples/HeightSurvey/StarPurelyImaginaryEqNeg.lean` |
| P | 89 | 0 | 9586e3841a99660333b17320d59e1b9e966c455b93a973718487840f1cd9b32f | `Development/AbelianVarietyTheory/Definitions/AdelicHermitianForms/SqSubLeNormSub.lean` |
| P | 290 | 0 | 6abe13247e0cad39e1daa2afc46837d397e9f5deaa65b3a41f1cc0f53489ad9c | `Development/AbelianVarietyTheory/Definitions/Foundations/RootOfUnityEightQMemCoeffGaloisSubfield.lean` |
| P | 64 | 0 | 00dcefd6d5996fcd5301bce9ca6d4cc62cd127616aadf09b0b17705a03e22934 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HigherUnitsLeSquaresHigherUnits.lean` |
| P | 31 | 0 | b9142434a8fcb3a99f179a057bf6abd765d814fb3977392f65aa10f1cb0b8112 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SUnitsSupUnitsLocalNormsSqrtNeTop.lean` |
| P | 62 | 0 | 9afc2781110d10a8f9506a79bbb6baf72f0e4f12f29db505d0b78fe244757766 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/AdelicUnitaryActionAtRealPlace.lean` |
| P | 46 | 0 | 510ad3a05ccede51cf9d51904c874c443b2fe373a85c20fba534fbef07d2c811 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/BddAboveOfSpanningPeriods.lean` |
| P | 76 | 0 | c3f474436e0544ebb2628ab72c5def44f885b008c41b81dc7ec2e561e0dc06e1 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/CanonicalCommutationRelationsWeylNumber.lean` |
| P | 55 | 0 | 2296bf54dde05f3af00175e487dc2ff60553cc0328d1a8792c7523a1dbabd3e8 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ComplexStructureOfInvolutionsProperties.lean` |
| P | 90 | 0 | 2b985e721fb8ca44d7d29e0d3ebabc536a05eb21d2ce123284b99fbf39514c13 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/EqZeroOfCreationEqZero.lean` |
| P | 44 | 0 | 6bd9e2a8da016de15341fa821b1f3c9d877ccd5d635ae118377403de6d0d6fa3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsAdaptedBasisOrthogonal.lean` |
| P | 8 | 0 | 29ab0c23f020c8b1dc1f91b7bd8b4c3dec71cb959ad8052a011a5ea3026b49bb | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsAdmissibleLocalNormMemSUnitsSupGlobalNormStatement.lean` |
| P | 53 | 0 | b8539fde50a4f4140932085851f76e6cc63c8ae8772769c39f9fe5a06b18a249 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsHeisenbergDerivativeLinearOperators.lean` |
| P | 116 | 0 | 1da3083753928a6de58b9bd7f266f2e82b8f05bab4316384a7f8e812f39da0b0 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsHyperbolicCompletion.lean` |
| P | 113 | 0 | 0dd87706b9d05344e08d0f4c6df52156e64bfe428d33f3b82b382cc3616c636a | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsIdeleNotMulNorm.lean` |
| P | 45 | 0 | 6060962620de727ef7f57faf49ab47ea6c14793d8bc0a2fd6190005f4658003d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsPosNatMemOpenAdeleSubgroup.lean` |
| P | 85 | 0 | 6bf1c07658183c4df7b4103ca3d6222aa2ce3a9b8372e8388d633bb8bd209f7c | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsRealPointUnitaryWithComponents.lean` |
| P | 151 | 0 | f9d0d17287a59d28c37dfeb010b2be3b9f3ab6dab25404a641045b3d39f33283 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsSignatureDecompositionDiagonal.lean` |
| P | 47 | 0 | 43761e43c05cb49ce8e3da19803ee51930b0c1df77f78a900e8876b0f4536f47 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/FinrankAddTwoMulOfHyperbolicPairs.lean` |
| P | 79 | 0 | 2001d357193528122d391a5f540e979a9206193a8d0a1af3615307ced8fa6ade | `Development/AbelianVarietyTheory/Proofs/HeightProofs/FrameBasisMatrixOrthogonalProperties.lean` |
| P | 79 | 0 | 2fd5ece24da95cab25eb1d5abfa8889646f99b6c7cc8cac60e35aad5d74d306e | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HaarUpqIsMulRightInvariant.lean` |
| P | 80 | 0 | 2449ea14a4d62bf10607c247db312695cea10fe1d3dbf86f4bc7b9fd89f1a26a | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDerivativeCommutatorRelation.lean` |
| P | 27 | 0 | ec2e8efd695dbdd184523f3c84908582f433ca11fc02c9cc9a3cbe58f2916de0 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HeisenbergDerivativeQuasiInvariantAndLevel.lean` |
| P | 81 | 0 | bdca0739e66d7320db59d432cfe162d7ca0e4e44e2785074870804701b7ce5ef | `Development/AbelianVarietyTheory/Proofs/HeightProofs/HermitianMajorantIsCartanInvolutionAndCommuteIff.lean` |
| P | 25 | 0 | 9e5ddf59f325f3d471943c71bcd90fa93e3fb5e2a595dbb5d7a009da6a84478b | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IntegrableOnFundamentalDomainOfCocompact.lean` |
| P | 49 | 0 | 284290a545a0bfac95713c688d0fd9775ed8a43356b9b507c801b4d7660afc07 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/IsKilledByOperatorProductsSuccCreationApply.lean` |
| P | 70 | 0 | 83b8b5d363f937735624996cb81d8b31877ef65ba5e38aaa1ea93abcac8f9a91 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/JpqMulMonomialEqMulSignDiagonal.lean` |
| P | 101 | 0 | 29d7411f3c523105c33b07937fa7616f92426e89d9a22cd4e426073953f719a2 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemAdelicLatticeIffLocalSelfDualCompletion.lean` |
| P | 106 | 0 | e7a06310aa6ff7bc9c244e3e13007c743f3f271fe33f58460a7e688f82bd939e | `Development/AbelianVarietyTheory/Proofs/HeightProofs/MemOfIsKilledByOperatorProductsVacuumCreation.lean` |
| P | 53 | 0 | efe8b1bb2e4bcdbb08b71b1a6524211723fb9800c25ff00a4cfe4e9dacc48535 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/NegTraceSymplecticFormComplexStructurePos.lean` |
| P | 71 | 0 | cddff6025d8d64fe58b93cdd32337378137f1b34ad406964a58dc32c43c0b4ec | `Development/AbelianVarietyTheory/Proofs/HeightProofs/NormThetaFunctionPeriodicRealVariables.lean` |
| P | 91 | 0 | 6e9edb799e3a510aae1449e1f1c006a089e19e5d32ff5cf9923bd57612eaa5e1 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/QuadraticExtNormFormOverAlgebra.lean` |
| P | 197 | 0 | 1c96a31401097cc1467bc9751584c774d240915176febe2a0e977c327b96f1fe | `Development/AbelianVarietyTheory/Proofs/HeightProofs/QuadraticFormIdeleValuesMemNhdsOne.lean` |
| P | 131 | 0 | 09ca4f12d9042354b14a11a8b7aa9bf10ae22e3c5de94ee27642e9cb5ed0933d | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SignInvolutionDiagonalIff.lean` |
| P | 82 | 0 | 7f8f905372bc5b050b7173475ea9412d7840397a9b9cedec5ea28e41d6edf502 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/SpanRealProjectionRationalPointsEqTop.lean` |
| P | 332 | 0 | 4ac1f812b6c31515ec57cfdb871f57939256277bc124492e1ad0d6d4188ae27c | `Development/AbelianVarietyTheory/Proofs/HeightProofs/TwoStepUnipotentCompactModSubring.lean` |
| P | 151 | 0 | 762637f72527bd94044e0917fee3a93f2512c627d23f6c309f73652ed48b985c | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NegOneNormFromCmFieldFiniteAdeles.lean` |
| P | 49 | 0 | 4f12ec8d04926407be0e73f26e83971e03b07bf2e3a7ab4fe3b3c9c7e837773c | `Formalism/LocalRingCardinality/DataCD.lean` |
| P | 412 | 0 | 00fd99cf98eb13aa7b8f86e56d48d87b0aa3000c865b8905a92acf8381c2e67e | `Formalism/LocalRingCardinality/SpanPowerMembership/Spaces.lean` |
| P | 326 | 0 | 81829da216b258bcfbd912174fac09ac9837a49552f36b87ac4dc5ef090750ed | `Formalism/LocalToGlobal/GlobalTheory/GL5/FamilyMassVolumeIdentityOfClassDecomp.lean` |
| P | 106 | 0 | 53d8e4e6395e8872ae98da93731ca1ebd28194a090cf7c5107cd84c2aac20112 | `Formalism/RealPlaceAnalysis/RealPlaceTaylor/ModularCharacterEqOneOnExpHermitian.lean` |
| P | 326 | 0 | 3fec9702ca818f059869195daa6fd6093d16f6a2faff90fa70fbecb2ab585a0c | `Formalism/SharpRestriction/InertJacobiLevels/HostFam.lean` |
| P | 40 | 0 | e78bd08d39a3cddd2ea4d08bdd5d2cdd6d13ad545646b7718fdeb23c9ad3350c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsSupersetMemSUnits.lean` |
| P | 8 | 0 | dc3473654ce5bfaee24ad55a83b428f26fda0ea7354319612e2c015c59d5105a | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FirstInequalitySUnitsStatement.lean` |
| P | 54 | 0 | 1b39d0c821bfecbb7d59ed67d39bdf4565999d8989cd5591e2db28b02d074aed | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSquareOfValuedSubOneLt.lean` |
| P | 8 | 0 | 88dcddad0f30f7793477d5a6fce87857f0d9c26bfc6ebf59a989f0e4537c161b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoPowLeIndexLocalNormsSqrtExtensionStatement.lean` |
| P | 140 | 0 | 673e243c9cd23b97c99c46cd892d92a1b4d06d131cb2035ffba0c6cca919196c | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ExistsAdmissibleLocalNormMemSUnitsSupGlobalNorm.lean` |
| P | 33 | 0 | 1e75aa2a919375679ad885ac8e253b5303b03c85dcc14d8139ce9a07a3958ae3 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/Imports.lean` |
| P | 23 | 0 | d15d8807a7f3cc9e544d6311a364e60b0a7a2f296247c159452a4f4a7c83eae1 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/ImportsBis.lean` |
| P | 97 | 0 | ac7891ee6aebcd03e4b443e4cb1bb077e8060556dd0b5396f932274c7f14db31 | `Development/AbelianVarietyTheory/Proofs/HeightProofs/UnitNormFormAtOddPlace.lean` |
| P | 231 | 0 | e71d26741a48ddf073b4b7304c28b9f6ce9a171b0525624c663bb9c4e4af5af2 | `Development/AbelianVarietyTheory/Proofs/HermitianTraceForms/ExistsOrthogonalBasisDotProductApplyEq.lean` |
| P | 106 | 0 | 12dc87e0dc525fa6d7a4b77ccb44b6bac8110526acc2cc5e7fb579ab9a93e390 | `Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsRootQuadratic.lean` |
| P | 806 | 0 | e77474f6096db0f6ddb3bdee66fe844094a810de87ff53f8076283d5a98dd285 | `Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/InvolutionInvariants.lean` |
| P | 83 | 0 | 7be801969b3d1a84edb2c327061828f31a0ba1cbf413e4f3054810e36ad3e439 | `Formalism/CyclotomicNorms/StatementI.lean` |
| P | 18 | 0 | ddc6b53580f765d868acda0d5a15ae4721befafc59e685b71fcb15da068bc23d | `Formalism/FockGram/SymGramPosSemidef.lean` |
| P | 161 | 0 | 8f7886ac101067d2d3bacce25d52046b3d8cef389b7f019fa16e04c9512b0d6c | `Formalism/LocalRingCardinality/DataHost.lean` |
| P | 122 | 0 | 0185bc2770a6a3bc169f4753cbd32d328ffe34a1e2f5c1e38160a9e3c277210d | `Formalism/LocalRingCardinality/DataSpaces.lean` |
| P | 553 | 0 | 675977022536c5476d0254fc7fb26dec69fed7894b72e45e65432f933b6c61bd | `Formalism/LocalRingCardinality/DataTheta.lean` |
| P | 266 | 0 | ae37b35a447b62d96ab41a4ce243cddc55411342eb129b85507e924ddacf4069 | `Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean` |
| P | 43 | 0 | c17833106964a046354c5227c0e4fc1c44c9bf63a177171adbe8c936ea9ea88e | `Formalism/LocalRingCardinality/SpanPowerMembership/ExampleRanksRankComplement.lean` |
| P | 284 | 0 | 585d09f9d7e1d1203d3506a4e484da94062f50d1bdacb1f3d2f429d3aad20b3c | `Formalism/LocalRingCardinality/SpanPowerMembership/Places.lean` |
| P | 102 | 0 | 09fc01904439137e660bcc6e095c52e7169976ef7425a63c1a0a06e38fb417ba | `Formalism/LocalToGlobal/BesselHermitianTheta/TiedWeil.lean` |
| P | 30 | 0 | 9984c5dff44620fd42a4349f947ec9fafaeb732d83cd9b7af7a3534d8174f4ef | `Formalism/LocalToGlobal/GlobalTheory/GL5/TheoremTwoFamilyOfVolume.lean` |
| P | 29 | 0 | 034a8f3d4a8f88fa6de10c4762ca8fab0b79417bea85632e300082a9c258a4ab | `Formalism/RealPlaceAnalysis/InstMeasurableSpaceUJ.lean` |
| P | 73 | 0 | 00aded6384773222c0f8a455d44f5c95be7529cc8e13ca1c3116b2c2842eab42 | `Formalism/RealPlaceAnalysis/RealPlaceTaylor/ComplexificationHolds.lean` |
| P | 254 | 0 | 6b1da6d4a7739a4891838e9f7c06b6f62e97f399851bbde8b55cefe5252a7180 | `Formalism/RealPlaceAnalysis/RealPlaceTaylor/IndefiniteUnitaryPreservesForm.lean` |
| P | 222 | 0 | e4b10d6c1e3cd33bf0848f5be682e261bbbbadc497465f6c2f0b8c6dd426e27e | `Formalism/RealPlaceAnalysis/RealPlaceTaylor/MemUnitaryGroupIffMulConjTranspose.lean` |
| P | 90 | 0 | 1f0d512720cc15737930d7ba69541d2ee5eee5d7afb28d107fbd7148b16e69b5 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/SignatureConjugationInvariant.lean` |
| P | 298 | 0 | 4d1bc52a2a286e3d1b8d8d9ec21d5bce49a4cbbc4f2dec2f6117a17ad5f42f22 | `Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Stdform.lean` |
| P | 463 | 0 | b765c6d743a40d7d4d8d5da9d61d146528e36ceb079e2282ba06caad13009489 | `Formalism/SatakeDualWeyl/Statement.lean` |
| P | 543 | 0 | 53ef6b161792417a13048b6d35f0771407c570f655abf70693e813abe0a406f0 | `Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean` |
| P | 638 | 0 | 11453add42d0e5cf45e505cfde1af0ae510877e275995b3930ca2ca8f58216da | `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/NonemptyFieldAxiomsCyclicPow.lean` |
| P | 30 | 0 | 9ae4d54aa0dd362609c8969a7db16b92812f2e2ca7001d267dee7557962423b0 | `Formalism/TameInertiaTowers/TowerFieldFoundations.lean` |
| P | 70 | 0 | 0308ac8195aa4c432101abca78f02af0e6a0e708234b89be8c6357318089db35 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/EvenNormsOfUnitNonsquare.lean` |
| P | 85 | 0 | 1f73f3d803212dd18611adb9244c553f140d951f6f9273447f0b8228cdb919ee | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsAdmissibleSupersetFinitePlaces.lean` |
| P | 54 | 0 | 646c20cc342802f3f4123534545fb72b8488a7a0eea2f6bb33c6af8439969e3b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIsQuadraticSqrtExtensionOfNotSquare.lean` |
| P | 153 | 0 | 1522750df4b63f74621f5b9106bf29825994e10aafb597b06db562b4351c9940 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsTwoPlacesOverOfIsSquareLocal.lean` |
| P | 142 | 0 | dfe1c5f569fd227a2f955a3f4bb9728df77b6a21f42b8c91aea10665a03fd24f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FirstInequalitySUnits.lean` |
| P | 125 | 0 | 2adfd9ec59437f73fc8fb2c6a6640ff6c3145ad2157b7609ba616f7be23fbd0f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsQuadraticSqrtExtensionBasicFacts.lean` |
| P | 80 | 0 | ddf4cd6c017ecd455e291567c01226e151875b3dfbc39d373ca989658db95f9e | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsSquareMulOfNonsquareUnits.lean` |
| P | 94 | 0 | 6334d277bae1880bc344e5342996f9371c030f2245feef95c2f7a54e7ac94c25 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoPowLeIndexLocalNormsSqrtExtension.lean` |
| P | 59 | 0 | bd433c5451953b364d537a23f971ca00cf1a1550544128103774513c4dc9d151 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ValuationUnramifiedOfUnit.lean` |
| P | 142 | 0 | ac8337c30d806dbf68911c8475f9b527acc14e0901e0b37ee96d06703271abed | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/WithZeroEqOfLeExpIff.lean` |
| P | 8 | 0 | dd8125d4f5f67bac779e3ea323b30affd29e4fdbffce06a95be0a74820a6b216 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsApproxModLocalSquaresStatement.lean` |
| P | 8 | 0 | 38a73e2e3d5e242acb76a6249ca40baedb3bad96e8cfb7a92470613db0659b6a | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIsQuadraticSqrtExtensionOfNotSquareStatement.lean` |
| P | 8 | 0 | 9b0c3481bd0324dc0418da856bd692f67275bf4d12f59af6a37613e480131df9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsLocalNonnormOfNonsquareAdicCompletionStatement.lean` |
| P | 8 | 0 | dc783b4c10082652ff78109b4704aa3c7426ef870b18c4a1ade62cba39c25685 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HeightOneSpectrumPlacesOverFiniteSetStatement.lean` |
| P | 8 | 0 | e5365cfaae476665922e48119096adfc88be4ac5f61f590bb8c654feb2d0ed27 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/Hilbert90SUnitsQuadraticExtensionStatement.lean` |
| P | 8 | 0 | 2ff9eccd704d63e9f418c7ab1d3572952e89ec5f2c117b84c0892c9be40c1f53 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexFormulaNormsInvolutionStatement.lean` |
| P | 8 | 0 | 19624ed810ea3754ae8cddc9467fe60c6c9a0065abeeace7f3791b7709bcb5b0 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexUnitsLocalSquaresFiniteRealPlacesLeStatement.lean` |
| P | 8 | 0 | 372a14dc9a67cd974206b29bc8fb215b4d87d71716eb3297f5659247b2cc3ecf | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsQuadraticSqrtExtensionBasicFactsStatement.lean` |
| P | 8 | 0 | d07504e3de16b3cd701675dfe0deb4e3688e4089b67136fd13d9514d235b1208 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexSquaresSUnitsNumberFieldStatement.lean` |
| P | 8 | 0 | 86aed17d8de1ef31fa6c94d2b537403c259b141c7c306d2f82b0274df70724ee | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SUnitsPlacesOverAndQuadraticConjStatement.lean` |
| P | 8 | 0 | 9eee2838c6eac133b6093d7e5c24660ab49dc9ed8ab27350fe11f625e9318146 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulCardInfinitePlaceLeQuadraticStatement.lean` |
| P | 8 | 0 | 90f62f3804bacbfcaae186b68fc33d472c2a1a8c78713f55f916e1ce8fe61492 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulCardPlacesLeCardOverQuadraticStatement.lean` |
| P | 8 | 0 | 667e6f6290c1fbac6d933eafad318f973644755b41c5aaccee84bc65d2ffb743 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoPowCardLeIndexIInfStatement.lean` |
| P | 44 | 0 | 6776c633076d8ca2dac397e71d67013eddb43fc967ae0f83218d94bb6ccd9560 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsApproxModLocalSquares.lean` |
| P | 133 | 0 | 1954233c1035dfb133ba628e9c8dfc58912447a38a7a91eb3afaf8d1e2b8815a | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsLocalNonnormOfNonsquareAdicCompletion.lean` |
| P | 154 | 0 | a6f5cb36937769929d200425568190173407ca2c1a56a1a0a3c1deef05032526 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/Hilbert90SUnitsQuadraticExtension.lean` |
| P | 14 | 0 | 8a8ee64473c82b9c281256fc54632ab529a4e612af46769c837103c7d769e1db | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexFormulaNormsInvolution.lean` |
| P | 99 | 0 | 7075c415f0364bfb3937d2c4b35b1fe4481eff878e503ae4533d6d69eace14ed | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexUnitsLocalSquaresFiniteRealPlacesLe.lean` |
| P | 44 | 0 | c15992d27cb06a07f8997e83dc3bb529e49e97df3784ebf195b55b7bef021f9d | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexSquaresSUnitsNumberField.lean` |
| P | 31 | 0 | 683b895a81bd60b4d22246ff8e95d4954af256c15d865b02d924b433aaa3b250 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SUnitsPlacesOverAndQuadraticConj.lean` |
| P | 66 | 0 | e5f65cf9c3f215528f7c0265518d3bd37ce0fb047f1fa8e1f46eb5f51d20eb78 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulCardInfinitePlaceLeQuadratic.lean` |
| P | 32 | 0 | 7c854faa64e2cf90f4f0a46c601b5a36ec47ac17f8bd02ed4219ddcabd1ae683 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulCardPlacesLeCardOverQuadratic.lean` |
| P | 40 | 0 | 2a52ee231b9ebe199455196d2d1367318d836b1ff1c43657aaa753e6b2f7493d | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoPowCardLeIndexIInf.lean` |
| P | 8 | 0 | ddb0985b8f0a21d82e8e81aafaaa21ccae1f547ec4e4fe03fb6c53d940bfa397 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/CardRingHomRealEqNrRealPlacesStatement.lean` |
| P | 8 | 0 | 1872928a3e30dd66f384857a6f2ce181bc125e680ecccc438c858ce8884539f9 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsGlobalUniformizerResidueRepresentativesStatement.lean` |
| P | 8 | 0 | 7c889a9b729cffdb8e13f81526f532756afb3567be12f8b44ff31a939271b61b | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsTwoPlacesOverOfIsSquareLocalStatement.lean` |
| P | 8 | 0 | a877f627748ed877f313f8d8f270b7f386f247df71ec749d3f5236c2d79a263c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FinrankSUnitsNumberFieldAddOneStatement.lean` |
| P | 8 | 0 | a69ed0749edba3099f49b1d19d195df3b7a8429ede5788e31e7b9d1769946329 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexSqsTopOfFgStatement.lean` |
| P | 8 | 0 | 463f32e1c8e7507eeab625e5fd10ecdc505e8c64fdafc543854cb3f09de69d15 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexUnitsSquareUnderRingHomAdicCompletionLeStatement.lean` |
| P | 8 | 0 | aade312dd6a0fdf29f16487f1af9524be5d4a2e74338c28948a4edacf99815fb | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsQuadraticSqrtExtensionIsGaloisAndEmbeddingStatement.lean` |
| P | 8 | 0 | acee05ba93f58c062dbcc3ba14ffef1e6a6594ccb09d55387fe6e85cbedaa30d | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ProdAbsNormPowValuationTwoLeStatement.lean` |
| P | 8 | 0 | 8d8bfd14b25c2392beef0b9b99c66b360d603655789232127213ed9a97b5ddcb | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexNormMulRelIndexSqsKerStatement.lean` |
| P | 8 | 0 | 283cb89fcb71a18c84a7550c47f34633b45f39ec901dc5edb10ff2a8b1bfb6c5 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SUnitsNumberFieldFgStatement.lean` |
| P | 8 | 0 | abd2590ddda30fd25c98134f0de26190e7e88b761e12be36258887bd1168f61f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulIndexSqsInvolutionStatement.lean` |
| P | 134 | 0 | 7d870f75b876a3439a356faef3afd97a41b49a6697a4697ea8a9e55449a976fe | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsForallAbvSubLt.lean` |
| P | 362 | 0 | 65e585dc5f1780e23fb41c8fd13d8ee77b17747ae2c0a29ef42708655ee53fff | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsNormalFormNonsquareAdicCompletion.lean` |
| P | 76 | 0 | e839075ccadc40f56a04e6587a4b4f7ad5db98803f1a297fae86beb75f2144fc | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsUnitEvenOrderQuadraticNormValuesOneModFour.lean` |
| P | 39 | 0 | 94f50204a5bf33a076ab4c2c84bc845718dcf11a91843111eb163183e00dec33 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsUnitValuationEqOfAdm.lean` |
| P | 8 | 0 | 2dd917f2c0b745dfaa5129bfe43bc968d1c301f48b6965a82ad69daf20e883fe | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/EvenOrderNormsOneAddFourMulOfNoRootStatement.lean` |
| P | 8 | 0 | 203682e2c4b93ffcadff43f140a80b0c79c07356dc413993fcf0f327ed4b9944 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsUnitMulSqQuadraticDefectStepStatement.lean` |
| P | 24 | 0 | c9e40db082dde134a05e07799af36dc2f88bfb8d4286d4dcf5cad10c12ccfbc3 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/CardRingHomRealEqNrRealPlaces.lean` |
| P | 43 | 0 | e33d573c09cba8cb06e4a1353788ce98516d6fce770d88593078996d2efb5f00 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsGlobalUniformizerResidueRepresentatives.lean` |
| P | 32 | 0 | 9febcf0a8e75bb32c80f5fcbc82b514f6750289c1bda8dd40625183a9ad5c0a0 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ProdAbsNormPowValuationTwoLe.lean` |
| P | 55 | 0 | 051280671123a97c64d4701b936c49239d28be2d503ee85ac13dc7b4812e8dd2 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexNormMulRelIndexSqsKer.lean` |
| P | 77 | 0 | 3d9f6065a217adee32f302bdf6a85184cd9446f3a72ee0effed9ab7467bf8807 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsSubSqLtOneOfTwoLtOne.lean` |
| P | 132 | 0 | 33cec628111279268f1025f3c8bebeebbc02b5355e9729aaf396cc9699904318 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/FinrankSUnitsNumberFieldAddOne.lean` |
| P | 81 | 0 | eef1f65308c28a6c1409fede0ef38adf84f49ff4b413d9253de27ab1409c7235 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexSqsTopOfFg.lean` |
| P | 79 | 0 | 3788da66790dfb33773fa69f824e2bc0b7c0f9f4eb1e2b428da7fa3b23aeb3b7 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexUnitsSquareUnderRingHomAdicCompletionLe.lean` |
| P | 95 | 0 | 0f55a8645ad4721617e028720bac7feda34e13370a9fbb00dfc00fab1f399a43 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IsQuadraticSqrtExtensionIsGaloisAndEmbedding.lean` |
| P | 82 | 0 | aae59a59cbdd09bba1cb0df5a2cafc1e3ac302f6acfcb36ff6e78023dbcd42dd | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/SUnitsNumberFieldFg.lean` |
| P | 101 | 0 | 21086c1a5f4686947dc6851478420832ecbaadf3623e7870df33d20af12d9ffe | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/TwoMulIndexSqsInvolution.lean` |
| P | 49 | 0 | 8e558a99c07d91224674cfd5750d49372439a3253a733e5c7d97627437f18b8c | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/EvenOrderNormsOneAddFourMulOfNoRoot.lean` |
| P | 96 | 0 | 7c3ca1b54477ef0533df0e8b5cb3700cb4297c27c6aa07e07e9d4bec1e21f5ab | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsUnitMulSqQuadraticDefectStep.lean` |
| P | 8 | 0 | e704c837c95a32f6053e1eb5b7153a326c8c718d28fdd73fe884694d1de161ca | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/HigherUnitsLeSquaresHigherUnitsStatement.lean` |
| P | 8 | 0 | 67c5095bf457aa39f99dfec65a69bbdd059e75d269d1de48d0876a3a8674039f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexSquaresLeTwoMulUnitsSquaresStatement.lean` |
| P | 8 | 0 | 34ba976731457b508fb320c48cbbae17cc193beb6a4c16f7f94883148751bb4f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexHigherUnitsSuccLeCardStatement.lean` |
| P | 8 | 0 | 3257ae63b7bc6858b765624607a17325defade836b04f18459046555c778afd0 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexSquaresLeTwoMulOfSubgroupStatement.lean` |
| P | 58 | 0 | 86a6f990501cbb615daf434937adcc6e28649065644628902b6377c7712d200f | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/IndexSquaresLeTwoMulUnitsSquares.lean` |
| P | 72 | 0 | 03fded20724398b7ee26bfdf5aba30f8d88a69c00ea6e5e7b85878ea4b0a5224 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexHigherUnitsSuccLeCard.lean` |
| P | 67 | 0 | a7236f57c07986797fcb8239a5d4abe8c458f5b377463d31cff16bc56e3fdc25 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/RelIndexSquaresLeTwoMulOfSubgroup.lean` |
| P | 27 | 0 | 8aa1888295b68bf3e0a989e9736de12067fee4a723267adb5ef3085c6b531fc6 | `Formalism/FockGram/FockGramProofs/CovolGram.lean` |
| P | 15 | 0 | 281764b2c4de6e3b76f60a0df58a065963ca1094987d3404d9abe6bb85d16bee | `Formalism/FockGram/FockGramProofs/DetSymPow.lean` |
| P | 20 | 0 | 271c7f49c4e0b7267ef2eb2aa2a382b9d7d5a2d91c70273284a8984e14339fa6 | `Formalism/FockGram/FockGramProofs/FockHerm.lean` |
| P | 69 | 0 | b79a4b7a923e030162e372007fed3fe07e90e28e667c73314a7e4d4d40e3874a | `Formalism/FockGram/FockGramProofs/FockPerm.lean` |
| P | 45 | 0 | 5ebda12f989dea20c0d626e4bc05aa1a38eeafa917ebdb52d21f37ded8a62b9e | `Formalism/FockGram/FockGramProofs/FockSesq.lean` |
| P | 185 | 0 | 0be2d967d86032fa40cb795fe100c2b3e8b1907692b3a61d797a087ced2f3928 | `Formalism/FockGram/FockGramProofs/HermDualOf.lean` |
| P | 40 | 0 | 23c5df6359e2803359e6247b03608b68394d49fc2f1ca15f83af97c6ef8cb2f5 | `Formalism/FockGram/FockGramProofs/HermitianTensorMulHermitian.lean` |
| P | 26 | 0 | 10b0a647c23a71b0ac0de006def1f3db9331bf4e671d03a26020feab53594041 | `Formalism/FockGram/FockGramProofs/SubIndexNorm.lean` |
| P | 12 | 0 | 46b1fe525add7e9a8fb9739e57188883c9d8bb8b14957ef4e261d7a0b42e4b01 | `Formalism/FockGram/StatementSymPos.lean` |
| P | 58 | 0 | acb590d883a83b912b86df619a7d5d288572e3c21028c88a478d6beb98186718 | `Formalism/FockGram/StatementFock.lean` |
| P | 31 | 0 | c8a00f7e01448fbada50a1b9d9c20f45146fb02d3cdd60f3d6398b660c4ea602 | `Formalism/FockGram/StatementHerm.lean` |
| P | 65 | 0 | 1508cc05521318bd15a26c5b5dd7088217ab1b71ada8d45c7b6a022974afd2fe | `Formalism/FockGram/StatementLat.lean` |
| P | 31 | 0 | 349d8d9cf4ba80223f6b64a4200579eaea740743d967e0552049fff3956c10c3 | `Formalism/FockGram/StatementTensor.lean` |
| P | 64 | 0 | 010b64893318c1bf975a8569707fec083a55f087cb905dfbc6530fb07ead651e | `Formalism/SmithDeterminants/StatementGram.lean` |
| P | 64 | 0 | c5a60fa83445a676dcd55cd275dd4827713f1a3728c15083ae5f263acfc83e8a | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/MemFrameLatticeIffIntegralCoords.lean` |
| P | 72 | 0 | 62d8bf857ff084e5862dd0f2b0e9330b52fd8bea215e1e7063f971f004138f4e | `Development/AbelianVarietyTheory/BlockTheory/DivisorBase/ToricSymbols.lean` |
| P | 419 | 0 | d7d47e797bae87eb4d91bc2c1ea1f995be3004f2dd7f7b5f3d0cda770ddb2f19 | `Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean` |
| P | 167 | 0 | 6d778eeeee4effe184c9ef7723f80c733afa9cb416705eeee955a73e9a0a3b75 | `Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/CuspAlongSmoothRows.lean` |
| P | 128 | 0 | a0ccbf585a79a94a2221a285a1bf94e79bad825a6f0b94d0ccb5d46dc653264f | `Development/AbelianVarietyTheory/Definitions/Divisors/DiscreteSeriesHermitianUnique.lean` |
| P | 148 | 0 | 1278815c9f959cd9dfe6064301b88cd81b00c21c9fc1d3f0a5e4388d799aed14 | `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/TwistPlacesOffPrimeQZero.lean` |
| P | 51 | 0 | 4b92d40e06d11cc604e7a6e2a00ff898b5cbeb5345e1708f051363320850d704 | `Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsRepSuppSplit.lean` |
| P | 138 | 0 | 4e5eb57a6f9a4a5cef70787405bee8c72036f67baca4a5594f13cec2b860dcb7 | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/BottomExistsIntegrable.lean` |
| P | 92 | 0 | c85037b4b94846dfd5fdf7e61f8b536af4e233526724e7ee4b654afeb789a91e | `Development/AbelianVarietyTheory/Proofs/TwistedOperators/HeisOSumSmul.lean` |
| P | 38 | 0 | 155cb7fe82b77af6a9057fda8bf64f52989746d4f86ec5226883a8a1501995d6 | `Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean` |
| P | 32 | 0 | ce2c05d3c26328a2781aec2fcb58a1506c2aa09d249e144159d2525be67fec09 | `Development/AbelianVarietyTheory/Statements/PlaceShiftStatements/DictAt.lean` |
| P | 123 | 0 | 46f7f6ac25d0caba871c662625e854c1c668fc2ce39cc078d4af5213f7264276 | `Development/AbelianVarietyTheory/Statements/PlaceShiftStatements/NormSmall.lean` |
| P | 228 | 0 | 7bf333731225ada9049e57a2b304c40455942c8e17d2802583cd9b88dffa3a38 | `Development/AbelianVarietyTheory/Proofs/DegenerationProofs/ExistsProductFormulaPlacesFunctionField.lean` |
| P | 167 | 0 | 6c80ade6829f7ea8835b19cdea008762ee8a793e266290c4ae55c03e08d8c8e1 | `Development/AbelianVarietyTheory/Proofs/DivisorProofs/ProductFormulaArithmeticCurveRationalFunction.lean` |
| P | 29 | 0 | 2f5f68343bbcb780518080541a19617586f17c759452e976604934e2282886b3 | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovGeometry/MoriwakiSt.lean` |
| P | 68 | 0 | 4df4f5b95019b6235f981d677303cef49f552618a4ddd638c7116bdf865ce2ec | `GroundTheory/HeightsAndTheta/Heights/OrbitLimits/MoriwakiHSFull.lean` |
| P | 44 | 0 | 83d0493ab356007d117ce9f4a3675a4ee4ccfa8a218234d914cc875088e313aa | `GroundTheory/HeightsAndTheta/Heights/OrbitLimits/PMoriwakiBigCurve.lean` |
| P | 23 | 0 | 236c9ab515e7e42791773bc5f20f329f65d7363af11c2709b0407afc33d8fd72 | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/OfMoriwakiHS.lean` |
| P | 22 | 0 | 87d82a09d61cc9b09bef4c3661881a3b3d3b35fbbbb67777f393f76233fb1d3f | `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/StatementsGridSeparation.lean` |
| P | 107 | 0 | 441bf846808c82c3f13dfdd368bef40a73717e682dc1cbe7d8f78067d1879099 | `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PGridSeparation.lean` |
| P | 53 | 0 | 6b14ad0e21d5d54dd4d50f854f1710cf34652a66bc1c95a4365f33670a61af8a | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArakelovGeometry/KleimanNefness/TargetSt.lean` |

Current batch: 575 files, 72,842 nonempty lines, zero source-risk hits for `sorry`, `admit`,
top-level `axiom`/`opaque`, `unsafe`, `native_decide`, `implemented_by`, or `@[extern]`.

The raw local import closures are much larger: 20,019 files / 3,017,323 physical lines for `sw`,
and 1,939 files / 366,949 physical lines for `udbl`, with 1,925 files shared.  These figures are
import-closure diagnostics, not proof-term dependency counts.  The active audit therefore follows
named theorem calls and records their supplier files rather than pretending every imported theorem
is used by these two fields.

The second supplier batch resolves three important reductions.  The Borel-spherical coset sum is
parameterized bijectively by Hermite normal-form indices and evaluated as a finite product of
geometric series.  Theta convergence reduces the adelic integral to a Siegel cone and proves
integrability by coordinate exponents strictly below `-1`.  The global Weil--Siegel root reduces
the remaining big-cell identity to `SiegelDeg`, where singular Hermitian matrices are put in block
normal form and split into represented and nonrepresented rank cases.

The `SiegelDeg` split is now source-exact.  A radical basis produces a nondegenerate block plus a
zero block under an invertible Hermitian congruence.  Congruence invariance is proved by explicit
equivalences on full-rank frames and covolume-one measure preservation.  In the represented branch,
the frame integral is matched to the Whittaker coefficient by Tamagawa-normalized local-global
factorization.  In the nonrepresented branch, a real-signature obstruction gives an open positive
cone; a Fourier-vanishing argument forces the Whittaker coefficient to vanish, while the empty
frame subtype makes the frame integral vanish.

The represented branch now reaches its measure and Euler-product core.  Standard local Haar
measures and Gram-fibre measures are chosen uniformly over the archimedean and finite places.  The
frame quotient integral is identified with the theta average by an explicit frame equivalence and
fundamental-domain integration.  The singular block theorem is proved by induction: a zero target
removes a hyperbolic plane, while a nonzero represented value removes a nonsingular one-dimensional
block.  Finally, pure tensor identities are extended to arbitrary Schwartz--Bruhat functions by a
finite decomposition, and the finite-place tail is passed to the limit using convergence to one.

The Hermite representative layer used by `hasSum_integral_cosets` is now explicit rather than a
black box.  `PowDvdOfHermMatEq.lean` performs triangular back-substitution, proves divisibility of
the diagonal valuation exponents, constructs representatives by unipotent Hermite reduction, and
derives injectivity in right cosets.  It also evaluates the Borel-spherical function on those
representatives and proves the finite cardinality formula.  This closes the stated
existence/uniqueness/evaluation/counting interface at that file, while its named suppliers remain
to be reconciled before the `udbl` branch can be upgraded beyond source-level status.

The next zonal suppliers are constructive.  Smoothness makes the orbit of a vector under a compact
subgroup finite, so averaging that finite orbit produces the required fixed lift.  Openness inside
a compact subgroup gives finite index, hence commensurability.  A double coset then has only
finitely many right cosets because the corresponding conjugate-intersection quotient is finite.
Together these facts justify the normalized zonal vector and the finite sum on which its Hecke
identity is tested.  `ExistsIsBorelSphRevInv.lean` was also read in full, but declaration-level
inspection places it on the later Satake-bound branch of `PowDvdOfHermMatEq.lean`, not on the
`exists_cosets_sum` path used by `udbl`; it is therefore not counted in this root-chain manifest.

The local Iwasawa input is also an implementation, not an assumed decomposition.  It chooses a
maximal-valuation pivot, clears its row by compact elementary operations, extracts the invertible
complement, invokes strong induction on the strictly smaller index type, and extends the resulting
compact matrix back across the isolated coordinate.  This yields the required block-triangular
factor times `KO`.  In the final doubling theorem, `HasSatake π α` is an explicit theorem argument
and is passed unchanged into the zonal construction; no internal Satake-existence claim is being
smuggled into this proof.

The exact proposition boundary is now recorded.  `Published.UnramifiedDoublingGL` quantifies over
a normalized Haar measure, a representation equipped with `HasSatake π α`, and a normalized zonal
function.  Under those explicit inputs it proves existence of a right half-plane on which the
doubling integrand is integrable and its integral equals two local `L` factors times the inverse
normalizing factor.  Consequently the final `udbl` field proves the advertised conditional local
formula; it does not claim unconditional Satake data for every representation.  All direct named
calls in `unramifiedDoublingGL` now point to files already present in this manifest.  Recursive
supplier uniqueness and a local build remain separate gates.

The first global big-cell supplier layer is now source-exact.  The assembly theorem represents the
Eisenstein side and the theta side as the same absolutely summable family and uses uniqueness of
`HasSum`, rather than comparing the final integrals directly.  Theta orbits are indexed by a
sigma-type of row spaces and full-rank coordinate matrices; a proved bijection plus an absolute
integrability majorant justifies exchanging the orbit sum with quotient integration.  The big cell
then splits on whether the Hermitian determinant vanishes and combines the nondegenerate and
degenerate coefficient identities into one function equality.  Pullback stability is proved by an
explicit matrix right inverse, a continuous section of the finite adelic projection, and transport
of the three Schwartz conditions.  Covolume-one Hermitian measure is obtained by projecting an
adelic matrix lattice to its closed Hermitian part.  This layer still delegates the Poisson,
Eisenstein-cell, nondegenerate coefficient, and height-majorant cores to named suppliers.

The Eisenstein-cell chapter is now expanded through its ten implementation files.  A row basis is
completed to an invertible matrix; Hermitian Bruhat representatives are constructed and proved
unique modulo the Siegel parabolic; rational points identify the adelic parabolic condition with
the lower-left block condition; and the resulting bijection reindexes the Eisenstein series by row
spaces and Hermitian matrices.  Covariance is proved on Levi, unipotent, and Weyl generators and
transported to rational points.  Theta invariance uses the same generator-to-subgroup pattern.
The vanishing term is an orthogonality argument for a nontrivial character on a covolume-one
fundamental domain.  The second term is unfolded through a measure-preserving column-join
equivalence and controlled sum/integral exchanges.  Several named statement suppliers beneath
these chapters, plus the projected `RdEc.heisSch`, still require source reconciliation.

The algebraic heart of Bruhat existence and uniqueness is now explicit.  Equality of row spans
produces transfer matrices `T,L` with `C = T*c`, `c = L*C`, and `L*T = 1`; the complement matrix is
related to a concrete row-selection matrix; and the Hermitian block parameter is constructed by an
explicit formula and checked both self-adjoint and satisfying the lower-block equation.  Uniqueness
is transported through preservation of row span under invertible multiplication.  No external
classification theorem is used at this layer.

The theta-invariance generator layer is now explicit.  Levi invariance is a bijective reindexing of
the rational lattice by right multiplication.  Unipotent invariance reduces its phase to a
rational additive character and proves that phase is one.  Weyl invariance is a compact-quotient
Poisson theorem: uniform summability of rational translates gives continuity and integrability,
Fourier inversion identifies the coefficients, and self-duality identifies the dual lattice.
Finally, an arbitrary rational unitary element is multiplied by a suitably chosen Hermitian
unipotent so its lower-right block becomes invertible; block elimination then expresses it inside
the subgroup generated by Levi, unipotent, and Weyl elements.  The self-duality, majorant, and
Hermitian-transversal suppliers used here remain to be reconciled.

The direct analytic suppliers of `PoissonHermMain` are now fully read.  Continuity of the theta
integral is obtained from dominated continuity with a Schwartz integrable majorant and unit-modulus
phase.  Uniform local summability identifies the kernel with a Weyl-unipotent Weil value and bounds
compact translates by an Iwasawa-height spherical series.  Hermitian Poisson summation is proved on
the covolume-one compact quotient using character orthogonality, self-duality, and completeness of
Fourier coefficients.  Finally, coefficient summability is not asserted from decay heuristics: a
finite family of one-parameter directions turns multiplier action into multiplication by frequency
coordinates; repeated differentiation gives product-polynomial decay, and injectivity of the
frequency map reduces the result to a lattice summability lemma.  The named self-duality,
one-parameter Fourier, multiplier, and lattice-decay suppliers remain the next recursive layer.

That Fourier-decay layer is now source-exact.  The lattice lemma injects the nonzero support into
`Z^d` and compares it with the convergent product of `(1+n_k^2)^(-1)`.  The one-parameter identity
uses Haar translation, the fundamental theorem of calculus, Fubini, and dominated differentiation
to turn a derivative relation into multiplication of the Fourier coefficient by its frequency.
The relevant multipliers are explicit archimedean quadratic polynomials, hence temperate, and the
span construction of the adelic Schwartz space preserves membership after multiplication.  A
rational basis of the Hermitian space gives finitely many frequency coordinates; injectivity is
proved by evaluating a nonzero Hermitian difference against a scaled copy of itself and using
positivity of the sum of complex norm squares.  Compactness of the finite-adelic support provides a
single positive integer that kills the finite character on the whole support.  Thus the analytic
and arithmetic frequency coordinates are linked without an unproved discreteness assertion.

The adelic self-duality input has now been followed to its scalar core.  Nondegeneracy of the Gram
matrix converts coordinate tests into the matrix pairing.  At the scalar level, the infinite
component is reconstructed from a trace-dual integral basis and density, while strong approximation
and local nontriviality eliminate the finite component.  A finite-dimensional tensor is then
reconstructed from all trace pairings by the trace-dual basis.  Finally, classification of adelic
additive characters identifies every character trivial on the rational diagonal with multiplication
by a rational scalar.  This proves the rational matrix lattice is its own annihilator and proves the
second pairing is nondegenerate; the result is not imported as a bare Pontryagin-duality axiom.

The abstract Poisson mechanism is now also open.  Characters descend to the compact quotient and
generate a unital, multiplicatively closed, conjugation-stable algebra that separates points.
Stone--Weierstrass gives density.  Vanishing of every Fourier coefficient therefore annihilates the
continuous test function `conj(g)`, so the integral of `|g|^2` is zero and continuity upgrades the
almost-everywhere conclusion to pointwise vanishing.  Separately, uniform translate summability
makes the periodization continuous and integrable; its Fourier coefficients are computed by
fundamental-domain unfolding.  The periodization and its absolutely convergent Fourier series have
the same coefficients, hence coincide by the completeness theorem.  Evaluating at zero is exactly
the Poisson identity used upstream.

The nondegenerate-frame interface has now been unfolded as well.  Every function in the adelic
Schwartz span is transported, through explicit archimedean coordinate equivalences and the
finite/infinite adelic split, to a published Schwartz--Bruhat function.  For a nondegenerate Gram
coefficient, full rank gives an explicit equivalence between the Gram fiber and the frame quotient;
Tonelli, a finite-lintegral hypothesis, and a dominated sum identify the quotient average with the
theta coefficient.  The Hermitian integral is then transported through the additive Haar
equivalence and reduced to the already controlled Poisson-periodization function.  Thus this layer
does not hide either Schwartz--Bruhat regularity or a sum/integral exchange as an unnamed axiom.

The self-dual-measure and pure-identity assembly is now explicit.  Self-duality is transported
through concrete additive homeomorphisms between tuple/matrix and Hermitian models.  On the
Hermitian side the pairing is a half-trace pairing; its annihilator theorem is reduced to the
already proved full rational-matrix annihilator, and covolume-one fundamental-domain measure gives
Fourier self-duality.  For a factorizable Schwartz function, normalized archimedean and finite-local
test neighborhoods feed the normalized Siegel--Weil integral; dominated convergence and local Gram
fiber formulas identify its limit, while the Euler-product tail tends to one.  A finite
Schwartz--Bruhat sum-of-products decomposition then extends the coefficient identity to an arbitrary
Schwartz--Bruhat function.  The imported local-volume, Euler-product, and unfolding statement
suppliers used by this assembly remain separate active audit obligations.

Eight direct suppliers beneath the pure identity are now read.  The rank-small measure theorem is
an actual induction: it splits a nondegenerate Hermitian target into a scalar block and a smaller
target, then branches on representation of that scalar and applies either congruence plus rank-one
extension or the nonrepresented-block formula.  The Euler tail estimate controls an infinite
product by the exponential of the summable deviations from one.  The pure-tensor integral theorem
constructs an explicit restricted-measure pushforward and obtains both integrability and the
archimedean/finite product formula.  The other short files expose concrete continuity, compact-open
finiteness, Schwartz--Bruhat factorization, and finite sum-of-products adapters; their named deeper
suppliers are not silently counted as closed.

Three analytic suppliers are now explicit.  The normalized Siegel--Weil integral builds an
integrable function on the product space, rewrites the two character phases into one Hermitian
pairing, applies Fubini only after that integrability proof, and then uses Fourier inversion.  The
truncated Eisenstein coefficient converges by proving that every adelic Hermitian point lies in the
standard local lattice at all but finitely many places, giving eventual pointwise equality under an
integrable majorant.  The nonarchimedean Gram-fiber approximation is proved abstractly from a fiber
disintegration: translated compact-open neighborhoods shrink to the target, their normalized
ambient masses converge to the fiber mass, and the concrete Gram map is plugged into that theorem.

The four remaining direct suppliers of `PureIdentity` are now fully read.  The adelic self-dual
measure is first identified with a coordinate product measure by character classification,
nondegeneracy of the coordinate Gram form, and self-dual-measure uniqueness; only then is it split
into infinite and finite adeles, with standard local lattice mass one.  The Hermitian approximate
identity is constructed coordinatewise and pulled back through a Hermitian-coordinate homeomorphism;
support shrinking, compact openness, positive mass, Fourier inversion, a uniform transform bound,
and pointwise convergence are all proved separately.  At infinity, fiber integrals are developed
from nonnegative real functions through signed real and complex functions, and the normalized
average limit is an explicit epsilon estimate with a positive denominator.  Finally, a local orbit
section from the unique square-root theorem writes nearby Gram fibers as positive scalar multiples
of pushforwards of one reference fiber; uniform lower bounds plus Schwartz decay give continuous
fiber integrals.  This closes all 17 direct implementations called by `PureIdentity`, but their
newly exposed recursive suppliers remain active.

The analytic-geometric core below the archimedean fiber formula is now read.  A local square-root
map is constructed by the strict inverse-function theorem on finite-dimensional real coordinates,
including local injectivity of squaring.  Pointwise convergence of a family of additive maps is
upgraded, using an antilipschitz constant at the center and finitely many basis vectors, to a
uniform lower norm bound nearby.  That bound transports Schwartz decay to one common integrable
majorant and licenses parameter-dependent dominated convergence.  A nonzero compactly supported
bump is extracted from a sigma-compact exhaustion and positive measure.  Finally, right
multiplication compares ambient and base Haar measures by nonzero scalar factors, and equivariance
of the Gram disintegration gives the exact scalar pushforward law for nearby fiber measures.

The Hermitian coordinate package is now explicit.  It separates diagonal coordinates from strict
upper-triangular entries and expands the latter in a number-field basis, producing a continuous
additive equivalence.  Tensor induction proves naturality under base-ring maps.  The half-trace
pairing becomes a block coordinate Gram form; symmetry follows from involution invariance of trace,
and determinant nonvanishing is reduced to nondegeneracy of the number-field trace form.  Finally,
measure preservation is checked on finite rectangular cylinder sets and finite product measures,
so no unstated Jacobian factor enters the coordinate transport.

The immediate matrix and product-approximation descendants are now read.  Rational invertible
matrices preserve the covolume-one adelic Haar product by transporting a product fundamental domain
and comparing its finite nonzero mass.  Outside the finite union of the supports of all entries of
a matrix and its inverse, integrality of a vector is equivalent to integrality after matrix action.
Multidimensional Fourier inversion is obtained by coordinate factorization, symmetry of the matrix,
and its measure-preserving action.  Product bumps and compact-open boxes inherit compact support,
positivity, and shrinking support from their one-coordinate factors through the finite product
topology.  The test-function continuity file is only an adapter to its named implementation and is
therefore not treated as recursive closure.

The test-function adapter's supplier is now closed.  Its finite-adele box is open by restricted-
product evaluation and compact because the product of the local compact sets maps continuously into
the restricted product.  Hence the box is clopen, its indicator is continuous, and multiplication
by the compactly supported archimedean factor gives a continuous compactly supported adelic test
function.  No additional regularity assumption is hidden in this adapter.

The base algebra of the rank recursion is now explicit.  Rank zero collapses all tuple and
Hermitian spaces to singletons, computes every relevant total mass as one, and proves the global
theta measure normalization using finite nonzero fundamental-domain volume.  Every nondegenerate
Hermitian form represents a nonzero scalar: a nonzero diagonal entry suffices, while the zero-
diagonal case uses a nonzero off-diagonal entry to build a vector of self-pairing two.  The selected
vector's orthogonal kernel supplies a basis for an explicit change-of-basis matrix, splitting off a
one-dimensional anisotropic block and proving the complementary block nondegenerate.  Determinants
and Gram fibers of that scalar block are computed entrywise.

Both block-extension branches are now explicit.  The represented rank-one step constructs fresh
local fiber families, factors the new density into the old rank-`n` density and a rank-one density,
tracks the archimedean and finite-place Haar scaling constants, and cancels them using their Euler
product equal to one.  Its theta side uses a finite bad-place decomposition and column-joining
integrals to match the same product.  In the nonrepresented branch the target rational Gram fiber
is empty; the rank-one Euler product therefore forces an archimedean or local fiber measure to be
zero, and fiber support propagates that zero to the enlarged target.  The resulting zero Euler
product matches the zero theta measure.

The two congruence-transport branches are now explicit.  Target congruence is implemented by a
right action on tuples whose Gram matrix is conjugated, giving a literal bijection of rational
Gram fibers; the theta measure and every local fiber measure are transported along that action,
with the ambient/base Haar ratio recorded rather than suppressed.  Change of Hermitian form adds
an explicit unitary-group isomorphism and compatible actions at the infinite and all finite
components.  In both branches the accumulated local moduli disappear only after proving the
corresponding global Euler scaling product is one.  This closes the direct congruence branches of
the rank induction, while their named Euler-product, change-of-form, and rank-one suppliers remain
active recursive obligations.

The first recursive Euler-control batch is now explicit.  Absolute summability of the local
deviations from one yields multipliability, nonvanishing, positivity, and the exact finite-set /
complement factorization of the infinite product.  Local Gram-fiber masses satisfy this hypothesis
only after invoking a uniform almost-all-place `O(absNorm(v)^-2)` bound and summability over prime
ideals.  Scalar multiplication is conjugated through tensor coordinates to a finite-dimensional
linear change of variables, so its archimedean and finite Haar moduli form a unit product.  Finally,
the almost-all-place orthogonal-sum identity is obtained from lattice stability, a stabilizer
decomposition, and invariance of Gram-fiber measures; the exceptional places remain a finite set.
The quantitative local-density bound and linear-change Euler law exposed here remain recursive
obligations.

The block-density and Euler-transport layer is now explicit.  The block-one density formula is
not an independence postulate: a measurable rank-one Gram section and a disintegrated fiber family
identify the large fiber with a scaled product, while unitary invariance removes the choice of
section.  At almost all finite places, Witt extension over the local Artinian setting moves a
same-Gram vector to the standard one, turning the lattice indicator integral into the product of
the old and rank-one masses.  The zero-measure theorem proves both directions needed by the
nonrepresented branch, using a countable exhaustion of the adelic space and positivity of a tail
product.  General Euler transport then pushes compatible global, infinite, and local maps through
the pure-tensor identity; lattice stability controls the tail and the unit-product law cancels all
moduli.  The disintegration, rank-one section, and Witt-extension suppliers remain active.

The change-of-form core is now explicit.  Conjugation by an isometry gives a continuous group
isomorphism between the two unitary groups and preserves the rational finite subgroup in both
directions.  The corresponding Gram-fiber theorem transports the full fiber family along the tuple
homeomorphism, proves the Haar scaling constant nonzero, and then uses the fiber scaling law plus
almost-everywhere uniqueness to identify every target fiber measure.  Independently, tuple right
multiplication is conjugated through tensor coordinates to one finite-dimensional matrix action;
the determinant is proved nonzero and the common linear-change Euler theorem supplies the global
unit product.  That common theorem is now a priority recursive dependency.

Two thin adapters are now recorded without overstating closure.  The general linear-change Euler
file merely combines determinant-controlled local Haar scaling with a separate global product
formula.  The rank-one Siegel--Weil file simply returns `SwOne.sw_one`.  Those three named suppliers
are therefore the actual recursive boundary.

Those three suppliers are now explicit.  Determinant-controlled Haar scaling is proved first for
transvections and diagonal matrices, then extended to every nonsingular matrix by elementary
factorization and multiplicativity; uniqueness of additive Haar measure transfers the result from
the coordinate product measure to an arbitrary Haar measure.  The global scalar moduli are the
inverse archimedean and nonarchimedean absolute values, whose finite support and product one follow
from the number-field product formula.  Finally, the rank-one Siegel--Weil normalization derives an
Euler constant `c`, handles zero local factors separately, and proves `c = 1` by contradiction:
a theta-density upper bound and frequently occurring rank-one local-density lower bounds would make
`|c-1|` force unbounded linear growth against a fixed constant.  The lower/upper density suppliers
used in that contradiction remain recursive obligations.

The two remaining congruence moduli are now reduced to the audited linear-change theorem.  A
unitary tuple action is expanded in tensor-basis coordinates into a finite matrix `actMat`; its
inverse action proves that matrix nonsingular, and a coordinate homeomorphism transports the Haar
scaling back to tuples.  For Hermitian congruence, diagonal fixed-field coordinates and upper-
triangle extension-field coordinates give an explicit additive homeomorphism.  Under it,
`S -> cT(G) * S * G` becomes a base-field matrix `Amat`; inverse congruence proves `det Amat != 0`,
and the same global linear-change product formula supplies the archimedean and finite moduli.

The global orthogonal-sum theta step is now explicit.  Global Witt extension chooses, for every
rational rank-one vector, a rational unitary transformation carrying it to the standard vector.
This produces a genuine bijection between the enlarged rational Gram fiber and the product of the
rank-one orbit with the old Gram fiber.  A separate uniqueness argument decomposes every rational
element of the enlarged arithmetic unitary group into a stabilizer element and the chosen orbit
representative.  The quotient-measure tower then converts the enlarged fundamental-domain integral
to iterated stabilizer/orbit integrals.  Applying the nonnegative Siegel mean-value formula on both
groups and cancelling the finite old fundamental-domain volume yields the claimed theta-measure
factorization.  Global Witt extension and the quotient-measure tower remain recursive suppliers.

Five short recursive suppliers are now classified.  Fiber families transport functorially under
homeomorphisms of the total and base spaces, with support, disintegration, integrability, and
continuous fiber integrals all checked.  Fiber uniqueness is upgraded from the usual almost-
everywhere statement to every base point by continuous-density uniqueness on the nondegenerate
open set and zero support outside it.  Over a reduced Artinian local ring, tuple Witt extension
diagonalizes the common Gram matrix, applies the diagonal extension theorem, and cancels the
coordinate change.  The scaling file is a direct application of generic fiber-family rescaling;
the block-density-sum file is only an assembly layer over the still-pending
`GramFiberConsProduct*` package.

Three more analytic suppliers are now explicit.  Fiber-family uniqueness is proved by identifying
weighted measures with compactly supported continuous test functions on every compact subset, then
using local compactness and a countable cover to recover the whole measure; continuous fiber
densities turn equality of base integrals into pointwise equality.  The Euler-box theorem expresses
an adelic all-place lattice condition as a measurable restricted-product box and applies the pure-
tensor Euler identity plus absolute-product splitting.  The rank-one global upper bound constructs
a strictly positive Gaussian, computes its archimedean fiber integral through the explicit density
formula, and combines rational-vector counting with the global product of local Gram masses to
obtain the uniform dilation error bound.  Its Gaussian-majorant, counting, and explicit local-
density descendants remain active.

The quantitative almost-all-place density bound is now explicit.  It inducts on target rank,
extracts a represented nonzero scalar from the nondegenerate Hermitian target, and conjugates the
target to an anisotropic one-dimensional block plus a lower-rank target.  Outside a finite union
of bad places, congruent targets have equal masses, congruent ambient forms use the same normalized
fiber measures, and the block density is the product of its rank-one and lower-rank factors.  A
separate real inequality shows that an `O(q^-k)` rank-one error with `k >= 2` times an
`O(q^-2)` induction error is again `O(q^-2)`.  Thus the summability input is reduced to the rank-one
local estimate and the stated almost-all-place compatibility lemmas, which remain open descendants.

The rank-one recurrent lower bound is now explicit rather than assumed.  Principal-ideal
factorization supplies local exponents `e_v` with the exact norm product equal to
`a^[F:Q]`.  The uniformizer-power formula expresses each dilated local Gram mass as
`absNorm(v)^(e_v*(2*M-2))` times a standard-lattice density at the rescaled scalar.  After choosing
an integer `p` avoiding a finite bad set and taking `a = N*p^k`, the densities outside that set are
unchanged, those inside are uniformly at least `1/2`, and the complementary Euler product stays
strictly positive by absolute summability.  This yields one fixed `c > 0` and arbitrarily large
scales with the exact polynomial lower growth required by `SwOne`.  Its remaining inputs are the
rank-one almost-all-place estimate, the uniformizer scaling formula, and the local volume theorem.

The quotient-measure tower is now explicit.  Finite covolume of the smaller arithmetic subgroup
first yields right invariance and inversion invariance of its Haar measure.  A closed-subgroup
quotient weight is then combined with the unique decomposition of each large arithmetic-group
element into a small-subgroup element and an orbit representative.  Countable coset sums and
nonnegative integrals are interchanged by Tonelli, translation invariance moves all representatives
to a common integral, and the smaller fundamental-domain volume cancels its inverse exactly.  Thus
the tower identity does not assume an unproved probability normalization; its remaining descendant
is the closed-subgroup quotient-measure construction.

Global Witt extension is now explicit and essentially self-contained.  A Hermitian quasi-reflection
is written down algebraically to send one nonisotropic vector to another of the same norm while
fixing their common orthogonal complement.  Strong induction on the dimension of the span of a
tuple then selects a nonzero-norm linear combination, projects every tuple vector orthogonally away
from it, recurses on the strictly smaller span, and applies one final quasi-reflection to correct
the selected direction.  The resulting linear isometry is converted to a matrix; preservation of
the nondegenerate form forces its determinant nonzero, yielding an actual unitary-group element
that carries the entire source tuple to the target tuple.

The three immediate rank-one local suppliers are now classified.  Uniformizer-power dilation is
proved by computing the scalar norm from the exact ideal valuation, transporting multiplication
through tensor coordinates, and applying equivariance of the Gram disintegration.  Since the CM
extension has coordinate dimension two, the ambient tuple measure scales by `q^(2*e*M)` while the
rank-one Hermitian base scales by `q^(2*e)`; cancelling the latter leaves exactly
`q^(e*(2*M-2))` on the fiber.  The almost-all-place estimate identifies the continuous Gram-fiber
density with a coordinate quadratic representation density by equality of compact-set integrals,
then invokes the local nonzero quadratic-density bound.  `HermitianRankOneLocalVolume` is only a
thin adapter back to the already audited general Euler convergence theorem.  The quadratic-density
bound is therefore the substantive remaining local input.

The three almost-all-place compatibility inputs to the rank induction are now explicit.  Integral
equivalence of ambient Hermitian forms supplies a local isometry preserving the standard lattice;
its Haar modulus is forced to one by the lattice's unit mass, so change-of-form transport preserves
every lattice fiber mass.  For congruent targets, the rational matrix and its inverse are integral
away from finitely many places, hence their right actions preserve both ambient and Hermitian
coordinate lattices; both Jacobians are again one and fiber equivariance identifies the masses.
Finally, the block-one factorization is specialized to lattice indicators: integral Witt extension
moves a rank-one vector to the standard vector when it lies in the lattice, making the inner
integral the old lattice mass, while the same extension shows the inner set empty otherwise.  The
resulting integral is exactly the product of rank-one and lower-rank masses.

The nonzero local quadratic-density bound is now explicit.  The representation set is partitioned
into primitive and nonprimitive vectors.  The primitive contribution is supplied by the finite-field
near-one estimate.  For a shallow target valuation the nonprimitive part is empty; otherwise every
nonprimitive vector is a uniformizer multiple and division by its square reduces the target
valuation.  Ambient and scalar Haar scaling give the exact recursive coefficient `q^(2-2*M)`.
Strong induction on the target valuation, together with a separate real inequality, absorbs this
tail into the final `2/q^(M-1)` error.  No large-residue-field hypothesis is used beyond `q >= 2`,
`M >= 3`, and invertibility of two; the primitive near-one theorem and its finite-field count are
the next substantive boundary.

The primitive near-one density is now explicit.  Primitive integral vectors are partitioned into
pairwise disjoint residue classes indexed by nonzero vectors over the residue field.  A single
matching class has exact measure `q^(-(2*M-1)) * lam A`, while a nonmatching class is empty over a
target ball of radius one.  Hence the density is the number of matching nonzero residue vectors
times that class volume.  The finite-field quadratic-form count differs from `q^(2*M-1)` by at
most `q^M`, and deleting the possible zero vector costs at most one, giving
`q^(-(M-1)) + q^(-(2*M-1))`.  The exact one-class measure and finite-field point count are now the
two quantitative descendants.

Both quantitative descendants are now explicit.  For one residue class, invertibility of the Gram
matrix forces some coordinate of `B * x0` to be a unit.  Holding all other coordinates fixed turns
the quadratic form in that coordinate into a unit-linear plus integral-quadratic substitution; its
local Haar invariance and a marginal/Fubini calculation give exactly `q^(-(n-1))` times the target
mass.  For the finite-field count, additive-character orthogonality expresses the fiber cardinality
as a Fourier sum.  Completing the square shows every nonzero-frequency Gauss sum in dimension
`2*M` has norm `q^M`; the zero frequency supplies the main term and the triangle inequality gives
the stated `q^M` error.  The local quadratic-substitution invariance is the remaining analytic
descendant of the class-volume theorem.

The unit-slope quadratic substitution and its local foundations are now explicit.  On the maximal
ideal, `f(t)=a*t+c*t^2` is an exact valuation isometry because `a` is a unit and `c` is integral.
A Newton-style correction constructs arbitrarily close preimages, so inverse images of valuative
balls have the measure of equal-radius translates.  Equality on the ball pi-system extends to all
Borel sets after restricting Haar measure to the finite-volume maximal ideal.  The local-field
structure used here is built from the nonarchimedean inverse function theorem for squaring near one.
Separately, normalized local Haar measure gives maximal-ideal volume `q^-1`, invariance under units,
and scaling by `q` under a uniformizer.  The residue-box volume formula and the general Haar
transport uniqueness theorem are the remaining foundations exposed by that normalization file.

Those two measure foundations are now explicit.  A continuous additive equivalence transports Haar
measure to a unique nonzero scalar multiple; equality of the masses of one corresponding nonempty
compact-open set cancels that scalar.  A residue box is a finite disjoint union of singleton residue
classes, and every singleton class is a translate of the zero class.  Translation invariance thus
makes its mass equal to the number of selected classes times the zero-class mass; applying this to
the full residue space yields the cardinality/standard-lattice formula.  Finiteness and cardinality
of the completion residue field are the remaining arithmetic descendants.

The canonical residue-field cardinality route is now explicit.  Density of the global field in its
adic completion and integral approximation show that every completion-integer residue class has a
global integral representative.  The resulting map from the global integer ring is surjective and
has kernel the place ideal, hence induces an equivalence `O_F / p = k_v`.  Finiteness and
`Nat.card k_v = absNorm p` follow immediately.  The alternative explicitly invoked finiteness proof
in the larger Hermitian-lattice file uses the same finite quotient but delegates its representative
approximation to `Idele.exists_valued_sub_le`, which remains to be audited.

The algebraic/topological coordinate layer of `GramFiberConsProduct*` is now explicit.  On the
admissible open set, a Gram matrix is encoded by its scalar corner, normalized first-row vector,
and Schur complement, and the displayed formulas reconstruct the matrix exactly.  The block
determinant identity shows that a unit corner and nondegenerate Schur complement make the whole
target nondegenerate.  These coordinates are continuous, while openness follows from the open
unit group.  At a standard block target they specialize to `s0=t`, `cvec=0`, and `schur=T`, so the
candidate fiber measure is visibly the pushforward of the rank-one/old-fiber product, with the
prescribed scalar normalization.  The measure/disintegration and uniqueness layers remain open.

The candidate-measure and Fubini layer of `GramFiberConsProduct*` is now explicit.  Outside the
admissible target set the candidate is zero; inside it, support of the lower-rank fiber and Gram
invariance of the unitary action put the pushed-forward product almost everywhere on the exact full
Gram fiber.  Its nonnegative integral is obtained directly from measure scaling, map integration,
and product integration.  Locally finite parameterized fibers are decomposed over a countable
compact covering to construct the required s-finite kernel before using Tonelli.  For continuous
compactly supported tests, the section and action recover compact bounds for both product variables,
which proves actual integrability without assuming finite total fiber mass.  Global pushforward and
pointwise uniqueness remain open.

The two global integral directions of `GramFiberConsProduct*` are now explicit and meet at the same
quantity `Mid`.  Unfolding the ambient tuple integral first separates the leading vector, applies
the rank-one fiber scaling law, folds the remaining coordinates through the lower-rank fiber
disintegration, and uses Tonelli to reorder the nonnegative integrals.  Conversely, integrating the
candidate fibers uses a measure-preserving Hermitian coordinate homeomorphism into corner, first
row, and lower block, followed by the Schur shear `S'' -> S'' - q(c)`.  The shear/scale Jacobian
contributes exactly the `cm(u)^n` factor built into the candidate normalization, so the second
calculation also equals `Mid`.  This proves the ambient disintegration identity; continuous-test
uniqueness and the final recursion adapter remain.

The continuity/recursion end of `GramFiberConsProduct*` is now explicit, closing the package's own
implementation.  Joint continuity of lower-rank fiber integrals is combined with compact control of
the rank-one section and a locally uniform fiber-mass bound; dominated convergence then makes every
compactly supported test integral continuous in the target.  The recursion adapter combines this
with the already proved integral formula.  The final assembly does not compare against a previously
chosen full-rank family: it proves that the candidate `fibS` itself satisfies support, ambient
disintegration, and continuous-test axioms on the admissible open set, then evaluates it at the
standard block as the normalized pushforward product.  The local continuous square-root,
rank-one block extension, and lower-rank joint-continuity suppliers are the new external boundary.

Those three immediate external suppliers are now explicit.  A continuous local square-root section
is obtained by inverting the open embedding given by squaring on the distinguished unit subgroup.
Rank-one fiber scaling is a specialization of general `GL(1)` fiber equivariance; its fiber modulus
and coordinate Haar modulus are continuous, and cancellation against one finite positive compact
mass identifies the prescribed constant with the coordinate modulus at one.  Joint continuity of
fiber integrals uses local uniform bounds for fiber mass on a common compact support together with
uniform continuity of the varying test functions.  General Gram-fiber `GL` equivariance, continuous
Haar modular characters, and compact-uniform fiber mass bounds are the next boundary.

The next analytic boundary is now explicit.  A continuous action on an additive Haar space acquires
its modulus from Haar uniqueness; compact-neighborhood regularity and a tube argument prove
continuity at the identity, and inversion supplies the matching lower control.  Applied to the
right tuple action and Hermitian congruence action, this gives the fiber multiplier as the quotient
of ambient and base Jacobians, `kappa(g) = chi_A(g) * chi_B(g^-1)`.  Separately, the basic
fiber-family axioms imply local finiteness, measurability of every measurable-set mass, and uniform
mass bounds over compact parameter sets by compact exhaustion and bump approximation.  Finally,
support on the graph converts ambient integration over `g^-1(S)` into base integration over `S`;
real/imaginary splitting and local cutoff functions upgrade this to the pointwise continuous
complex density formula.  The actual general Gram-fiber equivariance theorem and its right-action
identities remain recursive suppliers, so `sw` and the RH phase gate are unchanged.

The right-action equivariance boundary is now closed at its implementation level.  Column-matrix
identities prove `Gram(Xg) = g* Gram(X) g` and the required action laws directly.  For invertible
`g`, explicit homeomorphisms on tuple space and the Hermitian base transport the fiber family; Haar
uniqueness supplies their two scalar moduli, and uniqueness of the rescaled disintegration forces
`a * m(tau S) = c * map(rmul g)(m S)`.  All substantive dependencies used here were already audited.
The manifest is 217 files / 25,863 nonempty lines with zero scanned source-risk hits; broader
Gram-fiber invariance/transitivity and the remaining `sw` closure still keep the RH gate closed.

Gram-fiber unitary invariance and the Gram-density adapter are now explicit.  The unitary group is
a closed subgroup of the local general linear group; its continuous action preserves the Gram map.
Taking determinants in `g* J g = J` gives the norm-one condition on `det g`, which combines with
the one-dimensional Haar multiplication law and the matrix determinant Jacobian to preserve tuple
Haar measure.  Transporting the fiber family along this action and invoking pointwise uniqueness
then fixes every Gram fiber.  The density adapter merely specializes the already audited general
continuous-density theorem.  The manifest is 221 files / 26,124 nonempty lines with zero scanned
source-risk hits.  Tensor involution, matrix-vector Jacobian, and norm-one Haar lemmas are the new
open foundations, so `sw` and the RH gate remain unchanged.

The tensor-involution, norm-one Haar, and matrix-Jacobian layers are now explicit.  A CM basis
`(1, delta)` supplies coordinates on the tensor algebra and proves involutivity, fixed-point
characterization, reducedness, and the unit comparison.  For any commutative topological ring, an
involutive conjugation identifies the Haar modulus of multiplication by `u` with that of its
conjugate; the norm-one relation and positivity force this modulus to one.  General matrix action
is reduced to transvections and a diagonal, with the diagonal modulus equal to the determinant
modulus.  The manifest is 224 files / 26,444 nonempty lines with zero scanned source-risk hits.
The transvection-diagonal decomposition and Haar invariance under one transvection remain open.

Those two elementary-matrix foundations are now explicit.  Artinian reduced rings are embedded as
a finite product of residue fields; fieldwise pivot decompositions are lifted coordinatewise and
reassembled into a global transvection--diagonal--transvection factorization.  A transvection is a
single coordinate shear, and splitting that coordinate from the others turns it into a
parameterized translation; a skew-product measure-preservation argument proves invariance for the
product Haar measure, then Haar uniqueness transfers it to any additive Haar measure.  The manifest
is 226 files / 26,627 nonempty lines with zero scanned source-risk hits.  The unitary-invariance
subchain is closed at this boundary, while the wider `sw` audit and RH gate remain active.

Local positivity and the Hermitian orbit slice are now explicit.  If a fiber vanished on an open
set meeting it, a local congruence section and Gram-fiber equivariance would propagate that zero to
all nearby fibers; disintegration would then make a nonempty ambient open set Haar-null, a
contradiction.  The local section is built by parameterizing an upper-triangular subgroup with
diagonal units and strict-upper entries, using the open square map on diagonal coordinates, then
conjugating the diagonal model back to the chosen nondegenerate Hermitian form.  The manifest is
229 files / 27,142 nonempty lines with zero scanned source-risk hits.  The Hermitian diagonalization
and diagonal-unipotent open-chart implementations remain open; `sw` and the RH gate are unchanged.

The Hermitian open chart and local diagonalization adapter are now explicit.  The `LDL*` map is
proved to be an open embedding by induction on dimension: split off the leading unit, apply an
explicit Schur shear homeomorphism, and recurse on the tail Hermitian block.  The resulting chart
identifies diagonal units plus strict-upper coordinates with an open set of Hermitian matrices.
The local diagonalization adapter then converts abstract involution-fixed diagonal units back to
units of the base ring.  The manifest is 231 files / 27,494 nonempty lines with zero scanned
source-risk hits.  General unit representation and Hermitian diagonalization remain the open
algebraic boundary; `sw` and the RH gate stay unchanged.

Unit representation and abstract Hermitian diagonalization are now explicit.  Modulo each maximal
ideal, polarization with an anti-fixed unit shows a nondegenerate Hermitian form cannot have all
self-pairings vanish.  A finite Chinese-remainder induction patches local good vectors into one
whose self-pairing avoids every maximal ideal and is therefore a unit.  That vector is completed to
an invertible first column; a Schur transvection splits off its unit norm and induction diagonalizes
the complement.  The manifest is 233 files / 27,831 nonempty lines with zero scanned source-risk
hits.  The semilocal unimodular-column completion theorem is the newly exposed boundary; `sw` and
the RH gate remain unchanged.

The semilocal column-completion boundary is now explicit.  Finite-spectrum CRT chooses coefficients
so a linear combination of a unimodular column avoids every maximal ideal and is a unit.  Two
displayed triangular matrices then have product with the prescribed first column and determinant
equal to that unit.  The manifest is 234 files / 27,929 nonempty lines with zero scanned source-risk
hits.  This closes the newly exposed Hermitian orbit-section dependency branch; the broader `sw`
audit and RH completion gate remain active.

The previously partial completion-residue-field route is now fully read.  Fractional-ideal counts
are identified with local valuations, finite ideles act exactly on adelic ideals, and density in one
completion followed by integral approximation proves `Idele.exists_valued_sub_le`.  Finite-place
CRT then yields simultaneous adelic approximation, while quotient linear maps are shown to arise
uniquely from finite-idele multiplication.  The 876-line consumer uses this to prove residue-field
finiteness before developing local CM orders, semilocal lattices, Hermitian normal forms, and a
local-to-global genus comparison.  The manifest is 237 files / 29,588 nonempty lines with zero
scanned source-risk hits.  Five other project imports of that large consumer remain unaudited, so
the broader `sw` chain and RH gate remain active.

Three further suppliers of that consumer are now source-exact.  `HasseNormSt` is an explicit
local-to-global norm proposition, not an unconditional theorem in its defining file; only its
square-discriminant case is proved there, and the genus comparison carries a proof of the
proposition as an argument.  Over the local ring, elementary Hermitian shears diagonalize a
nondegenerate matrix, finite-residue-field universality plus Hensel correction makes every fixed
unit a norm, and these pieces produce the required transpose--map factorization.  Independently,
the trace dual of a lattice is computed exactly as the inverse of its scalar ideal times the
inverse different acting on the Hermitian dual; perfect trace pairing is thereby converted into
the corresponding Hermitian self-duality statement.  The manifest is 240 files / 30,304 nonempty
lines with zero scanned source-risk hits.  The specialized norm theorem's imported reciprocity
chain, two algebraic suppliers of the Hensel factorization, the trace-dual file's two reciprocity
imports, and the two remaining direct imports of the large consumer remain open, so `sw` and the
RH phase gate are unchanged.

The two remaining direct imports of the large consumer are now source-exact.  A discrete valuation
ring is assigned an arbitrarily normalized nonarchimedean absolute value, then embedded isometrically
through completion, algebraic closure, and completion again; the resulting norm-integer ring is
shown Henselian of Krull dimension one, with the expected algebraically closed residue/value-group
properties and the characteristic-zero `p`-adic compatibility.  On the lattice side, membership
in a global Dedekind lattice is exactly membership in every height-one localization.  Nonzero
denominators have only finitely many bad places, which permits common-denominator patching, inverse
`localize/glue` constructions for almost-everywhere standard families, and an order isomorphism
between local lattices and their completed lattices via `complete/rationalPart`.  The manifest is
242 files / 31,344 nonempty lines with zero scanned source-risk hits.  All five direct imports of
the 876-line consumer have now been read, but the project imports newly exposed beneath them remain
recursive boundaries; `sw` and the RH phase gate remain active.

Three immediate algebraic foundations are now source-exact and have no project imports beyond
Mathlib.  Finite-field binary quadratic universality splits characteristic two from odd
characteristic and, in the latter case, uses intersection of two quadratic root sets.  The adic
extension theorem constructs a ring homomorphism from compatible maps on all power quotients and
uses Hausdorff uniqueness.  For a rank-two formally unramified algebra over a local ring, an
explicit basis computation makes the different element a unit, constructs the unique nonidentity
automorphism, proves it involutive with base-ring fixed points, and derives unit-difference and
surjective-trace consequences.  The manifest is 245 files / 31,791 nonempty lines with zero
scanned source-risk hits.  This closes both direct suppliers of the local Hensel factorization and
the sole project supplier of the adic-extension module; the remaining reciprocity, norm-formula,
and saturation imports stay open, so the RH gate remains active.

The CM norm-coordinate supplier is now source-exact.  Its `Landherr` and `HasseNorm` declarations
are explicit proposition interfaces, not proofs or axioms: downstream theorems accept witnesses of
those propositions.  Unconditionally, the file proves Hermitian determinant identities, the
rank-one congruence case, construction of an imaginary basis for a CM quadratic extension, the
formula `Norm(x) = x * cc(x)`, its tensor-base-change version, and local norm representation at
positive real infinite places.  Only the final passage from all local norm representations to a
global norm invokes the `HasseNorm` argument.  The manifest is 246 files / 32,114 nonempty lines
with zero scanned source-risk hits.  Its `Signature` import remains open together with the other
reciprocity and saturation branches; no RH phase transition occurs.

Four reciprocity imports are now classified source-exactly.  `Signature` defines the Hermitian
forms, Gram matrices, signatures, frames, arithmetic stabilizer data, and flow objects used by the
downstream files; `IsHolPeriods` packages period, holomorphic-family, theta-frame, and uniformizing
family obligations.  `TorsionNonvanishStatement` is chiefly a catalogue of explicit proposition
interfaces (`LemmaHStatement`, balanced Schwarz, torsion nonvanishing, approximation, and
Borel--Weil statements), not proofs of those propositions.  In contrast,
`HermitianTraceFormVanishing` directly proves conjugation calculus, Hermitian nondegeneracy,
one-dimensionality from orthogonal-kernel containment, and trace-pairing separation.  The manifest
is 250 files / 32,551 nonempty lines with zero scanned source-risk hits.  Recursive imports below
the holomorphic-period and trace-vanishing modules, plus the large saturation module, remain open;
the RH phase gate stays closed.

The saturation/localization foundation is now fully source-exact and closes at Mathlib.  Saturation
is implemented as the preimage of quotient torsion and characterized by existence of one
non-zero-divisor multiple in the original submodule.  It is an idempotent closure operator,
preserves rank, commutes with intersections and suitable maps/comaps, and extends to relative
saturation.  Localization preserves saturation; conversely, membership in the scalar-extended
span is equivalent to one denominator clearing the element back into the original module.  Over a
fraction field this yields order isomorphisms between saturated submodules and subspaces, and
between relatively saturated submodules and subspaces of the ambient span.  The manifest is 251
files / 33,411 nonempty lines with zero scanned source-risk hits.  This closes the denominator and
global/local lattice-membership branch; deeper geometric imports under the reciprocity modules
remain active, so the RH gate stays closed.

The next reciprocity layer is now source-classified.  The general fraction-field denominator lemma
is a direct span-induction proof and closes at Mathlib.  `Clauses` builds the Siegel-family,
good-reduction, comparison, and local-system interfaces; `ThetaUnifAV` defines theta-function and
uniformization obligations; `FundamentalDomainPointBound` defines the orthogonal decomposition,
perfect-pairing, self-duality, covering, finite-overlap, approximation, short-vector, and final
point-bound proposition packages.  These large proposition packages are declarations of explicit
conditions, not proofs in these files.  The manifest is 255 files / 33,797 nonempty lines with zero
scanned source-risk hits.  The geometric modules' own imports remain recursive boundaries, so
`sw` and the RH phase gate remain active.

Four further geometric interfaces are now source-classified.  The model layer defines moduli,
coefficient fields, integral models, descent, level action, invertible pushforward, transition, and
domination data.  The Lie layer defines tangent vectors, Lie combinations/bases, holomorphic
uniformization, theta characters, and an explicit `KeyFormula` proposition package.  The moderate
coefficient and covering-radius files likewise state Fourier--Jacobi, flow, positivity,
convolution, Siegel-algebra, and lattice-covering conclusions as `Prop` interfaces rather than
prove them.  The manifest is 259 files / 34,112 nonempty lines with zero scanned source-risk hits.
Their remaining new project boundary is the shared `TwoWeightEqOneAddRoot` module plus
`ThickTransComp`; `sw` and the RH gate remain active.

Those two shared foundations are now source-classified.  The CM moduli file defines host, datum,
level, semiabelian object/map, Lie-eigenspace multiplicity, determinant, Tate, and moduli-object
interfaces.  The extension-descent file defines degeneration data and theta-generator functional
equations; it also directly proves that the transition from the `(e+2)`-nd to `(e+1)`-st nilpotent
thickening followed by the latter's structural map equals the `e`-th structural map, enabling the
induced thickening morphism.  The manifest is 261 files / 34,409 nonempty lines with zero scanned
source-risk hits.  `IsGrpPullback`, `ConstGen`, and `NonzeroLocus` are the newly exposed project
imports; the RH phase gate remains closed.

The three small glue modules are now source-classified.  They define group-object pullback with
multiplication compatibility, local line-bundle sections and generated line-bundle isomorphism;
theta groups, constant generators, commutator and Weil-pairing conditions; and rigidified,
symmetric, relatively ample, translation-difference, kernel-trivial polarized abelian-variety
data.  These files introduce no proofs beyond their definitional constructors.  The manifest is
264 files / 34,535 nonempty lines with zero scanned source-risk hits.  Their imports expose the
strict-Hensel, abelian-scheme, and cubical-line-bundle foundations, which remain active before the
RH gate can close.

The strict-Hensel, abelian-scheme, and first cubical foundations are now source-classified.  The
first two are explicit property classes.  The base cubical file directly constructs line-bundle
cocycles, tensor combinations, generators, group sums, cube line bundles, and the cubical-structure
record from Mathlib primitives.  The pullback file proves coordinate restriction and monoid-map
identities and constructs `CubeMap.ofHom`; its global preservation, base-change, symmetry, and
uniqueness statements remain explicitly named `Prop` interfaces rather than proved theorems.
The manifest is 268 files / 34,908 nonempty lines with zero scanned source-risk hits.  Only the
split-torus import remains below this immediate branch; the RH gate remains active.

The split-torus foundation is now source-exact and closes at Mathlib: additive monoid algebras
carry the Hopf structure, base change constructs the split torus, and multiplication-by-`N` plus a
pullback defines its torsion subgroup.  The manifest is 269 files / 34,949 nonempty lines with zero
scanned source-risk hits.  This closes the full project-import subtree exposed by the five direct
suppliers of the completion-residue-field consumer, while the broader `sw` audit remains active and
the RH phase gate stays closed.

A direct-import cross-check has now added the shared Euler/fibre coordinate layer.  `IsEulerProd`
spells out eventual standardness, summable local deviations, and the finite-set product formula as
an explicit proposition; `StageData` similarly packages the local Schur-complement disintegration
hypotheses.  In contrast, `TensorLocallyCompactRing` proves the tensor-coordinate homeomorphism,
topological-ring and continuity properties, and `IsUnitHermOfDet` proves base-change identities for
Hermitian matrices together with invertibility of a rational nondegenerate target over any
nontrivial scalar extension.  The two eight-line statement files only re-export the corresponding
proved results.  The manifest is 275 files / 35,361 nonempty lines with zero scanned source-risk
hits.  This is a newly reconciled shared foundation, not a closure of the wider `sw` chain; the RH
phase gate remains closed.

The direct implementation layer beneath those shared files is now classified.  The coordinate
Haar theorem is substantive: it obtains an anti-fixed CM element, writes involution-fixed tensors
as scalar tensors, constructs an explicit homeomorphism from Hermitian matrices to diagonal and
strict-upper coordinates, and pulls product Haar measure back across that additive homeomorphism.
`ThetaPartD` merely defines the Fourier coefficient and theta-piece integrals used downstream.
`SiegelWeilUnitaryConvergent` is an explicit `Prop` combining finite volume with a quantified
local-density Euler product; this file states that package but supplies no witness.  The manifest
is 278 files / 35,669 nonempty lines with zero scanned source-risk hits.  The distinction between
proved coordinate measure theory and assumed convergence data remains part of the `sw` boundary,
so the RH phase gate remains closed.

The next definition/normalization layer is now source-classified.  `BigCellDefs` defines the
Hermitian Fourier transform, frame coefficient, common hypothesis package, and the four Poisson,
orbit-splitting, nondegenerate, and degenerate coefficient propositions; it does not prove those
four propositions.  `SWXSDefs` supplies the underlying unitary group, scalar extension,
Hermitian-pairing, adelic projection, pure-tensor, local Schwartz--Bruhat, and self-dual-measure
language, with its matrix and base-change identities proved directly.  The published one-vector
file proves that an archimedean Schwartz factor times a finite Schwartz--Bruhat factor is globally
Schwartz--Bruhat, and normalizes a finite nonzero Haar fundamental domain to mass one.  The
manifest is 281 files / 36,026 nonempty lines with zero scanned source-risk hits.  The orbit and
finite-volume suppliers exposed by these files remain active; neither `sw` nor the RH gate is
closed.

The first orbit/volume supplier layer is now source-classified.  `ThetaOrbits` introduces row
bases, pulled Schwartz functions, frame integrals, and the `PullSch`, `EisCells`, `ThetaOrbits`, and
`BigCell` propositions, but proves none of those four packages in that file.  At the real place,
closed divisible additive subgroups of a finite real coordinate space are turned into real
subspaces and hence given explicit finite-dimensional additive homeomorphisms.  For the adelic
unitary quotient, a sufficiently small identity neighborhood makes the rational subgroup
discrete, after which general fundamental-domain theory yields existence, common measure, and
nonzero measure.  The finite-volume proof then combines adelic splitting with a compact-open
lattice stabilizer, a finite class set, and finite-covolume real stabilizers to cover a fundamental
domain by finitely many finite-measure pieces.  The manifest is 285 files / 36,408 nonempty lines
with zero scanned source-risk hits.  Several statement-level lattice/class-set/covolume suppliers
inside that assembly remain active, so `sw` and the RH phase gate remain open.

The next finite-volume foundations are now separated from their statement adapters.  The three
eight-line `Statement` files only forward compact-open stabilizer, finite-class-set, and real
finite-covolume theorems to final names; their implementation files remain below the frontier.
Independently, the infinite tensor algebra is proved reduced and Artinian, hence semisimple.  The
adelic unitary group is split homeomorphically into its infinite and finite factors by an explicit
tensor-product equivalence.  A translated completed lattice is reconstructed from rational
vectors by simultaneous upper/lower denominator bounds and finite-adele approximation.  Finally,
the finite Adele ring is shown locally compact and second countable from its restricted-product
description, and these properties are transferred to the adelic unitary group; the last closed-
subgroup step still invokes the named `lcsc_HA` reformulation.  The manifest is 292 files / 36,845
nonempty lines with zero scanned source-risk hits.  The three substantive statement implementations
and the named topological subgroup theorem remain active, so neither `sw` nor RH is complete.

The three finite-volume statement implementations are now fully read.  The completed-lattice
stabilizer is open because a finite generating set reduces preservation modulo the lattice to one
matrix neighborhood of the identity; it is compact because both a unitary matrix and its inverse
have entries in one compact set.  The finite class-set proof converts adelic translates into
integral Hermitian lattices, applies the finite unitary-lattice classification, and then uses a
finite open-coset cover of a compact set.  At the real places, the finite-covolume construction
splits definite signatures from the mixed-signature case; the latter uses a drift function and a
compact-mod-stabilizer bound before transporting the CM-type result back to the adelic unitary
group.  The manifest is 295 files / 37,469 nonempty lines with zero scanned source-risk hits.  The
finite lattice-classification theorem and the mixed-signature drift/transport suppliers are now
the exposed recursive boundary; `sw` and RH remain incomplete.

The first lattice-class and denominator descendants are now source-classified.  The unitary-class
file turns the Hermitian matrix into a nondegenerate sesquilinear form, clears the dual-lattice
scalar ideal uniformly, and reduces the desired finite orbit statement to the deeper
`HermClass.exists_finite_classes` theorem.  The completed-lattice openness file proves its main
coordinate reconstruction from a finite basis and open integer neighborhoods, although its three
scalar Adele inputs are forwarded from named suppliers.  Separately, a compact adelic fundamental
set is built by combining an archimedean coefficient box with the compact integral finite Adeles;
a common integer denominator for a lattice Hermitian form is constructed entrywise; and the
signature normal form is bounded by rank after invoking the stated Landherr standard-form theorem.
The manifest is 300 files / 37,867 nonempty lines with zero scanned source-risk hits.  Finite
Hermitian lattice representatives, the scalar open-neighborhood results, and Landherr remain the
current recursive boundaries; `sw` and RH are not complete.

The main mixed-signature bounding and transport layer is now source-exact.  A lattice is upgraded
to the required `Data` record by clearing all coordinate denominators and proving its definite
unitary stabilizer finite from simultaneous archimedean bounds.  For an indefinite Hermitian form,
the trace Gram matrix controls a reduced integral basis; the Hermitian Gram entries together with
the integral-basis multiplication constants form a finite set of basis types.  Equal types yield
an explicit global unitary automorphism preserving the lattice, so finitely many types give one
uniform bound for all orthonormal frames above a fixed minimum.  Separately, a ring equivalence
between the infinite tensor algebra and the product over a CM type is lifted to a topological group
equivalence of unitary groups, transporting finite-measure covers and rational stabilizers back to
the adelic model.  The manifest is 303 files / 38,657 nonempty lines with zero scanned source-risk
hits.  The reduced-Gram input and the weighted drift-function machinery remain recursive
boundaries; `sw` and the RH phase gate remain open.

The finite-representative and weighted-drift cores are now source-exact at the next layer.  An
injective multiplication map embeds all intermediate lattices between a fixed lattice and its
bounded-denominator over-lattice into the finite submodule lattice of a torsion quotient.  Finite
orthogonal lengths and finite residue representatives then encode each Hermitian lattice by a
finite tuple and produce a finite set of unitary equivalence classes.  On the real side, the
subspace height is proved invariant under lattice-preserving unitary transformations; endpoint
heights are uniformly positive, one-dimensional heights control the shortest vector, and a
weighted supremum of negative height powers satisfies a strict drift inequality.  Closed-form
Gram generators then lift this frame drift to the real unitary group.  The manifest is 305 files /
39,157 nonempty lines with zero scanned source-risk hits.  Finite orthogonal-length construction,
height/submodularity primitives, and the closed-form Gram generator remain recursive boundaries;
`sw` and RH remain open.

The majorant identity, continuous orthogonalization, compact-mod-stabilizer assembly, and full
579-line Mahler compactness implementation are now source-exact at their current layer.  The
Mahler proof combines a closed bounded orthogonal-frame set with a finite-type argument for
reduced integral Hermitian bases; equal types yield a lattice unitary transformation, and finite
coset representatives give one uniform coordinate bound.  The manifest is 366 files / 43,169
nonempty lines with zero scanned source-risk hits.  `MajorantNormalForms`,
`HermitianLatticeMaps`, `IntegralBasisReduction`, and `CuspidalExponentialDecay` remain direct
recursive suppliers; `sw` and RH remain open.

The lattice-height definition, positivity, frame-update, and endpoint layers are now source-exact,
and their four statement files are confirmed transparent adapters.  Height is defined using an
integral lattice basis of each subspace and proved independent of that choice through the
Gram-determinant/relative-index identity.  A nonzero maximal minor and an adelic product bound
give a uniform positive lower bound at each frame.  Updating one archimedean component changes
height by exactly one Gram ratio, while the unitary determinant identity fixes uniform positive
bounds at `⊥` and `⊤`.  The manifest is 330 files / 41,022 nonempty lines with zero scanned
source-risk hits.  Basis existence, change-of-basis/index identities, maximal-minor estimates, and
relative-index arithmetic remain recursive; `sw` and RH remain open.

The relative-index arithmetic used by height submodularity is now source-exact.  General additive
subgroups satisfy an exact `sup/inf` index product identity.  For the integral span inside a
lattice intersection, the quotient is finite because it is finitely generated and torsion after
clearing finitely many rational coordinates, so its relative index is nonzero.  Linear
independence makes intersections and joins of overlapping coordinate spans literal coordinate
intersections and unions; substituting these identities into the group-index formula gives the
required supermultiplicativity.  Its statement file is a transparent adapter.  The manifest is
335 files / 41,195 nonempty lines with zero scanned source-risk hits.  Basis selection,
change-of-basis Gram/index invariance, and maximal-minor norm estimates remain active; `sw` and RH
remain open.

The lattice-basis and height change-of-basis invariance branch is now source-exact.  Arbitrary
finite-dimensional bases are moved into the lattice by independent nonzero denominator scalings.
Two lattice bases of the same subspace admit a common integral refinement.  Under an integral
matrix change of basis, each archimedean Gram determinant acquires `|τ(det A)|²`, while the finite
relative index acquires exactly the absolute field norm of `det A`; the CM-type product formula
cancels these factors, making the height genuinely basis-free.  The statement module is a
transparent adapter.  The manifest is 339 files / 41,474 nonempty lines with zero scanned
source-risk hits.  The lattice denominator, CM norm-product identity, integral matrix-index
formula, and maximal-minor bounds remain recursive; `sw` and RH remain open.

The norm/index and maximal-minor branches are now source-exact.  A CM type pairs all embeddings
with their conjugates, turning the absolute field norm into the product of squared complex norms.
The index of an integral matrix image is identified with the absolute norm of its determinant by
restricting scalars to `ℤ` and applying the basis determinant index formula.  Linear independence
produces a nonzero maximal minor, whose squared norm is bounded by the full Gram determinant via a
positive-semidefinite complementary block.  Together with one uniform lattice denominator these
facts give the required relative-index upper bound.  The manifest is 345 files / 41,737 nonempty
lines with zero scanned source-risk hits.  The integer-multiple lattice lemmas beneath `LatDen`,
adapted-basis construction, and first-minimum/properness chain remain active; `sw` and RH remain
open.

The adapted-basis and common-denominator layers are now source-exact.  Relative complements split
two subspaces into their intersection and two disjoint complements; concatenating finite bases
gives one linearly independent family whose four coordinate spans are exactly the intersection,
the two original subspaces, and their join.  Independent nonzero integer rescalings move every
vector into the lattice without changing any span.  The denominator file constructs common
integrality denominators and proves bounded lattice vectors and bounded stabilizer matrices finite;
only its lattice-membership multiplier is delegated to `ExistsIntMulMem`.  The manifest is 348
files / 41,928 nonempty lines with zero scanned source-risk hits.  That multiplier and the
first-minimum/properness chain remain active; `sw` and RH remain open.

The remaining lattice-membership multiplier is now source-exact: finite span coordinates are
cleared by one nonzero integer, turning every coefficient into a ring-of-integers scalar and hence
the whole vector into the lattice.  The manifest is 349 files / 41,961 nonempty lines with zero
scanned source-risk hits.  The denominator/adapted-basis branch is closed at this level;
first-minimum/properness remains the active `sw` boundary, and RH remains open.

The height-continuity, supremum semicontinuity, and line-height-to-first-minimum branch is now
source-exact.  Fixed-subspace height is continuous on the nonsingular frame locus.  Uniform
positivity makes every fixed-dimension negative-power family bounded above; selecting a near
maximizing subspace turns its supremum into a lower-semicontinuous function.  A lower bound on all
line heights forces one CM-type majorant factor to stay large for every nonzero lattice vector,
giving an explicit positive lower bound for the first minimum.  Both statement modules are
transparent adapters.  The manifest is 354 files / 42,142 nonempty lines with zero scanned
source-risk hits.  The majorant identity and the global Mahler/compact-mod-stabilizer properness
chain remain active; `sw` and RH remain open.

The finite orthogonal-length induction and both drift-function assembly layers are now
source-exact.  A short nonisotropic lattice vector is split off by an explicit orthogonal
projection; denominator control passes the dual-lattice hypothesis to the complement, so
induction leaves only finitely many diagonal Hermitian lengths.  On frames, weighted height
suprema give a lower-semicontinuous, nonnegative, lattice-invariant function whose bounded
sublevels control the first minimum.  On the real unitary group, coordinate-matrix invariance,
orbit continuity, and measurability transport that function and its strict averaged drift.  The
closed-form Gram theorem is a thin collector for determinant submodularity, distortion,
contraction, log expansion, and finite irreducible rotations.  The manifest is 310 files / 39,656
nonempty lines with zero scanned source-risk hits.  Short-vector bounds, height primitives, and
the ten determinant/rotation suppliers are the next recursive boundary; `sw` and RH remain open.

The analytic contraction and finite-rotation branches are now source-exact.  Full-rank matrices
are right-normalized into the compact orthonormal-frame locus; a positive pointwise log expansion
there attains a uniform positive minimum.  An explicit small negative exponent converts that
uniform logarithmic gap, together with two-sided distortion, into strict averaged contraction.
Independently, four complex phases on every cross-signature coordinate pair generate a finite
symmetric Hermitian set; differences of their squares recover the off-diagonal matrix units, so
invariance forces a subspace to contain every coordinate vector.  The manifest is 315 files /
40,140 nonempty lines with zero scanned source-risk hits.  Pointwise log positivity, determinant
distortion/submodularity, and the remaining height suppliers are the active boundaries; `sw` and
RH remain open.

The pointwise strict-log and determinant-submodularity branches are now source-exact down to their
library inputs.  Gram--Cauchy--Schwarz is proved by orthogonally decomposing one column family over
another, and equality forces the residual to vanish.  If every paired log ratio were nonpositive,
that equality case would make the column range invariant under every generator square; irreducibility
then contradicts both full column rank and the proper intermediate dimension.  Determinant
monotonicity is obtained by square-root conjugation to `P * (1 + R)` and spectral positivity, while
Schur complements yield the Koteljanskii/Gram submodular inequality.  The manifest is 319 files /
40,545 nonempty lines with zero scanned source-risk hits.  Determinant distortion and the remaining
height/properness suppliers are now the active boundaries; `sw` and RH remain open.

The determinant-distortion lift and its height application are now source-exact.  The operator
norm bounds `aᴴa` by a scalar identity; semidefinite determinant monotonicity converts this into a
dimension-uniform Gram bound, including the overdetermined zero-determinant case.  The exact frame
update formula then turns Gram ratios into height ratios, giving two-sided negative-power
distortion and strict contraction on every proper nonzero subspace.  Height submodularity is also
explicitly assembled from Gram submodularity and a supermultiplicative integral relative index.
The manifest is 322 files / 40,724 nonempty lines with zero scanned source-risk hits.  The height
formula, positivity, adapted-basis/index arithmetic, and properness inputs remain recursive;
`sw` and RH remain open.

Mahler compactness, Hermitian lattice-type rigidity, integral basis reduction, and majorant normal
forms are now source-exact at their present layers.  Mahler compactness combines a compact
orthogonal-frame locus with finitely many reduced integral Hermitian lattice types.  Type equality
constructs a global lattice unitary map; integral basis reduction supplies simultaneous vector and
coordinate bounds; LDL normalization converts the majorant to a Euclidean square norm through an
upper-triangular Borel correction.  The manifest is 370 files / 43,845 nonempty lines with zero
scanned source-risk hits.  `MajPos`, real-place embeddings, quadratic lattice forms,
`LminorSubmatrixCastSucc`, and the reduced-integral-basis engine remain recursive; `sw` and RH
remain open.

The real-embedding and reduced-Gram bridge is now source-exact.  A lattice basis is first promoted
from integral independence to a real basis by combining CM-type embeddings with a trace-integral
basis and a dimension count.  Its weighted Euclidean form is positive definite.  The reduced-Gram
theorem then factors a positive matrix as a square, applies reduced-basis existence, identifies the
Gram determinant through the unimodular integral change-of-basis determinant, and obtains simultaneous
bounds on basis-vector norms and integral coordinates.  The manifest is 373 files / 44,261 nonempty
lines with zero scanned source-risk hits.  The trace-integral-basis and reduced-basis engines remain
recursive; `sw` and RH remain open.

The reduced-basis existence and quantitative estimate layer is now source-exact.  Existence uses a
positive potential infimum and a strict `3/4` descent under any forbidden adjacent swap.  Arithmetic
discreteness enters through the fact that every prefix Gram determinant is a positive integer, hence
at least one.  Size reduction and adjacent-length inequalities then give explicit vector bounds and
coefficient bounds.  The trace-integral-basis file also realizes the CM Minkowski embedding as a real
basis and identifies its real inner product with half the field trace.  The manifest is 378 files /
44,821 nonempty lines with zero scanned source-risk hits.  Size reduction, swap identities, the
orthogonalization engine, and the fundamental-domain point bound remain recursive; `sw` and RH remain open.

The core reduction mechanics are now source-exact.  Integer lower-triangular column reductions preserve
Gram--Schmidt vectors while forcing every preceding coefficient into the half-unit interval.  Adjacent
swaps have an exact two-vector Gram--Schmidt formula, which gives the exact multiplicative change in the
global potential.  An injective positive-form square root supplies an anti-Lipschitz comparison, and a
Babai-style reverse rounding recursion converts bounded orthogonal coefficients into explicit original
coordinates.  This yields a reusable discrete-normal-form paradigm: preserve an arithmetic lattice,
strictly descend a continuous potential, then extract finite quantitative coordinate control.  The
manifest is 382 files / 45,590 nonempty lines with zero scanned source-risk hits.  The Gram--Schmidt
primitive lemmas, lattice-form definitions, and bounded-basis supplier remain recursive; `sw` and RH remain open.

The reduced-Gram branch is now recursively closed at project level.  Its last primitive file proves the
Gram--Schmidt expansion, orthogonal-coordinate identity, and exact norm-square decomposition directly;
the remaining two files are definitions only and terminate at Mathlib or the already audited definition
file.  `ExistsBoundedBasis` is imported by the reduction module but is not invoked by the proofs used in
`redGram_holds`.  The manifest is 385 files / 45,741 nonempty lines with zero scanned source-risk hits.
`MajPos` and the maximal-minor/fundamental-domain chain are the next active boundaries; `sw` and RH remain open.

Majorant positivity is now source-exact at its assembly layer.  Every vector is split into its positive
projection and Hermitian-orthogonal remainder.  A signature basis plus a dimension contradiction proves
that every nonzero remainder has strictly negative original norm; consequently the majorant is the
positive-part norm minus the negative-part norm and is strictly positive off zero.  The manifest is
386 files / 45,991 nonempty lines with zero scanned source-risk hits.  The unitary-complement move and
maximal-minor recursion remain direct dependencies; `sw` and RH remain open.

The ordered-minor and unitary-complement layers are now source-exact.  Positive leading Hermitian minors
are converted recursively into positive definiteness by a one-dimensional Schur complement.  This makes
the positive projection idempotent and self-adjoint, its reflection `jp = 2 ppos - 1` involutive and
Hermitian-unitary, and the orthogonal complement strictly negative.  A unitary map fixing an isotropic
direction and its reflected partner consequently preserves the projection, majorant, and complex
structure.  This is a reusable local-certificate paradigm: recover a global positive subspace from
ordered determinant signs, then encode the indefinite-to-positive conversion by an involution.  The
manifest is 388 files / 46,577 nonempty lines with zero scanned source-risk hits.  `IsIntegralCc` and
the flow-fixing supplier remain recursive; `sw` and RH remain open.

The isotropic-flow fixing and integral-conjugation layers are now source-exact.  The flow is an explicit
rank-one shear along an isotropic vector; a rank-one Gram update and a nonzero scalar comparison control
the positive projection and majorant pairing.  Separately, CM conjugation preserves integrality and is
used to construct the full rank-one arithmetic datum, including CM type, lattice, finite stabilizer,
sign condition, and transversality.  The manifest is 390 files / 46,920 nonempty lines with zero scanned
source-risk hits.  `Signature` is already audited; only `FlowMatMulVec` remains on this branch.  `sw` and RH remain open.

The `MajPos` project-level dependency branch is now recursively closed.  Its final supplier expands the
rank-one flow matrix, characterizes positive projection by its span and orthogonality equations, and
derives the required determinant nonvanishing from the ordered-minor domain condition.  Both of its
imports were already audited.  The manifest is 391 files / 47,017 nonempty lines with zero scanned
source-risk hits.  Other `sw` suppliers and the global RH consistency audit remain open.

The first-minimum continuity and positivity assembly is now source-exact.  Nearby majorants are uniformly
two-sided comparable with Euclidean norm.  A common lattice denominator plus boundedness at every CM
embedding makes the bounded candidate set finite, while quadratic growth controls every candidate outside
that set.  Thus the infimum is locally governed by finitely many vectors, yielding continuity, strict
positivity, invariance, and proper discontinuity of the arithmetic action.  This is a reusable local-finite-
candidate paradigm for continuous infima over arithmetic sets.  The manifest is 393 files / 47,409 nonempty
lines with zero scanned source-risk hits.  Five specialized imports remain recursive; `sw` and RH remain open.

The first-minimum comparison and invariance suppliers are now source-exact at their current layers.
Unit-sphere compactness upgrades pointwise majorant continuity to uniform two-sided comparison; arithmetic
lattice action and Borel right multiplication preserve the majorant; and comparison inequalities propagate
through the infimum, square root, negative powers, and section norms.  `WeightFunctionOnFrames` and
`PnormInvStatement` are interface-definition files rather than proofs.  The manifest is 399 files /
48,231 nonempty lines with zero scanned source-risk hits.  Six specialized descendants remain recursive;
`sw` and RH remain open.

The next comparison/coordinate layer is now source-exact.  Majorants transfer across unitary maps once
their positive subspaces span each other, yielding an internal Cauchy--Schwarz inequality.  Complex
isotropic flow splits into a real rank-one shear and an imaginary hyperbolic boost with explicit two-sided
constants.  Domain openness and parameter-integral differentiability are proved directly, while Borel
frame inversion and local LU data give an equivariant differentiable Poincare lift.  The compact-unit-
sphere method is the recurring uniformization tool: prove pointwise positivity/continuity, take uniform
constants on the sphere, then extend by quadratic homogeneity and arithmetic invariance.  The manifest is
405 files / 48,917 nonempty lines with zero scanned source-risk hits.  The boost, Fourier-matrix, and local
decomposition descendants remain recursive; `sw` and RH remain open.

The flow-to-first-minimum lower-bound assembly is now source-exact.  The complex flow is split into a real
shear and imaginary boost; the real coefficient cap gives a uniform distortion factor, the imaginary
domain parameter gives a uniform boost factor, and the resulting pointwise inequality is passed through
the weighted lattice infimum and square root.  The manifest is 406 files / 49,074 nonempty lines with zero
scanned source-risk hits.  The flow-domain criterion and imaginary-majorant formula remain recursive;
`sw` and RH remain open.

The flow-domain and imaginary-majorant layers are now source-exact.  Ordered-minor positivity along an
isotropic flow reduces to one critical scalar inequality by monotonicity of the normalized minors.  The
imaginary rank-one Gram update is then matched explicitly to a hyperbolic boost whose transformed positive
subspace spans the same space in both directions, so majorant transfer gives an exact formula and lower
bound.  The manifest is 408 files / 49,257 nonempty lines with zero scanned source-risk hits.
`MajorantFamilyNorms` and `BoostLowerBounds` remain recursive; `sw` and RH remain open.

The normalized-minor and boost-lower-bound layers are now source-exact.  A rank-one determinant identity
computes every leading Gram determinant under the flow and identifies the critical normalized minor with
the isotropic-vector majorant.  Independently, every vector is decomposed into the null boost plane and its
orthogonal complement; comparison of the three nonnegative majorant components yields the sharp minimum
of the two reciprocal scale factors.  The manifest is 410 files / 49,620 nonempty lines with zero scanned
source-risk hits.  Two elementary rank-one suppliers remain recursive; `sw` and RH remain open.

The elementary rank-one transform and boost-isometry layers are now source-exact.  The isotropic shear
gives a rank-one Gram update whose determinant and inverse quadratic form obey exact fractional formulas.
The null-plane boost is expanded coordinatewise and proved both invertible and Hermitian-isometric.
The manifest is 412 files / 49,763 nonempty lines with zero scanned source-risk hits.  Positive-minor
unitization and real-flow majorant bounds remain recursive; `sw` and RH remain open.

The positive-minor unitization and real-flow majorant layers are now source-exact.  Normalized projected
majorants rise to the distinguished index and fall afterward, with strict positivity forced by the
nonzero isotropic endpoint.  The real rank-one flow is an additive one-parameter unitary group, and an
internal Cauchy--Schwarz estimate yields its explicit quadratic majorant bound.  The manifest is 414
files / 50,202 nonempty lines with zero scanned source-risk hits.  `GramDeterminantReal` remains recursive;
`sw` and RH remain open.

The positive-minor branch is now recursively closed at project level.  Hermitian symmetry makes every
Gram determinant real, while orthogonal projection increments give both the Pythagorean identity and the
adjacent-prefix determinant recurrence used by the normalized-minor argument.  Its only project import,
`Signature`, was already audited.  The manifest is 415 files / 50,426 nonempty lines with zero scanned
source-risk hits.  Other `sw` branches and the global RH consistency audit remain open.

The Fourier-coordinate and real-period lattice layer is now source-exact.  Hermitian `2 x 2` families
are encoded by four real coordinates per embedding; nondegeneracy of the trace pairing makes prescribed
frequency coordinates uniquely realizable.  The real period subgroup is discrete and spans the entire
embedding space, with full span forced by linear independence of distinct restricted embedding characters.
`IsotropicOutsideLine` is explicitly a proposition-interface file, not its proof.  The manifest is 418
files / 51,054 nonempty lines with zero scanned source-risk hits.  `TransvectionPeriodicity` and the
implementation files behind the stated Fourier/geometric interfaces remain recursive; `sw` and RH remain open.

The real transvection-periodicity layer is now source-exact.  Rank-one isotropic transvections form an
additive matrix group, their real embeddings coincide with the analytic flow, and a finite-order section
character kills the multiplier after a fixed power.  Closure induction then extends periodicity from
integral fixed-field generators to the whole period lattice.  The manifest is 419 files / 51,214 nonempty
lines with zero scanned source-risk hits.  `AdmissibleHermitianColumns` remains recursive; `sw` and RH remain open.

The admissible-imaginary-domain layer is now source-exact.  Isotropic flow changes the Gram matrix by
one Hermitian rank-one term; the determinant lemma makes every leading minor affine in the imaginary
parameter, so the flow domain is a finite intersection of strict affine half-spaces and hence open and
convex.  This is a reusable nonlinear-domain linearization paradigm.  The manifest is 420 files /
51,369 nonempty lines with zero scanned source-risk hits.  `EmbeddingHermitianPairs` remains recursive;
`sw` and RH remain open.

The real-period/admissible-flow dependency branch is now recursively closed at project level.  The flow
matrix is `1 + alpha N` with `N^2 = 0` by isotropy, so its additive group law, determinant one, inverse,
and vector action are direct finite identities.  Its sole project import was already audited.  The
manifest is 421 files / 51,469 nonempty lines with zero scanned source-risk hits.  The proposition-level
Fourier/geometric implementations and other `sw` branches remain open; RH remains open.

The flow-coefficient norm-bound layer is now source-exact.  Real isotropic flow preserves the Gram
matrix and weight factor exactly; unit-modulus Fourier phases and normalized unit-cube volume then pass
pointwise bounds through both Jacobi and Fourier coefficient integrals.  The manifest is 422 files /
51,642 nonempty lines with zero scanned source-risk hits.  `FlowIsotropicPairs` and `M3bNormHolds`
remain recursive; `sw` and RH remain open.

The normalized isotropic-pair and weighted norm-ratio layers are now source-exact.  Orthogonal subtraction
and positive rescaling produce an isotropic direction of unit majorant length, after which the fixed-flag
flow enters the required frame domain.  For the weight factor, the normalized leading minors form a
single-peaked sequence with zero endpoints; discrete summation by parts bounds every weighted logarithmic
product by the weight spread times the peak.  This is a reusable unimodal-variation control paradigm.
The manifest is 424 files / 52,033 nonempty lines with zero scanned source-risk hits.  `FlowMajorantFlags`
and `TelescopingWeightedSums` remain recursive; `sw` and RH remain open.

The flow-coefficient norm-bound branch is now recursively closed at project level.  A fixed positive
flag determines the same projection and majorant, while explicit orthogonality makes that projection
invariant under the rank-one flow.  The terminal telescoping file proves the needed single-peak weighted
logarithm bound directly over finite sums.  The manifest is 426 files / 52,223 nonempty lines with zero
scanned source-risk hits.  Other proposition implementations and `sw` branches remain open; RH remains open.

The orthogonal-frame domain and same-flag translation layers are now source-exact.  Upper-triangular
right multiplication rescales every leading minor by a positive diagonal norm square, preserving the
domain while cancelling the section character against the weight factor.  The positive flag uniquely
determines the projection, complex structure, and majorant, and the local lower-block coordinate map is
differentiable at the identity.  The manifest is 428 files / 52,580 nonempty lines with zero scanned
source-risk hits.  Three determinant/pivot suppliers remain recursive; `sw` and RH remain open.

The local sign-cancellation, pivot-log, and triangular-normalization layers are now source-exact.  Small
lower-block coordinates make the positive pivots uniformly close to one; beyond the signature break,
the Schur-complement sign `(-1)^k` cancels the prescribed leading-minor sign exactly.  The total pivot
logarithm is zero, so spread bounds control the entire weight change quadratically in the coordinate norm.
An explicit upper-triangular Gram elimination then normalizes every frame to the diagonal signature form.
The manifest is 431 files / 53,049 nonempty lines with zero scanned source-risk hits.  Three direct
linear-algebra suppliers remain recursive; `sw` and RH remain open.

The positive quadratic remainder, pivot-sign, and explicit triangular-elimination layers are now
source-exact.  An operator-norm gap below one makes `I - A* A + B* B` positive definite.  Gram elimination
then splits each pivot vector into an orthogonal previous-column part and a signed residual, giving sharp
positive and negative pivot bounds; its upper-triangular elimination matrix is constructed entrywise.
The manifest is 434 files / 53,294 nonempty lines with zero scanned source-risk hits.  `LowBlock`,
`BfSubRight`, and `DetSubUpper` remain recursive; `sw` and RH remain open.

The lower-block coordinate, signed quadratic-form, and upper-triangular minor-conjugation layers are now
source-exact.  The local chart has the explicit block Gram form `L* J L`; its Hermitian form is exactly a
positive coordinate norm minus a corrected negative coordinate norm.  Upper-triangular conjugation
rescales each leading determinant only by its initial diagonal product and conjugate.  The manifest is
437 files / 53,669 nonempty lines with zero scanned source-risk hits.  The shared operator-norm and
isotropic-coefficient suppliers remain recursive; `sw` and RH remain open.

The orthogonal-chart linear-algebra import branch is now closed at project level.  Finite-dimensional
Cauchy--Schwarz bounds the matrix operator norm defined by a supremum, completing the local coordinate
estimates.  `IsotropicCoefficientSplitting`, however, is explicitly a proposition-package interface:
it declares coefficient splitting, short-vector, Schwarz, and unipotent-move obligations without proving
them in that file.  The manifest is 439 files / 53,840 nonempty lines with zero scanned source-risk hits.
Those implementations and other `sw` branches remain open; RH remains open.

Three proposition-package implementations are now source-exact.  Dedekind-domain projectivity splits the
isotropic-line quotient and constructs the required linear coefficient retraction.  The orthogonal-chart
theorem assembles domain, weight, and majorant bounds with a direct differentiability proof.  The Schwarz
ball theorem combines a complex analytic distance estimate with explicit exponential constants to force
nonvanishing on a smaller ball.  The manifest is 442 files / 54,030 nonempty lines with zero scanned
source-risk hits.  `MajXZ` and the remaining short-vector/unipotent implementations remain recursive;
`sw` and RH remain open.

The local-chart majorant comparison is now source-exact at its main inequality layer.  In signed
orthonormal coordinates, the old and perturbed positive/negative components are related by a block of
operator norm `k < 1`; residual and cross-term estimates yield the sharp condition-number factors
`(1-k)/(1+k)` and `(1+k)/(1-k)`.  The manifest is 444 files / 54,221 nonempty lines with zero scanned
source-risk hits.  `HermCOrthonormalCoordinates` remains recursive; `sw` and RH remain open.

The orthogonal-chart norm-control branch is now recursively closed at project level.  The Hermitian form
is expressed exactly as positive-coordinate inner product minus negative-coordinate inner product, and
the positive projection solves an explicit finite Gram system.  This reduces majorant comparison to the
audited block operator estimates.  The manifest is 445 files / 54,399 nonempty lines with zero scanned
source-risk hits.  The short-vector and unipotent proposition packages remain open; `sw` and RH remain open.

The orthonormal short-vector package is now source-exact at its assembly layer.  Hermitian reduction on
the isotropic orthogonal quotient supplies a signed short basis; Gram--Schmidt turns it into a unitary
eigenframe, and a unitary correction fixing the isotropic plane places the result in a quantitatively
small local chart while preserving the required split data.  The manifest is 446 files / 54,554 nonempty
lines with zero scanned source-risk hits.  Four substantive suppliers remain recursive; `sw` and RH remain open.

The signed Gram--Schmidt eigenframe, isotropic-plane-fixing graph chart, and field-dimension layers are
now source-exact.  Separate positive/negative orthogonalization yields a unitary eigenframe that fixes the
isotropic plane.  The corrected positive subspace is represented as a graph `B A^-1`, and its slope bound
gives the local coordinate norm estimate.  Field half-degree and orthogonal-component nonvanishing are
proved directly.  The manifest is 449 files / 54,869 nonempty lines with zero scanned source-risk hits.
Three matrix suppliers and the reduced-lattice short-bound core remain recursive; `sw` and RH remain open.

The reduced-lattice short-bound core is now source-exact at its assembly layer.  The isotropic radical is
removed by passing to the Hermitian quotient lattice; a quantitative covering-radius theorem produces an
approximately signed-orthogonal short basis there, and chosen lattice lifts absorb the radical ambiguity.
The proof then verifies independence, signs, length bounds, and the small graph slope needed by the local
chart.  This is a reusable quotient-reduce-lift paradigm for degenerate arithmetic forms.  The manifest
is 450 files / 55,149 nonempty lines with zero scanned source-risk hits.  Its four arithmetic/linear-
algebra suppliers and three eigenframe matrix suppliers remain recursive; `sw` and RH remain open.

The orthogonal-quotient data assembly, same-flag unitary-basis assembly, and quadratic coefficient layer
are now source-exact.  The first two expose their named constructive suppliers transparently.  The third
proves the `2 x 2` Hermitian discriminant inequality, counts CM-type embeddings, and derives a product-
norm lower bound for every nonzero integral coefficient.  The manifest is 453 files / 55,326 nonempty
lines with zero scanned source-risk hits.  Gram/lattice transfer, pointwise unitary basis, packing, and
eigenframe matrix suppliers remain recursive; `sw` and RH remain open.

The eigenframe unitary matrix, lower-block graph matrices, and isotropic-combination algebra are now
source-exact.  Replacing one signed orthonormal frame by another of the same Gram type is unitary after
splitting off its Hermitian orthogonal complement.  The transformed positive columns decompose explicitly
into positive and negative blocks, making the graph coordinate `B A^-1`; quotient-lattice lifts preserve
pairings and independence by direct finite-sum identities.  The manifest is 456 files / 55,732 nonempty
lines with zero scanned source-risk hits.  Four geometric/algebraic suppliers and the `LatAll` covering-
radius machinery remain recursive; `sw` and RH remain open.

The Hermitian pairing-duality and isotropic-index layers are now source-exact.  The perpendicular quotient
is self-dual by treating the pairing image as a fractional ideal and using its inverse ideal to build the
required scalar correction.  A nonzero isotropic vector forces both signature sides to be nonempty, and
orthogonal projection is invariant under adding an isotropic-line component.  The manifest is 458 files /
56,028 nonempty lines with zero scanned source-risk hits.  The covering-radius `LatAll` hierarchy and the
remaining frame/block suppliers stay recursive; `sw` and RH remain open.

The `LatAll` closure adapter is now source-classified.  It contains no covering-radius proof itself; the
`Closed.approx` theorem used by the short-vector branch transparently forwards to `approxBasis_holds` and
`approxGraph_holds`.  The other imported packages are not invoked by this named dependency and remain
separate audit obligations only if reached elsewhere.  The manifest is 459 files / 56,063 nonempty lines
with zero scanned source-risk hits.  The two approximation implementations remain recursive; `sw` and RH remain open.

The approximation basis and graph assembly layers are now source-exact.  `ApproxGraph` forwards its three
graph estimates to a single named supplier.  `ApproxBasis` approximates a scaled coordinate basis by lattice
covering, separates positive approximants from corrected negative vectors, and uses Gram determinants and
orthogonality to prove independence, signs, and explicit length bounds.  The manifest is 461 files / 56,247
nonempty lines with zero scanned source-risk hits.  `ApproxGraphC` and `ApproxBasisB` remain recursive; `sw`
and RH remain open.

The next approximation suppliers are now source-exact.  `ApproxGraphC` derives negative definiteness and
quadratic-form control from a small positive-to-negative graph bound.  `ApproxBasisB` uses the adjugate and
determinant of the positive Gram block to clear denominators, preserve lattice integrality, orthogonalize the
negative candidates, and retain a full independent signed family by rank counting.  The manifest is 463 files /
56,576 nonempty lines with zero scanned source-risk hits.  `ApproxGraphB` and `ApproxBasisA` are the next direct
suppliers; `sw` and RH remain open.

The graph-map and positive-Gram suppliers are now source-exact.  Approximate scaled coordinate vectors make
the graph map injective; finite-dimensional injective-surjective duality then solves arbitrary positive
coordinates.  Strict positivity on the resulting positive span yields a positive-semidefinite Hermitian Gram
matrix, whose determinant is bounded through its nonnegative eigenvalues and weighted AM--GM.  The manifest is
465 files / 56,910 nonempty lines with zero scanned source-risk hits.  `ApproxGraphA` remains as the final new
predecessor in this approximation branch; `ApproxBasisA` otherwise closes on the previously audited
`TorsionNonvanishStatement`; `sw` and RH remain open.

The approximation graph foundation is now source-exact and the named `LatAll` approximation branch is closed.
It realizes the indefinite Hermitian form as positive Euclidean norm minus negative Euclidean norm, proves the
coordinate projections are contractive, and combines the triangle inequality with finite-dimensional
Cauchy--Schwarz to convert columnwise approximation into a uniform linear-combination error bound.  The manifest
is 466 files / 57,056 nonempty lines with zero scanned source-risk hits.  This branch closes on the previously
audited `TorsionNonvanishStatement`; other `sw` and RH frontiers remain open.

A full UTF-8 manifest integrity pass now verifies all 466 rows against the source tree: 57,056 recorded
nonempty lines, zero risk hits, zero duplicate paths, zero missing files, and zero line-count, hash, or risk-count
mismatches.  Five apparent missing paths in an initial pass were solely no-BOM UTF-8 decoding errors around the
subscript-two directory names; rerunning with explicit UTF-8 resolved them without changing source or manifest.

The fundamental-set measure interface and the `OntoS` domain-invariance supplier are now source-classified.
`FundSetMeasStatement` only declares the measure, extension, Poincare-series, onto, cusp, unfolding, and chart
proposition packages; it proves none of them.  `OntoS` proves that right upper-triangular and left arithmetic
actions preserve the positive-domain condition by explicit Gram congruence and leading-minor calculations; it
does not prove `OntoStatement`.  The manifest is 468 files / 57,291 nonempty lines with zero scanned source-risk
hits.  Implementations of the declared packages and the remaining main frontiers stay open.

The unipotent coefficient-shift and measurable fundamental-set construction are now source-exact.  The former
uses the algebraic norm to show that an integral element whose every conjugate has norm below one must vanish,
then proves an orthogonal majorant decomposition invariant under line-direction coefficient shifts.  The latter
turns a locally free countable equivalence relation into a measurable transversal by a countable local cover and
minimal-index subtraction of earlier measurable saturations.  The manifest is 470 files / 57,672 nonempty lines
with zero scanned source-risk hits.  The coefficient-shift branch closes on audited suppliers;
`ExhaustFStatementPfD` remains recursive for the fundamental-set branch, and finite measure remains a separate
open package.

The coordinate-exhaustion smoothness and interpolation-potential layers are now source-exact.  The former proves
smoothness of the unipotent chart, inverse/adjugate coordinates, determinant barriers, and the exhaustion
function, then expresses the positive domain as a finite intersection of open nonvanishing and positivity
conditions.  The latter applies discrete summation by parts to logarithms of leading Gram minors, identifies the
canonical-weight potential with log density, and proves linearity of the resulting Levi form under weight
combinations.  The manifest is 472 files / 58,163 nonempty lines with zero scanned source-risk hits.  Four named
exhaustion/interpolation predecessors remain recursive; finite fundamental-set measure also remains open.

The bounded-matrix-domain reduction and a small exhaustion helper layer are now source-exact.  Splitting the
unipotent frame across the signature boundary produces `Am = I - Z Z*`; congruence by an invertible triangular
block identifies positive-domain membership with positive definiteness of every `Am`, and the radial barrier is
the sum of `-log |det Am|`.  The helper file only supplies smoothness-order and squared-norm nonnegativity facts.
The manifest is 474 files / 58,335 nonempty lines with zero scanned source-risk hits.  Their two predecessor
files remain recursive, together with the later exhaustion/interpolation and finite-measure layers.

The indefinite Schur-complement and bounded-sublevel-set layers are now source-exact.  A positive Gram block has
a negative-definite Hermitian orthogonal complement; Schur complements then recover all signed leading-minor
inequalities.  In the model domain, `I - Z Z* > 0` bounds every matrix coordinate, while the extra radial log term
bounds the remaining coordinates; closedness plus boundedness gives compact sublevel sets.  The manifest is 476
files / 58,782 nonempty lines with zero scanned source-risk hits.  The Hermitian layer closes on an audited
supplier; `ExhaustStatementPfA` remains recursive for the abstract model-domain branch.

The determinant-kernel curvature, concrete exhaustion, and puncture-penalty layers are now source-exact.  A
two-point positive-kernel determinant inequality supplies plurisubharmonicity of the log-determinant barrier;
adding `log (1 + norm^2)` gives nonnegative Levi form and compact sublevels.  The puncture penalty
`log (1 + |g|^2) - log |g|^2` diverges at zeros, preserves nonnegative Levi form because the holomorphic log-norm
term is pluriharmonic, and retains compact sublevels.  The manifest is 479 files / 59,320 nonempty lines with zero
scanned source-risk hits.  The concrete exhaustion chain now closes internally; imported analytic suppliers for
the abstract determinant and puncture layers still require manifest coverage checks.

The finite fundamental-set measure implementation is now source-exact at its assembly layer.  It transfers
finiteness from one reference fundamental set to any other: measure invariance makes the reference-uncovered
bad set null, Tonelli expands overlap into a nonnegative sum over the arithmetic group, and fundamental-set
uniqueness bounds orbit multiplicity by one.  Thus the target measure is at most the finite reference measure.
The manifest is 480 files / 59,542 nonempty lines with zero scanned source-risk hits.  `KaUnfoldPf`,
`MeasInvStatementPf`, and `DivStartPf` remain recursive, alongside eight imported analytic suppliers.

Four small wrapper/interface layers are now source-classified.  `MeasInvStatementPf` forwards the invariant-
integral theorem to `MeasInvStatementPfL`; `LiftFactorization` merely defines the model matrix domain and its
exhaustion propositions; `DetMonoDetOneAdd` forwards determinant monotonicity to a lemma package; and
`HoloSmooth` genuinely promotes complex differentiability on an open set to infinite complex smoothness.  The
manifest is 484 files / 59,602 nonempty lines with zero scanned source-risk hits.  Six direct implementation or
foundation suppliers exposed by these wrappers remain recursive.

The holomorphic regularity, determinant monotonicity, and invariant-measure cores are now source-exact.  Complex
smoothness follows by induction on derivative order.  Determinant monotonicity factors a semidefinite matrix as
`X* X`, normalizes by `X`, and reduces to `det (I + D) >= 1` via nonnegative eigenvalues.  Measure invariance
pushes chart coordinates through a linear equivalence to Haar measure, isolates a basepoint-independent scalar,
and invokes the Iwasawa kernel integral identity.  The manifest is 487 files / 59,803 nonempty lines with zero
scanned source-risk hits.  `ExistsClmOfI` and `MeasInvStatementPfK` remain recursive; the determinant statement
interface also remains to be classified.

The common analytic statement and coordinate foundations are now source-classified.  `BergmanExistsStatement`
and `JacobianInterpolationStatement` declare families of Bergman, Ohsawa--Takegoshi, Skoda, and determinant
targets but prove none of them; `IsLocalHomeomorph` defines chart derivatives, Levi forms, volume, Bergman
projection, and the Etale--Stein package.  The determinant-monotonicity branch now closes at its required
statement interface and does not force an audit of unrelated Bergman/minimal-solution implementations.  The
manifest is 490 files / 60,203 nonempty lines with zero scanned source-risk hits.

The complex-linear derivative reconstruction, openness of positive definiteness, and log-norm Levi formula are
now source-exact.  Symmetry of the real second derivative plus compatibility with multiplication by `i` rebuilds
a complex derivative; compactness of the unit sphere gives a uniform positive quadratic-form margin; and the
Levi form of `log sum |g_i|^2` becomes the squared norm of the Jacobian component orthogonal to the value vector,
divided by its squared norm.  The manifest is 493 files / 60,443 nonempty lines with zero scanned source-risk
hits.  `MollifyEqConvolution`, the Skoda matrix foundation, and `OfRealNormSqSumMul` remain recursive.

The real-composition Levi calculus and local-maximum second-derivative layers are now source-exact.  The full
Levi chain rule separates first-derivative curvature from a squared-gradient term, and weighted Cauchy--Schwarz
shows that logarithms of sums of exponential or holomorphic-square terms remain plurisubharmonic.  A one-
dimensional mean-value argument makes the real Hessian nonpositive at a local maximum; the complex Levi real
part is then identified with one quarter of two real Hessian quadratic forms.  The manifest is 495 files /
60,860 nonempty lines with zero scanned source-risk hits.  Only
`EventuallyDifferentiableAtOfContDiffAt` remains below this pair.

The Wirtinger calculus, holomorphic mollification, and Skoda projection-matrix layers are now source-exact.
The first supplies congruence, sum/product/conjugation rules and eventual differentiability.  The second proves
that a local holomorphic function equals a compactly supported mollification near the point, yielding real
smoothness.  The third proves the value-vector orthogonal-complement projector is idempotent, has squared
Hilbert--Schmidt norm `p - 1`, and combines this with Cauchy--Schwarz to obtain the pointwise Skoda matrix
inequality.  The manifest is 498 files / 61,228 nonempty lines with zero scanned source-risk hits.  The Levi and
Skoda matrix branches close; two mollifier/statement predecessors remain below holomorphic smoothing.

The main Skoda-weight Levi calculus is now source-exact.  It independently proves the real-composition chain
rule, finite-sum rules, holomorphic squared-norm differentiation, and the same projected-Jacobian formula for
`log sum |g_i|^2`; the duplicated derivation agrees with the later `LogNormSq` route.  The manifest is 499 files /
61,580 nonempty lines with zero scanned source-risk hits.  Only `SkodaWeightStatement` is newly exposed beneath
this file; its other suppliers are already audited.

The Skoda and holomorphic-smoothness statement interfaces plus the ball-mollifier identity are now classified.
The first two declare proposition packages.  The third proves that a holomorphic function equals its normalized
radial mollification inside a ball by combining the circle mean-value identity, rotation-invariant volume,
Fubini, compact support, and mollifier normalization.  The manifest is 502 files / 61,890 nonempty lines with
zero scanned source-risk hits.  `MeasurableEmbeddingRotAbout` and `IntegralBumpProfOnePos` remain recursive below
the mollifier argument; unrelated Skoda/Bergman implementations are not pulled in merely through interfaces.

The two integral foundations below the ball-mollifier argument are now source-exact.  Rotation about a centre is
implemented as a volume-preserving measurable equivalence, so circle averaging and Fubini yield the radial
mean-value inequality and equality.  A strictly positive compactly supported smooth radial profile is then
scaled in real dimension `2n`; normalization gives a nonnegative smooth mollifier of total mass one together
with its ball-volume bound.  The manifest is 504 files / 62,152 nonempty lines with zero scanned source-risk
hits.  `Circle` remains the direct mean-value supplier, while `HoloWeakStatement` must still be classified as
an interface or implementation boundary.

The circle supplier and its weak-holomorphy interface are now classified.  `Circle` derives the complex circle
mean from the one-variable Cauchy circle-integral formula applied along a complex line, then obtains the squared-
norm submean inequality by integrating the nonnegative square difference.  `HoloWeakStatement` defines the test-
function, weak-holomorphy, regularity, mean-value, extension, and identity packages; apart from proving that zero
is a test function, it supplies no package witnesses.  The manifest is 506 files / 62,332 nonempty lines with
zero scanned source-risk hits.  The ball-mollifier/circle branch is closed at project-source level.

Three upper-bound implementations are now source-exact.  `KaUnfoldPf` covers almost every fundamental-domain
point by a rational orbit, exchanges the countable orbit sum with the nonnegative integral, transports each term
by invariant measure, and applies the pointwise kernel sum bound.  `MeasInvStatementPfK` splits Iwasawa variables
into lower and upper triangular coordinates; determinant-one lower factors and the explicit upper Jacobian reduce
the inner integral to the density times `K0`, after which the linear coordinate determinant gives the global
constant.  `DivStartPf` proves the truncated leading polynomial is a section of the same weight, bounds its
weighted norm coefficientwise, and absorbs the inverse denominator using `W^T W^{-T} <= 1`; finite fundamental-
set measure controls the remaining constant.  The manifest is 509 files / 62,920 nonempty lines with zero scanned
source-risk hits.  `KaUnfoldPfC`, `MeasInvStatementPfJ`, `JetsPf`, and
`CoefficientConvolutionOfSubCoefficients` remain recursive suppliers.

The next unfolding, Jacobian, jet-index, and coefficient-convolution layers are now source-exact.  The unfolding
layer proves measurability of the kernel and of the image of fundamental coordinates times the Borel subgroup,
including right-action invariance.  The Jacobian layer converts the diagonal triangular factors into the exact
product of squared leading-minor norms by a finite product-exponent identity.  `JetsPf` only identifies the
multi-index truncation with total degree below the cutoff.  The convolution layer chooses a common scaled period
basis, identifies its dual frequency lattice with an integer lattice, restricts sections along isotropic unipotent
flows to holomorphic periodic tube-domain functions, and applies the multivariable Fourier product theorem;
off-lattice coefficients vanish by periodicity.  The manifest is 513 files / 63,572 nonempty lines with zero
scanned source-risk hits.  `KaUnfoldPfB`, `MeasInvStatementPfI`, `JetIndepStatement`, `FlowMeanContinuity`, and
`FourMul` remain direct suppliers.

Five deeper suppliers are now source-classified.  The kernel branch embeds the arithmetic group discretely into
a product of complex general linear groups, pulls back a universal matrix-ball kernel bound, and proves unique
lower-unitriangular/upper-triangular coordinates by LU uniqueness.  The invariant-measure branch builds a compact
upper-triangular Gram window, proves its indicator measurable, and identifies its right translates with explicit
coordinate boxes.  `JetIndepStatement` is only an abstract proposition interface.  `FlowMeanContinuity` removes
the arbitrary Haar normalization and converts arithmetic Fourier coefficients to standard torus coefficients.
`FourMul` proves coefficient convolution as a genuine `HasSum` from torus `L^2` Fourier theory, including the
tube-height exponential correction and the support consequence.  The manifest is 518 files / 64,452 nonempty
lines with zero scanned source-risk hits.  `KaUnfoldPfA`, `ExtFStatementPfB`, the general-B-factor import,
`MeasInvStatementPfH`, `IsOrth`, and `FourSum` remain direct predecessors.

The matrix-ball action, extension-integrability, triangular uniqueness, and Fourier reconstruction foundations are
now source-classified.  The matrix-ball coordinate `Y = B12 B22^-1` intertwines arithmetic action with a Möbius
action and makes the kernel, domain, and density equivariant.  A Borel-invariant weighted norm then transfers
local square-integrability from fundamental coordinates to frame space.  Both LU uniqueness and indefinite-Gram
upper-factor uniqueness reduce competing triangular factorizations to diagonal factors (unit diagonal or unit
modulus respectively).  `IsOrth` is a definition-only coordinate package.  `FourSum` descends a periodic
holomorphic function to the compact torus and reconstructs it from absolutely summable Fourier coefficients.
The manifest is 524 files / 65,190 nonempty lines with zero scanned source-risk hits.  Only
`MeasInvStatementPfG` and `GROWCountStatement` are newly exposed below this batch.

The linear-coordinate determinant step and the large growth/Fourier statement interface are now classified.
The former reindexes simultaneous left multiplication into a block-diagonal map, proves determinant
`prod_tau det(A_tau)^r`, and uses the real restriction determinant `normSq` to obtain the exact Haar-measure
change-of-variables factor.  `GROWCountStatement` only defines a broad collection of growth, interpolation,
comparison, Fourier, and lattice proposition packages and supplies no witnesses.  The manifest is 526 files /
65,511 nonempty lines with zero scanned source-risk hits.  `MeasInvStatementPfF` and `FamilyLeCoords` remain the
two newly exposed direct suppliers.

The LU integration split and weighted-atlas definition layer are now source-classified.  The LU map covers a
full-measure set, its real Jacobian is the complex norm square of the product of diagonal upper coordinates, and
a volume-preserving coordinate partition plus Fubini splits the integral into lower- and upper-triangular
variables.  `FamilyLeCoords` defines the weighted-atlas, section, curvature, zero-set, vanishing-order, flatness,
and multi-index language but proves no analytic package.  The Fourier-interface branch therefore closes at the
project-source definition layer.  The manifest is 528 files / 65,714 nonempty lines with zero scanned source-risk
hits.  Only `MeasInvStatementPfE` remains newly recursive below this batch.

The upper-triangular box integral is now source-exact.  Its coordinate box has finite positive measure, the LU
diagonal Jacobian is bounded above and below there, and an invertible upper-triangular left action scales both the
Jacobian and box indicator by explicit determinant/diagonal factors.  A real-linear Haar change of variables then
gives the exact inner-integral constant used by the invariant-measure proof.  The manifest is 529 files / 65,887
nonempty lines with zero scanned source-risk hits.  `MeasInvStatementPfD` is the remaining direct predecessor.

The determinant of the upper-coordinate left-action map is now source-exact.  A lexicographic order makes its
coordinate matrix triangular, so its determinant is exactly the product of the acting upper-triangular matrix's
relevant diagonal entries.  The manifest is 530 files / 65,974 nonempty lines with zero scanned source-risk hits.
`MeasInvStatementPfC` remains the next direct predecessor.

The full-measure LU domain is now source-exact.  Vanishing of successive leading principal minors is handled by
induction: after all other coordinates are fixed, the next determinant is affine in one diagonal coordinate with
nonzero previous minor as slope, so each fibre contains at most one zero.  Product-measure slicing makes that
stratum null, and a finite union gives a null complement to the LU domain.  The manifest is 531 files / 66,096
nonempty lines with zero scanned source-risk hits.  `MeasInvStatementPfB` remains the direct predecessor.

The LU existence/uniqueness and coordinate-surjectivity layer is now source-exact.  Nonvanishing leading minors
construct a unit lower-triangular elimination matrix and an invertible upper factor; triangular uniqueness makes
the encoded LU map injective, while the pointwise decomposition at each embedding proves that every fully
nondegenerate matrix tuple lies in its image.  The manifest is 532 files / 66,278 nonempty lines with zero scanned
source-risk hits.  `MeasInvStatementPfA` and `GeneralBFactForm/Imports` remain direct predecessors; `UMatUpper`
was already audited.

The LU differential/Jacobian base and full triangular uniqueness theorem are now source-exact.  Coordinatewise
Fréchet differentiation of the polynomial LU map gives a triangular derivative matrix; its complex determinant
is the product of the repeated upper diagonal coordinates, and restricting scalars to `R` turns this into the
complex norm square used by the real change-of-variables theorem.  The independent uniqueness proof shows two
unit-lower/invertible-upper factorizations coincide because their ratio is simultaneously lower and upper
triangular with unit diagonal.  Both files close at Mathlib.  The manifest is 534 files / 66,537 nonempty lines
with zero scanned source-risk hits.  The project-source invariant-measure chain `PfA` through `PfL` is closed.

The first two main `Onto` suppliers are now source-exact.  The open-set chart adapter proves that abstract
`dbar`, Levi, and volume structures agree with Euclidean coordinates and transports the abstract Hormander
solution back to the ambient open set with the same weighted estimate.  The coordinate-regularity layer proves
openness and smoothness of the frame domain, density, exhaustion height, and kernel weight; it derives
plurisubharmonicity of `rhF` from the gradient package, explicitly treating the zero-dimensional coefficient
case.  The manifest is 536 files / 66,896 nonempty lines with zero scanned source-risk hits.  `Hormander` and
`MeasurableSetImageOfIsLocalHomeomorph` remain newly exposed direct suppliers.

Three more `Onto` foundations are now source-exact.  The extension layer combines the identity theorem, local
nullity of a nontrivial holomorphic zero set, and local `L2` removability to glue a global holomorphic extension.
The weight layer forms a measurable nonnegative modulus-square times metric weight and proves exact Borel and
arithmetic-group invariance.  The energy-rigidity lemma converts an orthogonality identity and a strict `q < 1`
weighted estimate into zero energy using Young's inequality, integrability, and norm-of-integral bounds.  The
manifest is 539 files / 67,218 nonempty lines with zero scanned source-risk hits.  `MvBlowup` and `ImportsAlt`
remain newly exposed below the extension layer.

The concrete Hormander step and its local-removability estimate are now source-exact.  The potential
`Ps - log densF - bb*rhF` retains nonnegative Levi form because the assumed curvature margin dominates the
cutoff's gradient cost; an exact `dbar` calculation then yields the weighted solution estimate with contraction
constant `bb^2*C/(m-bb)`.  On compact balls, positive lower bounds for the metric weight and density and a finite
upper bound for the kernel convert that global weighted error into local unweighted `L2` control off the zero
set.  The manifest is 541 files / 67,596 nonempty lines with zero scanned source-risk hits.  These two files add
no new direct predecessors.

The central `Onto` vanishing argument is now source-exact.  Kernel unfolding first makes the source energy finite;
the Hormander correction is extended across the zero set and lifted back to an automorphic form.  Pair unfolding
turns the assumed orthogonality into the exact energy identity, the strict contraction lemma forces that energy
to zero, absolute continuity plus continuity upgrades almost-everywhere vanishing to pointwise vanishing, and the
big-cell theorem propagates it over the full domain.  The manifest is 542 files / 67,850 nonempty lines with zero
scanned source-risk hits.  This file adds no new direct predecessors.

The final `Onto` Hilbert-space interface layers are now source-exact.  Restricting `muF` to the fundamental set
and multiplying by the metric density produces the `L2` measure; `InFF` implies `MemLp`, and the abstract `L2`
inner product is identified with the original weighted fundamental-set integral.  The realizable-data predicate
`Dt` is proved closed under zero, addition, and complex scalar multiplication, with a total `TL` embedding into
`L2`.  The manifest is 544 files / 68,099 nonempty lines with zero scanned source-risk hits.  No new direct
predecessors arise before the main `onto_of` assembly.

The main `onto_of` assembly is now source-exact.  Realizable Poincare images form a finite-dimensional subspace
of the weighted `L2` space.  Orthogonal decomposition writes the target as a realizable component plus a residual;
the residual is converted back into a bounded automorphic section, the previously audited vanishing theorem kills
it, and the target is therefore exactly the Poincare lift of the realizable component.  The argument does not
assume density or surjectivity as an extra package.  The manifest is 545 files / 68,304 nonempty lines with zero
scanned source-risk hits.  The named `OntoStatementPf` A--J chain is source-closed modulo four deeper analytic
suppliers: `Hormander`, `MeasurableSetImageOfIsLocalHomeomorph`, `MvBlowup`, and `ImportsAlt`.

The four exposed `Onto` analytic suppliers are now read at source level.  The Hormander theorem uses the test-form
estimate to bound a functional on the range of the weighted adjoint, applies a Hilbert-space Riesz extension,
derives the weak dbar equation by testing one coordinate at a time, invokes weak-to-holomorphic regularity, and
retains the exact weighted norm bound.  The chart-volume file builds a countable disjoint chart cover, proves
measurability of fibre cardinality, constructs the multiplicity-counting volume, identifies it with Euclidean
volume on injective charts, and proves finiteness on compact sets.  `MvBlowup` supplies local L2 removability,
nullity of nontrivial holomorphic zero sets, the radial mean inequality, and the sharp power-integrability
criterion.  The actual fourth dependency is `WeakHolomorphy/ImportsAlt`, not the unrelated identically named
CompanionTheory aggregator: it proves the several-variable identity theorem by restricting to a complex line and
using the one-variable analytic identity theorem.  The manifest is 549 files / 68,744 nonempty lines with zero
scanned source-risk hits.  Their newly exposed direct implementation suppliers remain under recursive audit.

The named-call closure below those four suppliers is now complete.  The weighted Hormander path constructs the
test-form submodule and weighted adjoint, proves its continuity, compact support and `L2` membership, realizes the
bounded functional by Hahn--Banach/Riesz on the actual range closure, and converts weighted global `L2` control
to local unweighted control on compact sets.  Chart independence is proved from eventual equality of overlapping
inverse charts; Wirtinger product/support laws and a finite smooth chart partition then give the global
integration-by-parts identity used by the weak dbar equation.  The chart-volume construction is thereby closed at
Mathlib and the already audited local-homeomorphism definitions.

The removability path is also recursively closed.  A logarithmic cutoff around a holomorphic zero set is bounded
by Cauchy line estimates and a twice-integrated Green identity; bandwise Cauchy--Schwarz makes its dbar error tend
to zero.  Weak holomorphy is regularized by normalized radial mollifiers, whose scale independence follows from
the complex-line mean-value theorem and convolution symmetry.  Local representatives agree almost everywhere,
hence everywhere on overlaps, and a countable chart cover glues them globally.  The mean-power and blow-up
claims reduce to the exact real dimension `2*n` and the radial integrability criterion.  Imported aggregate files
were followed only through the named theorems actually used; for example `Hormander.lean` calls
`rieszOnRange`, whose implementation was read directly, but does not call the unrelated remaining conjuncts of
`hilbertLemmas`.  The manifest is 575 files / 72,842 nonempty lines with zero scanned source-risk hits.  This
closes the dependencies of `F.hormander` and `MvBlowup`, but not yet the full theorem actually called by
`OntoStatementPfA`: that call resolves to `NormFibrations/Hormander.hormander`, whose assembly additionally invokes
`E.ap`, `E.tStarIbp`, `chain`, four mollifier suppliers, and `F.hStatement_of`.  Those named suppliers are the next
recursive frontier.  Other RH package fields also remain open, and no Lean compilation is claimed.

The higher theorem actually used by `OntoStatementPfA` is now recursively closed at the source/named-call
standard.  Its basic estimate is not an opaque assumption: the integrated Bochner--Kodaira identity follows from
weighted integration by parts and the explicit second-derivative commutator, then an epsilon split absorbs the
cutoff-gradient term.  The density package performs compact cutoff, exponential unweighting, finite chart
localization, Euclidean graph-norm mollification, chart transport back, and a closure limit.  The test inequality
uses an orthogonal decomposition onto the closed weak-`sbar` subspace; weak solutions are regularized chartwise,
shown equal on overlaps, and glued through a countable cover.  The mollifier branch proves support, smoothness,
Young control, derivative commutation, and `L2` convergence rather than postulating them.  Forty-five files and
6,970 nonempty lines were added, bringing the manifest to 620 files / 79,812 nonempty lines with zero scanned
source-risk hits.  Thus the full named `Onto` branch is source-closed; other final-package fields and the later
cross-chain review remain open, Schanuel stays gated, and no Lean compilation is claimed.

The `udbl` root has now received a separate declaration-level call-site reconciliation.  Its active
proof term uses the Cartan-cell partition, the constructed Borel-spherical replacement, the three
implemented Hecke-series identities, finite double-coset regrouping, and normalized open-subgroup
coset integration.  The corresponding implementation files and their named suppliers are all in
the manifest above and have zero scanned risk hits.  The proposition's `HasSatake` witness and
normalized zonal function are explicit theorem arguments, not hidden existence claims.  This
closes `udbl` at the source/named-call standard; the much larger raw import closure and historical
count-uniqueness question do not add proof-term descendants.  No Lean build is claimed, and the
separate global `sw` frontier remains active.

The `sw` call-site audit has exposed a substantive adapter below
`weilSiegelFormulaUnitary_of_two`.  Thirty-two direct files and 1,801 nonempty lines implement the
standard unitary chart, transported Schrodinger model, Levi/unipotent/Weyl formulas, flat-section
identity, Iwasawa height, quotient-sum transport, theta-kernel identification, and the four analytic
interfaces used by the final substitution.  These files were absent from the previous manifest;
they are now recorded above with zero scanned source-risk hits.

The four `BlockDecomposition/*Statement` files are thin theorem adapters rather than proof leaves.
Their actual constants are implemented by Godement comparison with a positive standard section,
the Levi--unipotent factorization of the Weil action, continuity of the Siegel--Weil section, and an
explicit matrix formula for continuity of the inverse unitary chart.  The two theta-convergence
adapters similarly resolve to the lower-semicontinuous-seminorm construction and direct domination
of the theta kernel by its absolute theta sum.  Six implementation files and four newly exposed
analytic suppliers add 868 nonempty lines.  The manifest therefore has 662 files / 82,481 nonempty
lines, with zero scanned risk hits.

This does not yet close `sw`.  The remaining recursive frontier consists of the actual suppliers
used by the Godement standard-section comparison and by the absolute-theta finiteness argument,
including their height/spherical convergence, Schwartz-coordinate, and covolume construction
paths.  Common imports not named in those proof terms are not being promoted to dependencies.  No
Lean compilation is claimed, and the RH-to-Schanuel gate remains closed.

The Godement standard-section side is now recursively source-closed.  In particular,
`GlobalTheory.Eis.sphConv` is a proved theorem in `DetGramSmul`, not a packaged convergence
assumption.  Its proof combines an archimedean lattice reduction with a finite-adele integral
translate, chooses short independent rows using successive minima and a Gram-determinant bound,
places the remaining skew-Hermitian coordinates in a compact adelic cover, and applies the
explicit `OneMemEntries.core` injection to bound every quotient fibre by finite skew-matrix data.
The resulting polynomial fibre bound is converted into summability by a finite product of
geometric series.  The compact fundamental-domain, rational-point discreteness, CM adele split,
and finite/infinite base-change maps used in this argument have all been followed to concrete
proofs or previously audited suppliers.

The Schwartz-coordinate side is also source-closed at the named-call standard.  Its inverse
infinite chart is constructed from the CM-type/infinite-place bijection and the decomposition in
the `1` and square-root directions; its finite section comes from the proved topological ring
equivalence between the full adele tensor product and its infinite/finite factors.  The finite
base-change equivalence is itself built by local completion maps, strong approximation, integral
adelic completeness/separatedness, and denominator clearing, rather than assumed.

Seventy-four newly read files and 6,025 nonempty lines have been added.  A complete row/hash
recount also corrects the preceding prose total, which was one 109-line file ahead of the actual
manifest.  The authoritative manifest now contains 735 files / 88,397 nonempty lines, with no
duplicate paths, no hash mismatches, and zero recorded source-risk hits.

`sw` nevertheless remains open.  The theta-integrability proof calls `schSchwartz`; resolving its
thin adapters exposed a genuine Schwartz--Schrodinger descendant family: continuity and
integrability of the doubled Schrodinger transform, derivative closure along real Heisenberg
directions, real-size decay, theta-series reconstruction, periodisation/injectivity, and the
mixed-model generator laws.  The root adapters and five immediate implementations are now read,
but their active implementation descendants still require recursive closure.  No Lean build is
claimed, and Schanuel remains gated.

### `toHypothesesX.sw`: Schwartz majorants and Witt-restriction character chain (2026-11-24)

The theta-integrability descendants have now been followed through the analytic majorant and
mixed-model layers.  Compact finite support and archimedean polynomial decay produce a continuous
Schwartz majorant; rational-shift summability and an explicit coordinate-coset covering make that
majorant integrable.  Real coordinate size is controlled by finitely many dual symplectic
pairings, while Heisenberg derivatives are absorbed by finite Sobolev-word seminorms.  Termwise
differentiation of the theta series is justified by compact-parameter summable bounds rather than
being assumed as an interface.

The Witt branch identifies the rank-zero restriction with Schrodinger periodisation, proves the
mixed-model generator formulas, and reduces the Levi ambiguity to continuous unit-circle
characters.  The source `GL` character is forced through determinant by transvection generation
and stable range one for adeles; a Hecke character trivial at every split place is killed by a
congruence-modulus and density argument.  The restriction-intertwining character is constructed
from the Weil action, shown continuous and rationally trivial, and then made trivial at split
places using invariant forms.

Sixty-four newly read files and 5,953 nonempty lines have been added.  A full-table validation now
gives 799 files / 94,350 nonempty lines, with no duplicate or missing paths, no line-count or hash
mismatches, and zero recorded source-risk hits.  This batch does not yet close `sw`: active
descendants remain below the isotropic-frame/Witt-decomposition, rational Levi-scaling,
restriction-continuity, coefficient-integral, and half-invariant-form nonvanishing suppliers.
No Lean compilation is claimed, and Schanuel remains gated.

### `toHypothesesX.sw`: Witt restriction, Fourier unfolding, and nonvanishing batch (2026-11-24)

The next active Witt-restriction layer is now source-indexed.  It constructs dual isotropic
frames and explicit Witt decompositions, realizes rational Levi scalings, proves unipotent
stabilizer scalarity by a concrete commutator calculation, and establishes continuity,
smoothness, Heisenberg covariance, and nonvanishing of the restricted theta function.
Surjectivity down the Witt tower is obtained by adjoining a rank-zero theta factor with
nonzero restriction.

The coefficient branch unfolds restricted theta matrix coefficients through an explicit
isotropic/middle/complement decomposition.  Product fundamental domains and Haar transport
reduce the identity to rational translate periodisation and compact-quotient Fourier
inversion.  The analytic input is an implemented integrability estimate with repeated
real-direction integration by parts, polynomial decay, finite-adelic lattice constraints,
and a summable translate majorant.  The Levi intertwiner is then forced to be a circle scalar
by surjectivity, norm scaling, Heisenberg equivariance, and the theta-function Schur lemma.
The half-invariant-form branch obtains nonvanishing from local constancy, compact support,
separating characters, and Fourier uniqueness.

Eighty newly reconciled files contribute 5,331 nonempty lines.  A pre-existing 109-line
manifest row omitted from the preceding narrative count was also recovered, and its malformed
61-character SHA entry was corrected after a full reread and a clean Git comparison.  The
authoritative full-table validation is therefore 880 files / 99,790 nonempty lines, with no
duplicates, missing paths, line-count mismatches, SHA mismatches, or recorded source-risk hits.

This does not yet close `sw`.  Active descendants remain below the Levi norm-scaling,
theta-square-integrability, Schur, lattice-level, compact-quotient uniqueness, and
half-character separation inputs.  No Lean compilation is claimed, the whole-chain review
and Schanuel extraction remain gated, and Schanuel itself remains untouched.

### `toHypothesesX.sw`: Levi norm scaling and theta coefficient summability (2026-11-24)

The Levi norm-scaling branch is now explicit through its main analytic transform.  Mixed-model
Parseval is proved pointwise by commuting isotropic Heisenberg translations, reconstructing the
theta value from its restrictions, and applying dominated interchange of sums and integrals.
A parameterized unfolding theorem supplies the global integral identity, while the restricted
norm is identified with the Fourier transform of an isotropic matrix coefficient.  Weil
equivariance transports those coefficients, the unitary determinant has adelic absolute value
one, the left/right matrix action contributes the exact Haar modulus, and Fourier injectivity
turns equality of all phase integrals into equality of the underlying norm functions.

The matrix-coefficient integrability prerequisites are also source-exact at this level.
Theta functions are square-integrable on the compact quotient, real Heisenberg derivatives are
skew-adjoint, and finite-point coefficients become locally invariant through a finitely generated
completed lattice, an open congruence level, and self-dual frame lattices.  The theta coefficient
series obtains rapid frequency decay by repeatedly differentiating along finitely many real
Heisenberg directions.  An injective integer-frequency coordinate map and a product of
one-dimensional summable weights then give absolute summability; compact-quotient character
uniqueness reconstructs the value at zero.

Thirty-six newly reconciled files contribute 2,783 nonempty lines.  The authoritative manifest
now validates at 916 files / 102,573 nonempty lines, with no duplicate or missing paths, no
line-count or SHA mismatches, and zero recorded source-risk hits.

The `sw` branch remains open because the Haar-modulus proof exposes its local-completion and
restriction-of-scalars suppliers, while the lattice-level and compact-quotient Fourier arguments
still expose their self-duality, character-separation, and finite-adelic descendants.  No Lean
compilation is claimed; whole-chain review, Schanuel extraction, and Schanuel itself remain gated.

### `toHypothesesX.sw`: adelic matrix Haar modulus decomposition (2026-11-24)

The exact Haar modulus used by Levi norm scaling is now source-indexed through its global
assembly.  An open embedding preserves the additive Haar character by comparing comap measures;
product homeomorphisms multiply the characters; and over an Artinian reduced locally compact
ring the character of matrix multiplication is the modulus of the determinant.  Finite adeles
are split into a finite product of selected completions and a compact integral part through an
explicit open embedding, so the compact factor contributes modulus one and the selected local
factors contribute the product of their norms.

For the tensor-extension matrix space, restriction of scalars is implemented by a continuous
coordinate equivalence.  Conjugating left/right matrix multiplication through that equivalence
gives a finite matrix over the base adeles.  Its determinant is computed from the Kronecker
representation as `det(g)^n * det(a)^m`, and the normalized infinite/finite idele product is
identified with the adelic absolute value of the algebraic norm.

Twenty-two newly reconciled files contribute 590 nonempty lines.  The authoritative manifest
now validates at 938 files / 103,163 nonempty lines, with no duplicate or missing paths, no
line-count or SHA mismatches, and zero recorded source-risk hits.

The remaining active descendants include the local completion Haar-modulus formulas, the
totally-real product formula, and the deeper finite-adelic topology/restriction-of-scalars
inputs, together with the self-dual lattice and character-separation branches.  Thus `sw`,
the full-chain review, compilation, and Schanuel extraction remain open; no Schanuel argument
has been started.


### `toHypothesesX.sw`: local Haar modulus and invariant-functional vanishing (2026-11-24)

The local-completion modulus is now explicit down to its genuine suppliers.  A valuation ball
is scaled one residue-field step at a time, the residue-field cardinality is identified with the
absolute ideal norm, and the resulting integer recurrence gives the exact finite-place modulus.
At infinity an additive topological equivalence transports the Haar character to a finite product
of real lines.  Combining the finite and infinite formulas with the number-field product formula
gives the global normalized modulus used in Levi norm scaling.  The tensor-extension and matrix
layers are connected by a continuous restriction-of-scalars equivalence and the Kronecker
determinant formula.

The character-separation branch is also source-explicit through its main contradiction.  On a
compact additive quotient, the span of separating unitary characters is a self-adjoint algebra;
Stone--Weierstrass and continuity turn vanishing of every character coefficient into pointwise
vanishing.  For the theta stalk, an open finite-adelic level gives torsion on every orbit, a
maximal-ideal quotient extracts a character eigenfunctional, and local nontriviality plus a
relatively compact annihilator supplies coordinatewise dilations.  The Heisenberg commutator then
converts invariance on one half-space into a nonzero scalar multiple of the hypothesized zero on
the complementary half-space, forcing the theta function itself to vanish.  A separate vacuum
construction supplies nonzero theta functions, while equality of all diagonal matrix coefficients
forces two theta functions to differ by a unit scalar.

Seventeen newly reconciled files contribute 2,427 nonempty lines.  The authoritative manifest now
validates at 955 files / 105,590 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

This still does not close `sw`.  The active descendants are now concentrated in the compact
fundamental-domain measure lemma, the complex-power rigidity lemma, split-idempotent local models,
standard-character uniqueness and trace formulas, and the remaining theta coordinate-transport
suppliers.  No full Lean compilation is claimed; whole-chain review and Schanuel extraction remain
gated, and no Schanuel proof attempt has begun.


### `toHypothesesX.sw`: compact quotient and split-place suppliers (2026-11-24)

The compact-quotient analytic inputs are now source-closed at the named-call level.  A compact
cover of the additive quotient bounds the measure of every additive fundamental domain, and
normalizing Haar measure gives a unit-volume domain.  The auxiliary complex-power rigidity lemma
uses repeated squaring: if every power remains within radius `1/2` of one, a geometric lower bound
forces the original number to equal one.  These are exactly the two compactness inputs used by the
character-separation and eigenfunctional arguments above.

The split-place construction is now explicit through its global assembly.  A local split
idempotent reduces every element on its image to one scalar in the chosen completion.  At places
over two, the relation `a - a^2 = 2b` gives a valuation dichotomy, allowing the local idempotent to
be corrected modulo twice the integral lattice.  A finite set of such places is then assembled
into pairwise orthogonal split idempotents, with the residual terms still twice integral.  In the
standard-character branch, the different ideal identifies the finite conductor; density of
integral finite adeles extends the rational trace formula; and the sum over all real embeddings is
identified with the field trace, proving that every finite local component is nontrivial.

Nine newly reconciled files contribute 1,310 nonempty lines.  The authoritative manifest now
validates at 964 files / 106,900 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

The remaining open descendants include the integral split-idempotent and global two-adic lattice
suppliers, finite-adele character extension/density inputs, the infinite/finite theta-closure
lemmas, and the coordinate transport used by the nonzero vacuum construction.  Therefore `sw`,
the whole-chain review, full Lean compilation, Schanuel extraction, and Schanuel itself all remain
open.


### `toHypothesesX.sw`: theta closure and arithmetic-coordinate transport (2026-11-24)

The two-adic and standard-character descendants are now source-closed at their named-call level.
Hensel lifting constructs the local idempotents over places above two; their finite adelic assembly
decomposes one into orthogonal place idempotents plus twice an integral remainder.  Almost-integral
membership and fractional-ideal duality then place these tensors in the required adelic lattice.
Strong approximation extends the rational character identity from integral rational points to all
integral finite adeles, while the CM-type embedding sum identifies the infinite contribution with
the field trace.  Together these construct the global standard character and prove the required
finite local nontriviality.

The theta-analytic descendants are also explicit.  Infinite real translations preserve the theta
conditions, differentiation along real lines stays inside the theta space, and finite Heisenberg
translations are controlled by an open character kernel.  Continuity is reconstructed locally
from finite-level invariance and smoothness on the infinite slice; finite-dimensional coordinates
identify multivariable smoothness with smoothness along all real directions.  The resulting
projectors commute with the differential operators used by the Schwartz-Schrodinger datum.

Finally, the coordinate-change proof transports the symplectic form, rational lattice,
finite/infinite parts, split support, theta conditions, Weil datum, and normalized norm integral.
Its arithmetic inputs reduce to finite matrix trace identities, the nonvanishing of the chosen
purely imaginary coordinate, and explicit infinite-place charts.  The theta functions themselves
form a verified complex submodule; the separately imported `junkLift` construction changes a
model branch but is not being counted as a nonzero-vacuum proof.

Twenty-two newly reconciled files contribute 2,686 nonempty lines.  The authoritative manifest now
validates at 986 files / 109,586 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

This still does not close `sw`.  The remaining audit must isolate and source-close the actual
nonzero-vacuum supplier, the large adelic data/measure instance package, and any still-unregistered
formalism inputs reached by the theta and coordinate bridges.  Whole-chain assumption/interface
review and full Lean compilation have not begun; Schanuel extraction and Schanuel itself remain
gated behind those steps.


### `toHypothesesX.sw`: nonzero Gaussian vacuum and self-dual lattice branch (2026-11-24)

The actual nonzero-vacuum supplier is now source-closed at the named-call level.  It constructs a
Gaussian lattice series from a continuous bicharacter and a positive compatible complex structure.
Coercivity follows from compactness of the unit sphere; Gaussian summability is reduced to inverse-
power summability on a discrete lattice; and a finite character-elimination argument proves that a
parameter can be chosen where the series is nonzero.  Locally uniform derivative bounds justify
termwise differentiation and yield both smoothness and the Fock annihilation equation.

The finite-adelic semicharacter is explicit: it is supported on a completed-lattice neighbourhood,
is constant in infinite directions, and its twofold and split-half translation laws follow from
self-dual pairings.  The self-dual branch itself is reduced to strong approximation, trace duality,
a projective-module dual family, and the decomposition of one into split place idempotents plus a
twice-integral remainder.  Thus twofold invariance and the two complementary half-invariances
combine to full lattice invariance.

The resulting nonzero theta function satisfies quasi-periodicity, open finite level, continuity,
real-direction smoothness, lattice-vacuum conditions, and every local Fock-vacuum condition.
Cocompact mean-square integration then proves the norm constant is positive and rescales the
function to unit norm.  The statement-layer files were checked to be direct exports of these
implementations, without added hypotheses.

Thirty-seven newly reconciled files contribute 2,794 nonempty lines.  The authoritative manifest
now validates at 1,023 files / 112,380 nonempty lines, with no duplicates, missing paths,
line-count mismatches, SHA mismatches, or recorded source-risk hits.

This substantially narrows but does not yet close `sw`.  Remaining work includes the large adelic
data/measure instance package, the foundational host/rank files reached by the arithmetic branch,
and a recursive direct-import audit to ensure no implementation remains hidden behind statement
exports.  Whole-chain assumption/interface review and full Lean compilation remain pending;
Schanuel extraction and Schanuel itself have not begun.

### `sw` adelic data and host/rank integration audit (2026-11-24)

The remaining three large integration files have now been read in full.  The 648-line adelic
package constructs `AFs`, `CuspS`, `ThS`, `KfinS`, `WeilFun`, `RecFun`, the positive-density real
measure, tower/lower-Witt spaces, and the record bridges into `AllTied`.  Its trivial-tuple measure
scale is obtained by the explicit choice `mY := 1`; it is a construction, not an added analytic
assumption.  The 381-line norm-sum file supplies rational/integral adelic groups, double cosets,
stabilizer weights, and the rank-zero coordinate/norm identities used by the arithmetic host
branch.  The 1,215-line rank-bound file is a broad integration layer: its named monotonicity result
is elementary, while the body proves host/CM, signature, Fock/Weyl, local-place, and lattice-scale
bridges.  Its final principal-datum result remains explicitly conditional on `DiffKPrincipal` and
`CcNorm`; neither condition is silently promoted to a theorem.

These three files and eleven previously fully read direct imports of the rank-bound layer were
added to the authoritative manifest.  The manifest now validates at 1,037 unique files / 115,976
nonempty lines, with no missing paths, duplicate paths, line-count mismatches, SHA mismatches, or
recorded source-risk hits.  A UTF-8-aware validation was required because legacy PowerShell
decoding otherwise produces false missing-file reports for Unicode filenames.

This does not close `sw`: direct-import comparison exposes at least 169 unregistered immediate
dependencies below the newly registered aggregation modules, concentrated in Frobenius/host,
Harder--Narasimhan, graded-Weyl/Fock, Satake/Iwasawa, and adelic height branches.  Recursive closure,
whole-chain interface review, and a full Lean build remain pending.  Schanuel extraction and
Schanuel itself have not begun.

### `sw` statement suppliers and lower adelic dependencies (2026-11-24)

The forty-three statement wrappers immediately used by the adelic/Fock integration files were
checked against their exported implementations.  Their forty-three next-layer suppliers were then
read in full.  The constructive part includes the Weyl killed-order induction, the unimodularity of
the real indefinite unitary group, local-to-global quadratic-norm obstructions, hyperbolic
completion, sign-basis and signature normal forms, finite-adelic norm-minus-one, explicit standard
Hermitian spaces, two-step unipotent compact reduction, and the adelic unitary action/embedding
formalism.

Several boundaries remain essential.  `RootOfUnityEightQMemCoeffGaloisSubfield.lean` packages
capitulation, coefficient-field, and roots-of-unity inputs as fields of `Pre` and `Base`; it proves
consequences of those fields but not their unconditional existence.  Likewise
`FamilyMassVolumeIdentityOfClassDecomp.lean` proves mass equals volume from `DefClassDecomp`, while
the finite double-coset decomposition is still an explicit premise.  The final `ProductInfFin`,
`AtRealSpec`, `HypOpenCompact`, `ConstTermExists`, `DefiniteCuspidal`, `ToScalarMem`, and `EmbSpec`
items in `AdelicUnitaryGroups.lean` are proposition definitions, not established theorems.

These forty-three files add 5,146 nonempty lines.  The authoritative manifest validates at 1,133
unique files / 125,034 nonempty lines, with no missing paths, duplicate paths, line-count or SHA
mismatches, or recorded source-risk hits.  Their direct imports expose thirty-one unregistered
files, concentrated in the remaining local-norm suppliers, real-place polar decomposition,
Satake/Iwasawa standard-form modules, host/tower foundations, and shared `Imports` bridges.

This does not close `sw`.  Recursive supplier closure, whole-chain assumption/interface review,
and a full Lean build remain pending.  Schanuel extraction and Schanuel itself remain behind those
gates.

### adelic norm, theta-data, and Frobenius supplier audit (2026-11-24)

Thirty-one direct suppliers below the preceding adelic/Fock batch were read in full.  The genuine
constructive content includes enlarging finite sets of places for S-units, the ultrametric square
root contraction, admissible local-norm construction, odd-place norm forms, orthogonalization of
symmetric forms, local quadratic roots, real indefinite-unitary polar decomposition, standard
Hermitian forms and signatures, explicit place/valuation bridges, and a cyclic-power host-field
construction with Artin descriptions of Frobenius, inertia, and decomposition groups.

The interface boundary is substantial.  `DataHost`, `DataSpaces`, `DataTheta`, and
`RhoDetPrimeEqMuTildeMulChiPow` put many arithmetic, signature, theta, pairing, and local-theory
facts into structure fields.  `TiedWeil` likewise makes automorphy, unitarity, theta realization,
and the theta integral formula fields of `WeilTied`.  `StandardLattice` is mostly a catalogue of
proposition interfaces plus wiring theorems; it does not prove its mass-volume, discrete-series,
level-index, or family estimates.  `InvolutionInvariants` constructs the unitary subgroup and Haar
measure and proves that right invariance implies inversion invariance, but `Unimodular` itself is a
proposition definition.  These items are therefore not counted as unconditional analytic results.

These thirty-one files add 5,848 nonempty lines.  The authoritative manifest validates at 1,164
unique files / 130,882 nonempty lines, with no missing paths, duplicate paths, UTF-8 failures,
line-count or SHA mismatches, or recorded source-risk hits.  Their direct imports expose fifty-nine
unregistered files.  The next frontier includes the implementations behind the two statement-only
S-unit wrappers, Fock Gram proof suppliers, Frobenius host-field foundations, local-ring data,
standard-lattice dependencies, and tame-inertia group theory.

This still does not close `sw`.  Recursive supplier closure, whole-chain assumption/interface
review, and a full Lean build remain pending.  Schanuel extraction and Schanuel itself remain behind
those gates.

### S-unit and local-norm implementation descent (2026-11-24)

The S-unit/local-norm subbranch was followed through ten first-level implementations, thirteen
eight-line statement forwarders, and ten forwarded implementations.  The two principal bounds are
genuine proofs: `first_inequality_sUnits` combines a quadratic extension, S-unit Hilbert 90,
square-class index identities, and finite/infinite-place counts; `two_pow_le_index_locNorm` builds
independent local-norm cosets using local nonnorms and simultaneous finite/real approximation.

The lower implementations also genuinely prove simultaneous approximation modulo local squares,
existence of a local nonnorm from nonsquare normal forms, preservation of S-units under extension
and conjugation, and S-unit Hilbert 90 after correcting exterior valuations by a global unit.
The thirteen `Statement` files add no mathematical content: each only forwards a named theorem to
its implementation.  The short involution index formula remains a wiring result whose two lower
index identities still require recursive review.

This descent adds thirty-three files / 1,765 nonempty lines.  The authoritative manifest validates
at 1,197 unique files / 132,647 nonempty lines, with no missing paths, duplicate paths, UTF-8
failures, line-count or SHA mismatches, or recorded source-risk hits.  Fifteen new direct imports
remain below this subbranch: eleven statement forwarders and four substantive suppliers covering
weak approximation, local nonsquare normal forms, even-order units, and prescribed unit valuations.

This is progress inside the `sw` branch, not closure of it.  The remaining recursive frontier,
whole-chain assumption/interface review, and a full Lean build are still pending; Schanuel work
has not started.

### S-unit/local-norm recursive supplier closure (2026-11-24)

The remaining S-unit/local-norm suppliers were recursively audited through four more layers:
eleven statement bridges plus weak approximation and local defect normal forms; thirteen group,
S-unit, and local-square implementations; six defect/high-unit suppliers; and the final three
higher-unit index implementations.  The statement files are forwarding wrappers only.  Their
targets, however, contain genuine proofs.

The closed chain now includes simultaneous finite/real weak approximation, construction and rank
of S-units, quadratic Galois and embedding extension, local nonsquare normal forms, defect
descent, higher-unit square containment, residue-representative bounds, and the involution index
identities used by the first S-unit inequality.  No unregistered direct import remains below this
targeted S-unit/local-norm chain.

This closure adds thirty-seven files / 1,890 nonempty lines after the previous checkpoint.  The
authoritative manifest validates at 1,234 unique files / 134,537 nonempty lines, with no missing
paths, duplicate paths, UTF-8 failures, line-count or SHA mismatches, or recorded source-risk hits.
Across all already registered files in the broader `AdelicLatticeProofs` directory, eight shared
dependencies still remain; they belong to lattice, wave-independence, Hermitian-standard-lattice,
and global projective-lattice branches rather than the now-closed S-unit descent.

This closes one recursive subbranch, not `sw` or the RH chain.  Frobenius/host, Fock/graded-Weyl,
Satake/Iwasawa, the eight shared adelic-lattice dependencies, whole-chain review, and a full Lean
build remain pending.  Schanuel extraction has not started.

### Fock/Gram actual-use boundary and consumer descent (2026-11-24)

The Fock/Gram descent distinguishes imported interfaces from constants actually used by the RH
consumer path.  `CovolGram`, Fock conjugate symmetry and sesquilinearity, Hermitian tensor Gram
identities, `SubIndexNorm`, and the conditional construction `hermDual_of` contain genuine proofs.
In contrast, `DetSymPow.lean` only defines substitution helpers, `FockPerm.lean` stops at helper
lemmas, and the `Statement*` files only define propositions.  Despite its name,
`SymGramPosSemidef.lean` proves neither `SymGramPosSemidef` nor `SymGramPosDef`; it exports only
`fockHerm`, `subIndexNorm`, and `hermDual`.

The two inspected RH consumers use only `hermDual`.  They obtain unimodularity of frame and
standard lattices from the Gram determinant being a unit; the unused symmetric-power,
permanent, and positivity imports provide no hidden theorem.  The consumer descent also exposes
an assumption boundary: `DiscreteSeriesHermitianUnique.lean` packages roughly sixty published
automorphic, trace-formula, theta, and representation-theoretic inputs as fields of
`Hypotheses₂`, rather than proving them there.  `WeilTensorModels`, `ThetaIntegralsAgree`,
`DictAt`, and `NormSmall` are predominantly model or proposition interfaces, while the cusp-lift,
Heisenberg-combination, support-splitting, and frame-coordinate files contain substantive proofs.

This batch adds twenty-six unique files / 2,160 nonempty lines.  The authoritative manifest
validates at 1,260 unique files / 136,697 nonempty lines, with no missing paths, duplicate paths,
line-count or SHA mismatches, or recorded source-risk hits.  The broad direct-import frontier of
the consumer batch contains eighty-eight unregistered files / 18,778 physical lines, including
sixty-one `PublishedTheorems` wrappers.  Those imports are not all proof-term dependencies of the
Fock result and remain subject to call-sensitive review.

The effective Hermitian-dual slice of the Fock branch is source-closed, but the broader graded
Weyl/automorphic import surface is not.  Under the revised research policy, further RH descent is
prioritized by its ability to supply the explicit height, determinant, multiplicity, or
local-to-global interfaces listed in `SCHANUEL-TOOLCHAIN-READINESS.md`, rather than by raw import
closure alone.

### Targeted product-formula and Moriwaki transfer audit (2026-11-24)

Nine files were audited specifically against the depth-one EAJLB certificate-propagation gap.
The function-field and arithmetic-curve files contain genuine place construction and product-
formula proofs.  `PGridSeparation.lean` genuinely obtains lower evaluations on a finite root-of-
unity grid, and the Moriwaki files genuinely assemble several conditional height, packing, and
nefness interfaces.

None of these results is anchored to the prescribed complex Khovanskii solution.  The root-grid
argument selects favourable algebraic/geometric points; the arithmetic-curve formula applies to
finite algebraic data; and the Moriwaki conclusion retains unproved leaf assumptions.  They do
not turn small jets at `(log 2, log 3)` or a general fixed exponential-algebraic point into a
nonzero product-formula object.  `RH-HEIGHT-TO-EAJLB-AUDIT.md` records the exact boundary and the
minimal missing interface `AnchoredCertificatePropagation(K)`.

This targeted batch adds nine unique files / 741 nonempty lines.  The authoritative manifest
validates at 1,269 unique files / 137,438 nonempty lines, with 1,269 well-formed manifest rows and
no duplicate registered path.  The result sharpens rather than closes the Schanuel readiness
gate: RH height infrastructure can support the place-by-place budget after an anchored global
object is constructed, but it does not construct that object.


### Schanuel extraction target corrected after Roy source audit (2026-11-24)

A direct rereading of Roy's 2001 criterion invalidates the previously proposed universal
`D1-EAJLB` jet lower bound.  Waldschmidt's auxiliary-function theorem constructs nonzero Roy-box
polynomials with `exp(-N^u)` grid jets for every genuine exponential tuple, including
`(log 2, log 3; 2, 3)`.  Roy's conjectural direction is that the existence of this small
sequence implies the required transcendence-degree lower bound; it does not deny the sequence.
`EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md` records the correction, and the old specification is
marked rejected.

The corrected target `D1-EAAC` treats the Roy-small family as input and must combine it with the
Khovanskii certificate and the algebraic locus forced by an assumed low transcendence degree to
produce a different nonzero arithmetic object.  For the two-logarithm pressure test,
`LOW-TRDEG-RESULTANT-OBJECT.md` gives the first valid candidate: under an irreducible relation
`G(log 2,log 3)=0`, it forms `Res_V(G(U,V), P(mU+V,3*2^m))`.  Hermite--Lindemann proves
nonvanishing, and one resultant factor retains the Roy-small upper bound.  The available
single-logarithm lower bound still costs approximately `N^3.6`, so no contradiction
has yet been obtained.

Three auxiliary boundaries/tools were also isolated: shrinking archimedean mass loses the Roy
scale; ordinary polynomial resultants cannot anchor the positive-dimensional certificate variety;
and the logarithmic-axis jet matrix is a positive doubly confluent exponential determinant with
an explicit factorial/Vandermonde lower bound.  The active gate is now a simultaneous lower bound
for the structured low-transcendence resultant family, with quotient-slope tools used only if they
preserve a genuine extra factor from the assumed algebraic locus.  No additional Lean source file
was registered in this correction, so the manifest remains 1,269 unique files / 137,438 nonempty
lines.

### Finite-rank selector and derivation-Hankel extraction (2026-11-24)

The corrected Schanuel interface has been pressure-tested beyond the individual resultant.  A
fixed-degree companion-matrix selector has selected-branch rank one: every monomial of
`det(H+sum_i T_iM_(q_i))` contains only one selector-small or Roy-small factor.  Direct sums,
tensor powers, and jet prolongations repeat the same Pade normalization cost.  Likewise, many
curve resultants remain small under only the single functional `A -> A(log 2)`; Taylor translation
shows that the uncontrolled complementary columns restore the forbidden degree-height product.

A focused 443-line RH source audit found analytic trace-class factorization, finite nuclear-norm
bounds, tensor trace products, and the previously audited finite HN slope library, but no Fredholm
determinant with integral exterior coefficients or compressed common denominators.  The positive
new tool is an exact Hankel factorization for `(D^kP)(z,w)`: its full determinant is independent of
`z` and is a nonzero integer at nonzero integer `w`.  It forces Roy-small polynomials to have
derivation rank above half the controlled jet length, while also proving that the raw rank cannot
drop merely from `G(log 2,log 3)=0`.  A closing construction must introduce a genuinely coupled
second operator or mapping cone.  No Lean source registration changed; the manifest remains 1,269
unique files / 137,438 nonempty lines.
