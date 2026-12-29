"""ProtoSphere の runs/ (読み取り専用) から、論文に載せる数値をすべて再集計する。

使い方: python aggregate.py <ProtoSphere のルート> <出力先ディレクトリ>
出力: summary.json (本文・表の数値) と、図の元データ (CSV)。
既存の要約 (report.md・中間報告) の値は使わず、時系列 (timeseries.npz)・個体の試験 (probe/*.json)・ログから計算する。
"""
from __future__ import annotations

import csv
import glob
import json
import os
import re
import sys

import numpy as np
from scipy import stats

ROOT, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
CAL = f"{ROOT}/runs/calib_3A-2"
S: dict = {}
rng = np.random.default_rng(20261229)


def ts(d):
    z = np.load(f"{d}/timeseries.npz", allow_pickle=False)
    return {k: z[k] for k in z.files}


def win(x, frac=0.1, last=True):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    k = max(1, int(round(len(x) * frac)))
    return float((x[-k:] if last else x[:k]).mean())


def boot(x, f=np.mean, n=10000):
    x = np.asarray(x, float)
    b = f(x[rng.integers(0, len(x), (n, len(x)))], axis=1)
    return [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def desc(x):
    x = np.asarray(x, float)
    return {"values": [float(v) for v in x], "n": len(x), "mean": float(x.mean()), "median": float(np.median(x)),
            "min": float(x.min()), "max": float(x.max()), "ci95_mean": boot(x)}


def wil(x, alt="greater"):
    return float(stats.wilcoxon(x, alternative=alt).pvalue)


def mwu(a, b, alt="greater"):
    r = stats.mannwhitneyu(a, b, alternative=alt)
    return {"U": float(r.statistic), "p": float(r.pvalue), "cliffs_delta": float(2 * r.statistic / (len(a) * len(b)) - 1)}


# ---- 1. カリキュラムの各段 (本番) -------------------------------------------------
STEPS = {"E029": "E029_goal1-check", "E031": "E031_step-1A-1-v13", "E034": "E034_step-1B-1-v14", "E035": "E035_goal1-check-v14",
         "E036": "E036_step-2D-1", "E037": "E037_step-3A-1", "E038": "E038_step-2D-2", "E039": "E039_step-2D-2-v2",
         "E040": "E040_step-2D-2-v3", "E102": "E102_step-3A-2", "E104": "E104_step-G3"}
S["steps"] = {}
for e, d in STEPS.items():
    j = json.load(open(f"{ROOT}/runs/{d}/curriculum_result.json"))
    L = [j["lineages"][k] for k in sorted(j["lineages"], key=int)]
    r = {"verdict": j["verdict"], "ok": [v["ok"] for v in L], "sources": {k: v for k, v in (j.get("sources") or {}).items()}}
    if "verdict_original" in j:
        r["verdict_original"] = j["verdict_original"]
    r["survive_main"] = sum(not v["survival"]["extinct"] for v in L)
    r["survive_ok_main"] = sum(bool(v["survival"]["ok"]) for v in L)
    r["survive_confirm"] = sum(not v["confirm_survival"]["extinct"] for v in L if "confirm_survival" in v)
    r["survive_ok_confirm"] = sum(bool(v["confirm_survival"]["ok"]) for v in L if "confirm_survival" in v)
    r["tail_mean"] = desc([v["survival"]["tail_mean"] for v in L])
    if "confirm_survival" in L[0]:
        r["confirm_tail_mean"] = desc([v["confirm_survival"]["tail_mean"] for v in L])
    if np.isfinite(L[0]["acquisition"]["early"]):
        r["early"] = desc([v["acquisition"]["early"] for v in L])
        r["late"] = desc([v["acquisition"]["late"] for v in L])
        ch = [v["acquisition"]["late"] - v["acquisition"]["early"] for v in L]
        r["change"] = desc(ch)
        r["p_change"] = wil(ch)
        cc = [v["confirm_acquisition"]["late"] - v["confirm_acquisition"]["early"] for v in L]
        r["confirm_change"] = desc(cc)
        r["confirm_late"] = desc([v["confirm_acquisition"]["late"] for v in L])
    if "knockout" in L[0]:
        ko = [v["knockout"] for v in L]
        r["ko_ratio"] = desc([k.get("ratio", np.nan) for k in ko])
        if "drop" in ko[0]:
            r["ko_metric"] = desc([k["ko_metric"] for k in ko])
            r["ctrl_metric"] = desc([k["ctrl_metric"] for k in ko])
            r["ko_drop"] = desc([k["drop"] for k in ko])
            r["p_drop"] = wil([k["drop"] for k in ko])
    S["steps"][e] = r

# ---- 2. 入れ替え・黙らせる対照の人口 (終了時の値と、区間平均の両方) ---------------
S["intervention"] = {}
rows = []
for e, d, kind in [("E102", STEPS["E102"], "silence"), ("E104", STEPS["E104"], "shuffle")]:
    fin, mean_, mag, sig, lastq, mega = [], [], [], [], [], []
    for i in range(8):
        a, b = ts(f"{ROOT}/runs/{d}/knockout/L{i}"), ts(f"{ROOT}/runs/{d}/control/L{i}")
        fin.append(a["population"][-1] / b["population"][-1])
        mean_.append(a["population"].mean() / b["population"].mean())
        k = len(a["population"]) // 4
        lastq.append(a["population"][-k:].mean() / b["population"][-k:].mean())
        mag.append(np.nanmean(a["signal_mag"]) / np.nanmean(b["signal_mag"]))
        sig.append([float(np.nanmean(a["call0_signal"])), float(np.nanmean(b["call0_signal"]))])
        mega.append(a["megafauna"][-k:].mean() / b["megafauna"][-k:].mean())
        for s, pa, pb, ga, gb in zip(a["step"], a["population"], b["population"], a["mega_group_frac"], b["mega_group_frac"]):
            rows.append([kind, i, int(s), int(pa), int(pb), float(ga), float(gb)])
    S["intervention"][e + "_" + kind] = {"pop_final_ratio": desc(fin), "pop_mean_ratio": desc(mean_), "pop_last25_ratio": desc(lastq),
        "p_pop_last25": wil(1 - np.array(lastq)), "signal_mag_ratio": desc(mag), "call0_ko_ctrl": sig, "megafauna_last25_ratio": desc(mega)}
with open(f"{OUT}/fig_intervention.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["kind", "lineage", "step", "pop_ko", "pop_ctrl", "group_ko", "group_ctrl"]); w.writerows(rows)
for e in ("F006_shuffle", "F007_shuffle_confirm"):
    dr, pr, mr = [], [], []
    for i in range(8):
        g = glob.glob(f"{ROOT}/runs/calib_G3/{e}/brain/p{i}s*")[0]
        a, b = ts(g.replace("/brain/", "/knockout/")), ts(g)
        k = len(a["population"]) // 4
        dr.append(np.nanmean(b["mega_group_frac"]) - np.nanmean(a["mega_group_frac"]))
        pr.append(a["population"][-k:].mean() / b["population"][-k:].mean())
        mr.append(np.nanmean(a["signal_mag"]) / np.nanmean(b["signal_mag"]))
    S["intervention"][e] = {"group_drop": desc(dr), "pop_last25_ratio": desc(pr), "signal_mag_ratio": desc(mr)}

# ---- 3. 較正: 分け前の規則 × 声が聞こえるか --------------------------------------
CH = {"split_hear": ["E080_nondir"], "split_deaf": ["E085_nondir_deaf"], "each_hear": ["E096_each"], "each_deaf": ["E097_each_deaf"],
      "split_hear_60k": ["E080_nondir", "E080x_nondir_cont"],
      "each_hear_60k": ["E096_each", "E096x_each_cont"], "each_deaf_60k": ["E097_each_deaf", "E097x_each_deaf_cont"],
      "each_hear_100k": ["E096_each", "E096x_each_cont", "E096xx_each_cont2"],
      "each_deaf_100k": ["E097_each_deaf", "E097x_each_deaf_cont", "E097xx_each_deaf_cont2"], "E103_deaf": ["E103_v1_deaf"]}
S["calib"] = {}
curve = []
for name, runs in CH.items():
    chg, pops, alive = [], [], 0
    for i in range(8):
        gs = [glob.glob(f"{CAL}/{r}/brain/p{i}s*") for r in runs]
        if not all(gs):
            chg.append(np.nan); pops.append(0.0); continue
        t1 = ts(gs[-1][0])
        res = json.load(open(gs[-1][0] + "/result.json"))
        ext = bool(res.get("extinct"))
        alive += (not ext)
        # 登録済みの判定 (scripts/verify_eval.py) と同じ: 延長をつないだ系列の、有限な記録点の最後 10% の平均 − 最初 10% の平均
        x = np.concatenate([np.asarray(ts(g[0])["call0_signal"], float) for g in gs])
        x = x[np.isfinite(x)]
        k = max(1, len(x) // 10)
        chg.append(float(x[-k:].mean() - x[:k].mean()))
        pops.append(0.0 if ext else win(t1["population"]))
        off = 0
        if name in ("split_hear", "split_deaf", "each_hear_100k", "each_deaf_100k", "E103_deaf", "split_hear_60k"):
            for g in gs:
                t = ts(g[0])
                for s, c, p in zip(t["step"], t["call0_signal"], t["population"]):
                    curve.append([name, i, int(s) + off, float(c), int(p)])
                off += int(round(t["step"][-1] / 1000.0) * 1000)
    ok = [c for c in chg if np.isfinite(c)]
    S["calib"][name] = {"runs": runs, "change": desc(ok), "p": wil(ok), "n_ge_0.10": int(sum(c >= 0.10 for c in ok)),
                        "alive": alive, "pop_late": desc(pops)}
for i in range(8):
    for nm, d in (("E102", STEPS["E102"]), ("E104", STEPS["E104"])):
        t = ts(f"{ROOT}/runs/{d}/main/L{i}")
        for s, c, p in zip(t["step"], t["call0_signal"], t["population"]):
            curve.append([nm, i, int(s), float(c), int(p)])
with open(f"{OUT}/fig_call0.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cond", "lineage", "step", "call0", "population"]); w.writerows(curve)
C = {k: np.array(v["change"]["values"]) for k, v in S["calib"].items()}
S["contrasts_call0"] = {
    "split: hear>deaf": mwu(C["split_hear"], C["split_deaf"]), "each: hear>deaf": mwu(C["each_hear"], C["each_deaf"]),
    "hear: each>split": mwu(C["each_hear"], C["split_hear"]), "deaf: each>split": mwu(C["each_deaf"], C["split_deaf"]),
    "each100k: hear>deaf": mwu(C["each_hear_100k"], C["each_deaf_100k"]),
    "E102>E103": mwu(S["steps"]["E102"]["change"]["values"], C["E103_deaf"])}
# 交互作用 (同じ系統番号・同じ祖先の組): (each_hear − each_deaf) − (split_hear − split_deaf)
if all(len(C[k]) == 8 for k in ("split_hear", "split_deaf", "each_hear", "each_deaf")):
    inter = (C["each_hear"] - C["each_deaf"]) - (C["split_hear"] - C["split_deaf"])
    S["contrasts_call0"]["interaction_paired"] = {**desc(inter), "p_two_sided": float(stats.wilcoxon(inter).pvalue)}

# ---- 4. 個体の試験 (反実仮想) -------------------------------------------------------
PR = {"E080": ["E080"], "E085": ["E085a", "E085b"], "E096": ["E096_each_a", "E096_each_b"], "E097": ["E097_each_deaf_a", "E097_each_deaf_b"],
      "E096xx": ["E096xx_each_cont2_a", "E096xx_each_cont2_b"], "E097xx": ["E097xx_each_deaf_cont2_a", "E097xx_each_deaf_cont2_b"],
      "E102": ["E102_a", "E102_b"], "E102_confirm": ["E102c_a", "E102c_b"], "E103": ["E103_a", "E103_b"], "E104": ["G3_a", "G3_b"]}
S["probe"] = {}
rows = []
for e, fs in PR.items():
    recs = {}
    for f in fs:
        p = f"{CAL}/probe/{f}.json"
        p = p if os.path.exists(p) else f"{ROOT}/runs/calib_G3/probe/{f}.json"
        for k, v in json.load(open(p)).items():
            recs[int(re.search(r"/(?:L|p)(\d)", k).group(1))] = v
    ids = sorted(recs)
    out = {"lineages": ids}
    for key in ("n", "caller_frac", "listener_frac", "dA1.5", "dA4", "dA7", "dA4_sd_dir", "dA_food", "dA_pred", "dA_conspec", "direct_share", "listen_cos1.0", "dh_rel", "cos_readout"):
        out[key] = desc([recs[i][key] for i in ids])
    out["call_listen_lineages"] = int(sum(recs[i]["caller_frac"] >= 0.25 and recs[i]["listener_frac"] >= 0.25 for i in ids))
    S["probe"][e] = out
    for i in ids:
        rows.append([e, i] + [recs[i][k] for k in ("caller_frac", "listener_frac", "dA1.5", "dA4", "dA7", "dA_food", "dA_pred", "dA_conspec")])
with open(f"{OUT}/fig_probe.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cond", "lineage", "caller_frac", "listener_frac", "dA1.5", "dA4", "dA7", "dA_food", "dA_pred", "dA_conspec"]); w.writerows(rows)
v = lambda e, k: S["probe"][e][k]["values"]
S["contrasts_probe"] = {f"{a}>{b} {k}": mwu(v(a, k), v(b, k)) for a, b in (("E080", "E085"), ("E096", "E097"), ("E096xx", "E097xx"), ("E102", "E103"), ("E104", "E103"))
                        for k in ("caller_frac", "dA4")}
S["contrasts_probe"]["E102<E103 dA_food"] = mwu(v("E103", "dA_food"), v("E102", "dA_food"))

# ---- 5. 呼ぶ個体の得 (混ぜた集団での成分と、目印の割合) ------------------------------
pat = re.compile(r"肉 / 個体・step 目印 0 ([\d.]+) / 目印 1 ([\d.]+).*?子 / 1000 個体・step ([\d.]+) / ([\d.]+).*?個体・step (\d+) / (\d+)\s+最後の目印 1 の割合 ([\d.]+)")


def lin(m, c, sh, name):
    """同じ系統の 2 つの種を平均し、系統 (n = 8) を単位に検定し直す (種どうしは同じ個体群から始まり独立でない)。"""
    name = np.array(name); u = sorted(set(name))
    lm = np.array([np.log(m[name == k]).mean() for k in u]); lc = np.array([np.log(c[name == k]).mean() for k in u]); ls = np.array([sh[name == k].mean() for k in u])
    return {"n": len(u), "meat_gmean": float(np.exp(lm.mean())), "meat_pos": int((lm > 0).sum()), "meat_p_two": float(stats.wilcoxon(lm).pvalue),
            "child_gmean": float(np.exp(lc.mean())), "child_pos": int((lc > 0).sum()), "child_p_two": float(stats.wilcoxon(lc).pvalue),
            "share_mean": float(ls.mean()), "share_pos": int((ls > 0.5).sum()), "share_p_two": float(stats.wilcoxon(ls - 0.5).pvalue), "lm": lm.tolist(), "lc": lc.tolist()}


def benefit(files):
    m, c, sh, name = [], [], [], []
    for f in sorted(files):
        for g in pat.finditer(open(f).read()):
            a = [float(x) for x in g.groups()]
            m.append(a[1] / a[0]); c.append(a[3] / a[2]); sh.append(a[6]); name.append(os.path.basename(f))
    m, c, sh = map(np.array, (m, c, sh))
    nz = sh[np.abs(sh - 0.5) > 1e-9] - 0.5
    return {"n": len(m), "meat_gmean": float(np.exp(np.log(m).mean())), "meat_pos": int((m > 1).sum()), "meat_p": wil(np.log(m)), "meat_ci": [float(np.exp(z)) for z in boot(np.log(m))],
            "child_gmean": float(np.exp(np.log(c).mean())), "child_pos": int((c > 1).sum()), "child_p": wil(np.log(c)), "child_ci": [float(np.exp(z)) for z in boot(np.log(c))],
            "share_mean": float(sh.mean()), "share_ci": boot(sh), "share_pos": int((sh > 0.5).sum()), "share_p": wil(nz),
            "share_p_two_sided": float(stats.wilcoxon(nz).pvalue), "by_lineage": lin(m, c, sh, name), "meat": m.tolist(), "child": c.tolist(), "share": sh.tolist(), "files": name}


S["benefit"] = {"E095_split": benefit(glob.glob(f"{CAL}/E095/split_*.log")), "E095_each": benefit(glob.glob(f"{CAL}/E095/each_*.log"))}
for k in ("a", "b"):
    S["benefit"][f"F056{k}_silenced"] = benefit(glob.glob(f"{ROOT}/runs/calib_G4/F056/{k}_L*.log"))
a, b = S["benefit"]["E095_each"], S["benefit"]["E095_split"]
S["benefit"]["each_vs_split_paired"] = {k: float(stats.wilcoxon(np.log(a[k]) - np.log(b[k]), alternative="greater").pvalue) for k in ("meat", "child")}
S["benefit"]["each_vs_split_by_lineage_two_sided"] = {k: float(stats.wilcoxon(np.array(a["by_lineage"][k]) - np.array(b["by_lineage"][k])).pvalue) for k in ("lm", "lc")}
# 集団としての働き (E093): 全員が呼ぶ / 全員が黙る
g93 = {}
for k in ("call", "silent"):
    g93[k] = [[int(re.search(r"撃破 (\d+)", t).group(1)), int(re.search(r"獲物の平均 \d+  個体の平均 (\d+)", t).group(1))] for t in (open(f"{CAL}/E093/{k}_L{i}.log").read() for i in range(4))]
S["benefit"]["E093_kills_pop"] = g93

# ---- 6. 時間の尺度 ------------------------------------------------------------------
tm = []
for i in range(8):
    r = json.load(open(f"{ROOT}/runs/{STEPS['E104']}/main/L{i}/result.json")); t = ts(f"{ROOT}/runs/{STEPS['E104']}/main/L{i}")
    life = float(t["population"].mean()) * r["steps_run"] / r["births_total"]
    tm.append(life)
cap = [float((ts(f"{ROOT}/runs/{STEPS['E104']}/main/L{i}")["population"] >= 2900).mean()) for i in range(8)]
def paired(x, y, alt="greater"):
    d = np.asarray(x) - np.asarray(y)
    return {"n_pos": int((d > 0).sum()), "n": len(d), "p_one": float(stats.wilcoxon(d, alternative=alt).pvalue), "p_two": float(stats.wilcoxon(d).pvalue), "mean_diff": float(d.mean())}
cv = {k: S["calib"][k]["change"]["values"] for k in S["calib"]}
S["paired_call0"] = {   # 同じ祖先 (同じ系統番号の E040 の個体群) から始まる走りどうしの対応のある比較
    "each: hear>deaf": paired(cv["each_hear"], cv["each_deaf"]), "split: hear>deaf": paired(cv["split_hear"], cv["split_deaf"]),
    "hear: each>split": paired(cv["each_hear"], cv["split_hear"]), "deaf: each>split": paired(cv["each_deaf"], cv["split_deaf"]),
    "each100k: hear>deaf": paired(cv["each_hear_100k"], cv["each_deaf_100k"]),
    "E102>E103": paired(S["steps"]["E102"]["change"]["values"], cv["E103_deaf"])}
S["paired_caller"] = {f"{a}>{b}": paired(S["probe"][a]["caller_frac"]["values"], S["probe"][b]["caller_frac"]["values"]) for a, b in (("E102", "E103"), ("E096xx", "E097xx"))}
pop = {k: S["calib"][k]["pop_late"]["values"] for k in S["calib"]}
S["time"] = {"frac_records_pop_ge_2900_E104": cap, "mean_lifetime_steps_E104": desc(tm), "turnovers_100k": desc([1e5 / x for x in tm])}
# 6.2 節: 大小の獲物の呼び分けの較正 (F072。a = 本体、b = 種類の入力を消した対照)。値は call0_large - call0_small の 最後 10% - 最初 10%
S["F072"] = {}
for k, d in (("a", "F072a_big40m150"), ("b", "F072b_big40m150_notype")):
    ch = []
    for f in sorted(glob.glob(f"{ROOT}/runs/calib_G4/{d}/brain/p*s0/timeseries.npz")):
        z = np.load(f); x = z["call0_large"] - z["call0_small"]; x = x[np.isfinite(x)]; n = max(1, len(x) // 10)
        ch.append(float(x[-n:].mean() - x[:n].mean()))
    S["F072"][k] = {"change": ch, "mean": float(np.mean(ch)), "n_pos": int(sum(c > 0 for c in ch)), "n_ge_0.10": int(sum(c >= 0.10 for c in ch))}


def clean(o):
    """NaN / inf は JSON にないので null にする (E038・E039 の必要性の試験など、その指標がない段)。"""
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, (float, np.floating)): return float(o) if np.isfinite(o) else None
    return o
json.dump(clean(S), open(f"{OUT}/summary.json", "w"), ensure_ascii=False, indent=1, allow_nan=False)
print("ok")
