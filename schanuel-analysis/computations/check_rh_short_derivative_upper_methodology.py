from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REPORT = HERE.parent / "RH-SHORT-DERIVATIVE-UPPER-METHODOLOGY.md"
SOURCE = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh\src")


def source_modules() -> set[str]:
    modules: set[str] = set()
    for root in (SOURCE / "New" / "Derivatives", SOURCE / "New" / "UpperBound"):
        for path in root.rglob("*.lean"):
            modules.add(path.relative_to(SOURCE).with_suffix("").as_posix())
    return modules


def report_modules(text: str) -> set[str]:
    return set(re.findall(r"^New/(?:Derivatives|UpperBound)/[^\s`]+$", text, re.MULTILINE))


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    actual = source_modules()
    covered = report_modules(text)
    assert len(actual) == 78, f"source inventory changed: {len(actual)}"
    assert covered == actual, (
        f"coverage mismatch; missing={sorted(actual-covered)}, extra={sorted(covered-actual)}"
    )

    required = [
        "jet / divisibility multiplicity",
        "representation multiplicity",
        "gain(p) = m",
        "seesaw_identity",
        "exists_err_gaugeLe_compositeLift",
        "exists_rpow_neg_localPrimeSumTotal_le_norm_coeff",
        "elementary_divisors",
        "关系编码缺口",
        "实际非消失缺口",
        "终端消费者缺口",
    ]
    for phrase in required:
        assert phrase in text, f"missing semantic guard: {phrase}"

    print(f"PASS: {len(actual)} modules covered; multiplicity and Schanuel-gap guards present")


if __name__ == "__main__":
    main()
