"""論文の図を data/*.csv, data/summary.json だけから作る。使い方: uv run --with matplotlib==3.10.* --with numpy python scripts/make_figures.py (2027_deim/ で)"""
import csv, json, os
from collections import defaultdict
import numpy as np
import matplotlib as mpl
mpl.use("pdf")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in ("HaranoAjiGothic-Regular.otf", "HaranoAjiGothic-Medium.otf"):
    p = os.path.expanduser("~/.TinyTeX/texmf-dist/fonts/opentype/public/haranoaji/" + f)
    fm.fontManager.addfont(p)
mpl.rcParams.update({"font.family": "Harano Aji Gothic", "font.size": 7, "axes.linewidth": .5, "axes.edgecolor": "#8a8a8a", "axes.labelcolor": "#191919",
    "xtick.color": "#555", "ytick.color": "#555", "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e8e8e8", "grid.linewidth": .5,
    "axes.axisbelow": True, "pdf.fonttype": 42, "legend.frameon": False, "axes.unicode_minus": False, "xtick.major.width": .5, "ytick.major.width": .5, "axes.titlesize": 7.5, "axes.titlelocation": "left"})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
S = json.load(open(H + "/data/summary.json"))
W = 3.35  # 1 段の幅 (inch)

ser = defaultdict(lambda: defaultdict(list))
for r in csv.DictReader(open(H + "/data/fig_call0.csv")):
    ser[r["cond"]][int(r["lineage"])].append((int(r["step"]), float(r["call0"]) if r["call0"] not in ("", "nan") else np.nan))
print({k: (len(v), max(x[-1][0] for x in v.values())) for k, v in ser.items()})

def curve(ax, cond, color, ls="-", off=0, n=10):
    """細線 = 系統 (移動平均 10 点), 太線 = 全系統がそろう範囲の平均"""
    L = [np.array(v) for v in ser[cond].values()]
    k = np.ones(n) / n
    sm = []
    for a in L:
        a = a[np.isfinite(a[:, 1])]
        y = np.convolve(a[:, 1], k, "valid"); x = np.convolve(a[:, 0], k, "valid")
        ax.plot((x + off) / 1e4, y, color=color, lw=.5, alpha=.35, ls=ls)
        sm.append((x, y))
    m = min(len(x) for x, _ in sm)
    x = sm[0][0][:m]
    ax.plot((x + off) / 1e4, np.mean([y[:m] for _, y in sm], 0), color=color, lw=1.8, ls=ls, solid_capstyle="round")
    return (x[-1] + off) / 1e4, np.mean([y[m - 1] for _, y in sm])

def save(fig, name):
    fig.savefig(f"{H}/image/{name}.pdf"); plt.close(fig)

# 図: 分け前の規則 × 可聴性
fig, ax = plt.subplots(1, 2, figsize=(W, 1.75), sharey=True, layout="constrained")
for a, (h, d), t in zip(ax, (("each_hear_100k", "each_deaf_100k"), ("split_hear_60k", "split_deaf")), ("(a) 各自が得る (each)", "(b) 頭割り (split)")):
    curve(a, d, ORANGE, "--"); curve(a, h, BLUE)
    a.set_title(t); a.set_xlabel("経過 (万 step)"); a.axhline(0, color="#8a8a8a", lw=.5)
ax[0].set_ylabel("呼び声の指標")
ax[0].set_xlim(0, 10); ax[1].set_xlim(0, 10); ax[0].set_ylim(-.2, .6); [q.set_xticks([0, 5, 10]) for q in ax]
ax[1].plot([], [], color=BLUE, lw=1.8, label="聞こえる"); ax[1].plot([], [], color=ORANGE, lw=1.8, ls="--", label="聞こえない")
ax[1].legend(loc="upper left", handlelength=2.2)
save(fig, "fig_share")

