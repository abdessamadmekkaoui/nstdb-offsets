"""Step 2b: rebuild the 12 published records with the OFFICIAL nst program and compare them byte for byte.

    python s02b_nst_official.py --nst /path/to/nst

nst is a C program of the WFDB Software Package (paper: version 10.7.0, commit de6b1d3, https://github.com/bemoody/wfdb);
it is not included here. Install the package, or compile app/nst.c and app/sigamp.c with the files of lib/, and give the
path of nst. nst calls sigamp, which must be in the same folder or on the PATH. On Windows, nst fails because it deletes
a temporary file that is still open: use Linux, macOS or WSL, or open files with FILE_SHARE_DELETE.

The commands are those of the original script of 3 August 1992, distributed with the NSTDB as `nstdbgen-` (with a
trailing hyphen; the file `nstdbgen` next to it is a revised version of 2002). Each command runs in a temporary folder
that holds copies of MIT-BIH 118 and 119 and of the em record. Output: results/02b_nst_official_run.md.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

import common as C

# (record, options) in the order of nstdbgen-
COMMANDS = [(f"{r}e{lv}", ["-i", r, "em", "-o", f"{r}e{lv}", "-s", s] + (["-F", "212"] if f212 else []))
            for r in ("118", "119")
            for lv, s, f212 in (("24", "24", 1), ("18", "18", 1), ("12", "12", 1), ("06", "6", 1), ("00", "0", 0),
                                ("_6", "-6", 0))]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def header_lines(path):
    return [l.rstrip() for l in open(path).read().splitlines() if l.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nst", required=True, help="path of the compiled nst program")
    nst = os.path.abspath(ap.parse_args().nst)
    out = ["# Step 2b: the official nst program and the 12 published records", "",
           "| record | .dat identical | .hea same text | gain ch. 0 | gain ch. 1 | SHA-256 of the rebuilt .dat |",
           "|---|---|---|---|---|---|"]
    ok = 0
    with tempfile.TemporaryDirectory() as tmp:
        for src in ([os.path.join(C.MITDB, f"{r}.{e}") for r in ("118", "119") for e in ("hea", "dat", "atr")]
                    + [os.path.join(C.NSTDB, f"em.{e}") for e in ("hea", "dat")]):
            shutil.copy(src, tmp)
        env = dict(os.environ, WFDB=".", PATH=os.path.dirname(nst) + os.pathsep + os.environ.get("PATH", ""))
        for rec, opts in COMMANDS:
            p = subprocess.run([nst] + opts, cwd=tmp, env=env, capture_output=True, text=True, timeout=300,
                               stdin=subprocess.DEVNULL)
            dat, hea = os.path.join(tmp, rec + ".dat"), os.path.join(tmp, rec + ".hea")
            if not os.path.exists(dat):
                raise SystemExit(f"nst did not write {rec}.dat\n{p.stdout}\n{p.stderr}")
            g = re.findall(r"\+\s*([-\d.eE]+)\s*\*\s*\[rec em", p.stdout + p.stderr)
            same = sha(dat) == sha(C.nstdb(rec + ".dat"))
            hsame = os.path.exists(hea) and header_lines(hea) == header_lines(C.nstdb(rec + ".hea"))
            ok += same
            out.append(f"| {rec} | {'yes' if same else 'NO'} | {'yes' if hsame else 'NO'} | "
                       f"{g[0] if g else '?'} | {g[1] if len(g) > 1 else '?'} | {sha(dat)} |")
            print(out[-1])
    out += ["", f"{ok} of 12 signal files are byte-identical to the published ones (both channels)."]
    os.makedirs(C.RESULTS, exist_ok=True)
    open(os.path.join(C.RESULTS, "02b_nst_official_run.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(out[-1])


if __name__ == "__main__":
    main()
