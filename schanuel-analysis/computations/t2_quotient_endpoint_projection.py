"""Project the actual T2 top and bottom boundaries to the fixed mode quotient."""

from __future__ import annotations

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_bottom_plucker_content import induced_covectors
from t2_invariant_quotient_section import construct_section
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


def main() -> None:
    e, quotient, _, section, _, _ = construct_section()
    t = sp.symbols("t", positive=True, integer=True)
    symbolic_bottom_gauge = diagonal_powers(t, UPPER_COL_J)
    symbolic_bottom_on_quotient = (
        induced_covectors(t)
        * symbolic_bottom_gauge.inv()
        * section.subs(e, 4)
    ).applyfunc(sp.factor)
    assert symbolic_bottom_on_quotient == sp.zeros(2, 2)
    results = []
    # B=4 has an exceptional eight-column bottom mode and no ordinary
    # ten-dimensional quotient chart there.
    for B in range(5, 13):
        data = boundary_data(B)

        # The top state is the incoming mode 2B-2 at the first regular color 2.
        top_gauge = diagonal_powers(sp.Integer(2), UPPER_COL_J)
        top_projection = sp.simplify(quotient * top_gauge * data["top"])

        defect_color = data["defect_color"]
        defect_gauge = diagonal_powers(sp.Integer(defect_color), UPPER_COL_J)
        pre_defect = data["pre_defect"]
        post_defect = data["post_defect"]
        pre_projection = sp.simplify(
            quotient[:, : pre_defect.rows]
            * defect_gauge[: pre_defect.rows, : pre_defect.rows]
            * pre_defect
        )
        post_projection = sp.simplify(
            quotient[:, : post_defect.rows]
            * defect_gauge[: post_defect.rows, : post_defect.rows]
            * post_defect
        )
        recovered_post_defect = data["recovered_post_defect"]
        recovered_projection = None
        if recovered_post_defect is not None:
            recovery_color = data["recovered_color"]
            recovery_gauge = diagonal_powers(
                sp.Integer(recovery_color), UPPER_COL_J
            )
            recovered_projection = sp.simplify(
                quotient * recovery_gauge * recovered_post_defect
            )

        # Bottom covectors act on raw mode-4 coefficients at color B-1.
        bottom_gauge = diagonal_powers(sp.Integer(B - 1), UPPER_COL_J)
        bottom_section = section.subs(e, 4)
        bottom_on_quotient = sp.simplify(
            data["bottom_covectors"] * bottom_gauge.inv() * bottom_section
        )

        results.append(
            {
                "B": B,
                "top_quotient_rank": top_projection.rank(),
                "top_quotient_zero": top_projection == sp.zeros(*top_projection.shape),
                "top_quotient_rref": top_projection.rref()[0],
                "defect_color": defect_color,
                "pre_defect_quotient_rank": pre_projection.rank(),
                "post_defect_quotient_rank": post_projection.rank(),
                "post_defect_quotient_det": sp.factor(post_projection.det()),
                "recovered_quotient_rank": (
                    None if recovered_projection is None
                    else recovered_projection.rank()
                ),
                "recovered_quotient_det": (
                    None if recovered_projection is None
                    else sp.factor(recovered_projection.det())
                ),
                "bottom_quotient_rank": bottom_on_quotient.rank(),
                "bottom_quotient_zero": bottom_on_quotient
                == sp.zeros(*bottom_on_quotient.shape),
                "bottom_quotient_det": sp.factor(bottom_on_quotient.det()),
            }
        )
    print(
        {
            "all_B_bottom_annihilates_invariant_quotient": True,
            "samples": results,
        }
    )


if __name__ == "__main__":
    main()
