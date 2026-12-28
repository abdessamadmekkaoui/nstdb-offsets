"""Figures 1-3 of the paper (vector PDF, and PNG), from the data (fig. 1) and from the results of steps 3 and 5.
Colours: red = nst-made noise (offsets), blue = the same noise without offsets, grey = continuous noise or added
noise, black = value reported by the published study.   Output: figures/p5_fig1_offsets, p5_fig2_inflation, p5_fig3_repro
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import common as C  # noqa: E402

RES = C.RESULTS

RED, BLUE, GREY, GREY_LT, DARK = "#C0392B", "#1F5FA8", "#9A9A9A", "#D9D9D9", "#2B2B2B"
FS, FS_S, FS_T = 8.5, 8.0, 9.0
W = 6.02
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "STIXGeneral"], "mathtext.fontset": "stix",
    "font.size": FS, "axes.labelsize": FS, "xtick.labelsize": FS_S, "ytick.labelsize": FS_S,
    "legend.fontsize": FS_S, "axes.titlesize": FS_T, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
    "savefig.dpi": 300,
})


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(C.FIGURES, f"{name}.{ext}"))
    plt.close(fig)
    print("written", name)


# ------------------------------------------------------------------ Fig. 1  mechanism
def fig1():
    FSR, N, SEG, T0 = C.FS, C.N, C.SEG, C.T0
    em = C.channel0(C.nstdb("em")).astype(float)
    m = C.channel0(C.mitdb("118")) - 1024
    e = C.channel0(C.nstdb("118e06")).astype(float)
    n = (e - m) / 200.0
    dc = np.zeros(N)
    for a in range(T0, N, SEG):
        s = slice(a, min(N, a + SEG))
        dc[s] = np.linalg.lstsq(np.c_[em[s] / 200.0, np.ones(s.stop - a)], n[s], rcond=None)[0][1]
    t = np.arange(N) / FSR / 60
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 2.45), gridspec_kw={"width_ratios": [1.75, 1]},
                                 layout="constrained")
    for k, a in enumerate(range(T0, N, SEG)):
        if k % 2 == 0:
            a1.axvspan(a / FSR / 60, min(N, a + SEG) / FSR / 60, color="#EEEEEE", lw=0, zorder=0)
    a1.plot(t[::4], n[::4], lw=0.3, color=GREY, label="added noise (record − clean ECG)")
    a1.plot(t, dc, lw=1.6, color=RED, label="constant offset of each 2-min segment")
    a1.axhline(0, color=DARK, lw=0.5)
    a1.set(xlabel="time (min)", ylabel="amplitude (mV)", xlim=(0, 30.2), ylim=(-6, 10.5))
    a1.legend(frameon=False, loc="upper left", ncol=1, handlelength=1.6)
    a1.set_title("(a) record 118e06: noise on (shaded) and off every 2 min", loc="left")
    sw = T0 + SEG
    z = slice(sw - 3 * FSR, sw + 3 * FSR)
    tz = (np.arange(N)[z] - sw) / FSR
    a2.plot(tz, n[z], lw=0.6, color=GREY)
    a2.plot(tz, dc[z], lw=1.6, color=RED)
    a2.axvline(0, color=DARK, lw=0.6, ls=":")
    a2.axhline(0, color=DARK, lw=0.5)
    a2.annotate("noise stops,\noffset stays for 2 min", xy=(1.6, dc[sw + int(1.6 * FSR)]), xytext=(0.3, 2.3),
                fontsize=FS_S, color=RED, arrowprops=dict(arrowstyle="-|>", lw=0.7, color=RED, mutation_scale=7))
    a2.set_xlabel("time from the 7:00 switch (s)")
    a2.set_title("(b) zoom on the 7:00 switch", loc="left")
    save(fig, "p5_fig1_offsets")


# ------------------------------------------------------------------ Fig. 2  inflation
METH = [("KA", "Kaiser\nBPF"), ("HP", "0.5 Hz\nIIR HP"), ("MED", "Median\nbaseline"), ("DWT", "db4\nwavelet")]   # names of table 1


def fig2(level="12"):
    rows = list(csv.DictReader(open(os.path.join(RES, "03_inflation.csv"))))
    fig, axes = plt.subplots(1, 3, figsize=(W, 2.55), sharey=True, layout="constrained")
    x = np.arange(len(METH))
    w = 0.26
    for ax, nn in zip(axes, ("em", "ma", "bw")):
        R = [r for r in rows if r["noise"] == nn and r["level"] == level]
        mean = {v: [np.mean([float(r[f"{v}:{m}"]) for r in R]) for m, _ in METH] for v in ("nst", "gated", "cont")}
        ax.bar(x - w, mean["nst"], w, color=RED, label="nst-made (with offsets)")
        ax.bar(x, mean["gated"], w, color=BLUE, label="gated (without offsets)")
        ax.bar(x + w, mean["cont"], w, color=GREY_LT, label="continuous")
        infl = mean["nst"][0] - mean["gated"][0]
        ax.text(-1.5 * w, mean["nst"][0] + 0.6, f"+{infl:.1f} dB", fontsize=FS_S, color=RED, fontweight="bold",
                ha="left", va="bottom")
        ax.axhline(0, color=DARK, lw=0.5)
        ax.set_xticks(x)
        ax.set_xticklabels([l for _, l in METH], fontsize=FS_S, linespacing=1.0)
        ax.tick_params(axis="x", length=0)
        sh = np.mean([float(r["offset_share_var"]) for r in R])
        ax.set_title(f"{nn} noise ($r$ = {100 * sh:.0f}%)", fontsize=FS)
        ax.set_xlim(-0.55, len(METH) - 0.45)
    axes[0].set_ylabel("SNR improvement (dB)")
    axes[0].set_ylim(-1, 34)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="outside upper center", ncol=3, frameon=False, handlelength=1.2)
    save(fig, "p5_fig2_inflation")


# ------------------------------------------------------------------ Fig. 3  published study re-run
def fig3():
    rows = []
    for line in open(os.path.join(RES, "05_sensors2026_reproduction.md"), encoding="utf-8"):
        p = [x.strip() for x in line.split("|")]
        if len(p) > 7 and p[1][:3] in ("118", "119"):
            f = lambda s: float(s.replace("+", ""))  # noqa: E731
            rows.append(dict(rec=p[1], rep=f(p[5]), pre=f(p[6].split("/")[0]), nooff=f(p[7].split("/")[0])))
    pos = np.r_[np.arange(6), np.arange(6) + 7]
    w = 0.27
    fig, ax = plt.subplots(figsize=(W, 2.5), layout="constrained")
    ax.bar(pos - w, [r["rep"] for r in rows], w, color=DARK, label="reported (SWT denoiser, best setting)")
    ax.bar(pos, [r["pre"] for r in rows], w, color=RED, label="their 0.5 Hz pre-filter alone")
    ax.bar(pos + w, [r["nooff"] for r in rows], w, color=BLUE, label="pre-filter alone, offsets removed")
    ax.axhline(0, color=DARK, lw=0.5)
    ax.set_xticks(pos)
    ax.set_xticklabels([str(int(r["rec"][4:].replace("_", "-"))).replace("-", "−") for r in rows])
    ax.tick_params(axis="x", length=0)
    for x0, rec in ((2.5, "record 118e"), (9.5, "record 119e")):
        ax.text(x0, 9.8, rec, ha="center", va="top", fontsize=FS, fontweight="bold")
    ax.set_xlabel("labelled noise level of the published record (dB)")
    ax.set_ylabel("SNR change (dB)")
    ax.set_ylim(-10, 10); ax.set_yticks([-10, -5, 0, 5, 10])
    ax.legend(loc="lower right", frameon=False, ncol=1, handlelength=1.2)
    save(fig, "p5_fig3_repro")


if __name__ == "__main__":
    os.makedirs(C.FIGURES, exist_ok=True)
    fig1()
    fig2()
    fig3()
