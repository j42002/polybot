"""QL-0002 (confirmatory, DRAFT): refuses to run until the preregistration is approved and frozen.

Method = lab/quant/prereg/QL-0002_DRAFT.md §5. Uses QL-0001 v3's scoring functions unchanged.
To run after approval (not before): set PREREG to the approved file, FREEZE_TS to 00:00 UTC of the day after the
approval time stated in it, and record the approved file's sha256 in PREREG_SHA256 — all in a reviewed commit.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE), HERE]

EXP_ID = "QL-0002"
PREREG = ""            # lab/quant/prereg/QL-0002.md once approved
PREREG_SHA256 = ""
FREEZE_TS = None       # UTC seconds; rounds before this are never used
MIN_DAYS, MIN_ROUNDS_PER_DAY = 30, 100
ALPHA, FLIPS, SEED = 0.05, 200_000, 20261203


class NotApproved(PermissionError):
    pass


def guard():
    from research import registry
    if not PREREG or FREEZE_TS is None:
        raise NotApproved("QL-0002 is a DRAFT: no approved preregistration and no freeze date")
    f = registry.prereg_failures(PREREG, PREREG_SHA256, FREEZE_TS)
    if f:
        raise NotApproved(f"preregistration not valid: {f}")


def run(out_dir=None):
    guard()
    raise NotImplementedError("analysis is enabled only in the reviewed commit that records the approval")


if __name__ == "__main__":
    run()