# 図: E102 → E104 と E103
fig, ax = plt.subplots(1, 2, figsize=(W, 1.9), gridspec_kw={"width_ratios": [1.5, 1]}, layout="constrained")
curve(ax[0], "E103_deaf", ORANGE, "--"); curve(ax[0], "E102", BLUE); curve(ax[0], "E104", BLUE, off=100000)
ax[0].axvline(10, color="#666", lw=.8, ls=":"); ax[0].axhline(0, color="#8a8a8a", lw=.5)
ax[0].set_xlim(0, 20); ax[0].set_ylim(-.08, .62); ax[0].set_xlabel("経過 (万 step)"); ax[0].set_ylabel("呼び声の指標"); ax[0].set_title("(a) 集団の指標")
ax[0].text(5, .56, "E102", ha="center"); ax[0].text(15, .56, "E104", ha="center"); ax[0].text(10.4, .03, "E103 (聞こえない)", ha="left", fontsize=6)
for i, (c, col, m) in enumerate((("E103", ORANGE, "s"), ("E102", BLUE, "o"), ("E104", BLUE, "o"))):
    v = np.array(S["probe"][c]["caller_frac"]["values"])
    ax[1].scatter(i + np.linspace(-.18, .18, len(v)), np.sort(v), s=16, color=col, marker=m, edgecolor="white", linewidth=.5, zorder=3)
    ax[1].plot([i - .3, i + .3], [v.mean()] * 2, color="#191919", lw=1.2, zorder=4)
ax[1].axhline(.25, color="#666", lw=.8, ls=(0, (6, 4)))
ax[1].set_xticks(range(3), ["E103", "E102", "E104"]); ax[1].set_xlim(-.5, 2.5); ax[1].set_ylim(0, 1); ax[1].set_ylabel("呼ぶ個体の割合"); ax[1].set_title("(b) 個体の試験")
save(fig, "fig_emergence")

# 図: 介入
iv = defaultdict(lambda: defaultdict(list))
for r in csv.DictReader(open(H + "/data/fig_intervention.csv")):
    iv[r["kind"]][int(r["lineage"])].append([float(r[k]) for k in ("step", "pop_ko", "pop_ctrl", "group_ko", "group_ctrl")])
print({k: len(v) for k, v in iv.items()})
K = [k for k in iv if k.startswith("shuf")][0]
fig, ax = plt.subplots(1, 2, figsize=(W, 1.85), gridspec_kw={"width_ratios": [1.35, 1]}, layout="constrained")
A = np.array([np.array(v) for v in iv[K].values()])
for j, col, ls, nm in ((2, BLUE, "-", "対照"), (1, AQUA, "--", "シャッフル")):
    for a in A: ax[0].plot(a[:, 0], a[:, j], color=col, lw=.5, alpha=.4, ls=ls)
    ax[0].plot(A[0, :, 0], A[:, :, j].mean(0), color=col, lw=1.8, ls=ls, label=nm)
ax[0].set_ylim(0, 3100); ax[0].set_xlim(0, 5000); ax[0].set_xlabel("介入後の step"); ax[0].set_ylabel("人口"); ax[0].legend(loc="lower left", handlelength=2.2); ax[0].set_title("(a) シャッフル (E104)")
ax[0].set_yticks([0, 1000, 2000, 3000], ["0", "1,000", "2,000", "3,000"])
for x0, c in ((0, "E102"), (2.6, "E104")):
    s = S["steps"][c]
    for u, v in zip(s["ctrl_metric"]["values"], s["ko_metric"]["values"]):
        ax[1].plot([x0, x0 + 1], [u, v], color="#b5b5b5", lw=.7, zorder=2)
        ax[1].scatter([x0], [u], s=14, color=BLUE, edgecolor="white", linewidth=.5, zorder=3); ax[1].scatter([x0 + 1], [v], s=14, marker="D", color=AQUA, edgecolor="white", linewidth=.5, zorder=3)
ax[1].set_xticks([0, 1, 2.45, 3.75], ["対照", "消音\nE102", "対照", "シャッフル\nE104"], fontsize=5); ax[1].tick_params(axis="x", length=0); ax[1].set_xlim(-.4, 4.2); ax[1].set_ylim(.35, .75); ax[1].set_ylabel("同時攻撃の割合"); ax[1].set_title("(b) 協調")
save(fig, "fig_intervention")
