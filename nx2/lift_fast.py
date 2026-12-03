"""(LF1, hookshot) The game-code translation speed-ups ported from Longshot (HeyListen triage #1), behind one lift-time switch.

  OOT_LIFT_FAST=1   (lift time, off unless set: the defaults change only after a console run confirms them)
    - registers and flags as C locals (Longshot #1576, nx2/guest_locals.py): A64_LOCAL_REGS (6), A64_LOCAL_FLAGS (1),
      only in the functions play was seen to run (nx2/ran_funcs.txt; A64_LOCAL_FUNCS=all: every function)
    - TBL/EXT, vector loads/moves, DUP and FMUL by element as single vector instructions (#1576, nx2/fastvec.py):
      A64_NO_VBYTES / A64_NO_VMOVES / A64_NO_VFPX_ELEM turn each off (any value)
    - SSE fast paths for the lane-by-lane float forms (#1782, nx2/vecfp.py): A64_VECFP (1, 0, or a list of groups)
    - fast float regions over guest stores and vector moves (#1880, nx2/fastfp.py): A64_FASTFP_STORES, A64_FASTFP_VMOVES
    - NaN/infinite operands and exact-zero multiply-adds kept off the software bodies (#1905, nx2/fpxkeep.py): A64_FPXKEEP
    - a subtraction's V flag as N xor (a < b) (#1871, nx2/cmpflags.py): A64_SUB_V
  Unset (or 0): each of these is set to its off value here unless it is already set, so the lift writes what it wrote
  before the port (each pass's own switch still wins when it is set). The A64_* values and OOT_LIFT_FAST are in build.sh's
  lift key: changing them translates the game again.

Not taken from Longshot: the relink's A64_LOCAL_VREGS with these (an untested pairing: nx2/guest_locals.py keeps every
spliced function in the context then)."""
import os

# (the off value of each pass's switch: what the lift wrote before LF1)
OFF = (
    ("A64_LOCAL_REGS", "0"),
    ("A64_LOCAL_FLAGS", "0"),
    ("A64_NO_VBYTES", "1"),
    ("A64_NO_VMOVES", "1"),
    ("A64_NO_VFPX_ELEM", "1"),
    ("A64_VECFP", "0"),
    ("A64_FASTFP_STORES", "0"),
    ("A64_FASTFP_VMOVES", "0"),
    ("A64_FPXKEEP", "0"),
    ("A64_SUB_V", "0"),
)


def on():
    return os.environ.get("OOT_LIFT_FAST", "").strip().lower() not in ("", "0", "false", "off", "no")


def defaults():
    """Before the passes are imported or installed: with OOT_LIFT_FAST off, each pass's switch at its off value unless set"""
    if not on():
        for name, value in OFF:
            os.environ.setdefault(name, value)


def fastvec_wanted():
    """nx2/fastvec.py installed only when one of its three parts is on: its install also puts its helpers in a64_fpx.h and
    replaces the kit's a64_vfpx_mul32, so with all three off the header stays what it was before LF1"""
    e = os.environ.get
    return not (e("A64_NO_VBYTES") and e("A64_NO_VMOVES") and (e("A64_NO_VFPX") or e("A64_NO_VFPX_ELEM")))


def summary():
    """One line for the lift's log: which passes are on"""
    import a64_lift
    e = os.environ.get
    parts = [
        "locals %s regs%s" % (a64_lift.local_regs(), " + flags" if a64_lift.local_flags() else ""),
        "vbytes %s" % ("off" if e("A64_NO_VBYTES") else "on"),
        "vmoves %s" % ("off" if e("A64_NO_VMOVES") else "on"),
        "vfpx_elem %s" % ("off" if (e("A64_NO_VFPX") or e("A64_NO_VFPX_ELEM")) else "on"),
        "vecfp %s" % e("A64_VECFP", "1"),
        "fastfp stores %s vmoves %s" % (e("A64_FASTFP_STORES", "1"), e("A64_FASTFP_VMOVES", "1")),
        "fpxkeep %s" % e("A64_FPXKEEP", "1"),
        "sub_v %s" % e("A64_SUB_V", "1"),
    ]
    return "lift fast (OOT_LIFT_FAST=%s): %s" % ("1" if on() else "0", ", ".join(parts))
