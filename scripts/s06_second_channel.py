"""Step 6 - the inflation of step 3 on the SECOND channel of the 48 MIT-BIH records (noise channel 1, as nst does).

Same methods, noise model, levels and scoring window as step 3; only the channel changes. Two versions of the noise are
scored (nst-made and gated): the inflation is their difference.
    python s06_second_channel.py [nproc]       (results cached per record in results/06_per_record/)
Output: results/06_second_channel.csv, results/06_second_channel.md
"""
import csv
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

import common as C
import s03_inflation_48_records as S3

CACHE = os.path.join(C.RESULTS, "06_per_record")
CH, EV = 1, S3.EV


def worker(rec):
    out = os.path.join(CACHE, rec + ".json")
    if os.path.exists(out):
        return rec, "cached"
    import wfdb
    s = C.parse_header(C.mitdb(rec))["sigs"][CH]
    y = C.clean_reference((C.decode(C.mitdb(rec))[:C.N, CH] - s["baseline"]) / s["gain"])
    ann = wfdb.rdann(C.mitdb(rec), "atr")
    A = C.qrs_amplitude(y, ann.sample, ann.symbol)
    rows = []
    for nn in S3.NOISES:
        v = C.decode(C.nstdb(nn))[:C.N, CH] / 200.0
        vz = v - v[C.T0:].mean()
        vz[:C.T0] = 0
        pn = C.noise_power(vz)
        for lv in S3.LEVELS:
            nz = C.make_nst_noise(v, np.sqrt(A * A / 8 / (pn * 10 ** (lv / 10))))
            off = nz["nst"] - nz["gated"]
            row = dict(record=rec, noise=nn, level=lv, offset_share_var=float(np.var(off[EV]) / np.var(nz["nst"][EV])))
            for var in ("nst", "gated"):
                for m, val in S3.score(y, y + nz[var]).items():
                    row[f"{var}:{m}"] = val
            rows.append(row)
    os.makedirs(CACHE, exist_ok=True)
    json.dump(rows, open(out + ".tmp", "w"))
    os.replace(out + ".tmp", out)
    return rec, "done"


def table():
    rows = []
    for f in sorted(os.listdir(CACHE)):
        rows += json.load(open(os.path.join(CACHE, f)))
    with open(os.path.join(C.RESULTS, "06_second_channel.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    M = list(C.METHODS)
    L = ["# 6. Inflation on the second channel", "", f"{len({r['record'] for r in rows})} MIT-BIH records, channel 1, noise "
         "channel 1; mean over records (min .. max), dB.", "",
         "| noise | level (dB) | offset share | 10log10(1/(1-share)) | " + " | ".join(M) + " |", "|---|---|---|---|" + "---|" * len(M)]
    for nn in S3.NOISES:
        for lv in S3.LEVELS:
            R = [r for r in rows if r["noise"] == nn and r["level"] == lv]
            sh = np.mean([r["offset_share_var"] for r in R])
            cells = []
            for m in M:
                d = np.array([r[f"nst:{m}"] - r[f"gated:{m}"] for r in R])
                cells.append(f"{d.mean():+.2f} ({d.min():+.2f} .. {d.max():+.2f})")
            L.append(f"| {nn} | {lv} | {sh:.3f} | {-10 * np.log10(1 - sh):.2f} | " + " | ".join(cells) + " |")
    open(os.path.join(C.RESULTS, "06_second_channel.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else os.cpu_count()) as pool:
        for i, (r, st) in enumerate(pool.imap_unordered(worker, C.mitdb_records())):
            print(f"[{i + 1}] {r} {st}", flush=True)
    table()
