#!/usr/bin/env python3
"""Reproduce all generated IlliniSky figures, LaTeX macros, and summary stats."""
import argparse
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "build")
    args = parser.parse_args()

    out_dir = args.out_dir.resolve()
    fig_dir = out_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    cmds = [
        [sys.executable, str(REPO_ROOT / "scripts" / "build_dec11_21prs.py"), "--out-dir", str(out_dir)],
        [sys.executable, str(REPO_ROOT / "scripts" / "make_fig1_top_panel.py"), "--out-dir", str(fig_dir)],
        [sys.executable, str(REPO_ROOT / "scripts" / "make_fig4_four_cutouts.py"), "--out-dir", str(fig_dir)],
        [sys.executable, str(REPO_ROOT / "scripts" / "make_fig5_pfac.py"), "--out-dir", str(fig_dir)],
    ]
    for cmd in cmds:
        print("+ " + " ".join(cmd))
        subprocess.run(cmd, check=True)
    print(f"Done. Outputs written under {out_dir}")


if __name__ == "__main__":
    main()
