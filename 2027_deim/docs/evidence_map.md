# 本文の数値・図表と出典の対応

作成 2026-12-29。値は `scripts/aggregate.py` が ProtoSphere の `runs/` から再計算した `data/summary.json` による。下の「一致」は、summary.json の値を丸めた文字列が main.tex にあることを機械的に確かめた結果 (58/58)。

確かめたのは「集計した値と本文が同じか」であり、シミュレーションの再実行はしていない。

## 実験IDと実行ディレクトリ

| 本文の段階 | 実験 | ディレクトリ | 祖先 |
|---|---|---|---|
| 1A-1 | E031 | runs/E031_step-1A-1-v13 | (無作為な初期個体) |
| 1B-1 | E034 | runs/E034_step-1B-1-v14 | E031 |
| G1 | E035 | runs/E035_goal1-check-v14 | E034 |
| 2D-1 | E036 | runs/E036_step-2D-1 | E035 |
| 3A-1 | E037 | runs/E037_step-3A-1 | E036 |
| 2D-2 | E040 (不合格だった前の実行: E038, E039) | runs/E040_step-2D-2-v3 | E037 |
| 3A-2 | E102 | runs/E102_step-3A-2 | E040 |
| 聞こえない対照 | E103 | runs/calib_3A-2/E103_v1_deaf | E040 |
| G3 | E104 | runs/E104_step-G3 | E102 |
| 分け方×可聴性 | E080, E085, E096, E097 と延長 (x, xx) | runs/calib_3A-2/ | E040 |
| 呼び手の得 | E095 (獲得前の E071 の個体群), F056a (F047a の個体群) | runs/calib_3A-2/E095, runs/calib_G4/F056 | |

系譜は各 spec.json の `init_pop` で確認した。旧版の脳の E029 はこの系譜に入らないので、本文では使っていない。

## 図

| 図 | ファイル | データ | 実験 |
|---|---|---|---|
| 図1 | main.tex 内の TikZ | spec.json | 上の表 |
| 図2 | image/fig_emergence.pdf | data/fig_call0.csv, summary.json (probe) | E102, E103, E104 |
| 図3 | image/fig_intervention.pdf | data/fig_intervention.csv, summary.json (steps) | E102, E104 |
| 図4 | image/fig_share.pdf | data/fig_call0.csv | E080+x, E085, E096+x+xx, E097+x+xx |

## 数値

| 箇所 | 本文の値 | summary.json のキー | 実験 | 一致 |
|---|---|---|---|---|
| 表2 1A-1 | $0.66\to0.98$ | `steps.E031.early/late` | E031 | ○ |
| 表2 1B-1 | $0.01\to0.68$ | `steps.E034.early/late` | E034 | ○ |
| 表2 2D-1 | $0.57\to0.97$ | `steps.E036.early/late` | E036 | ○ |
| 表2 2D-1 必要性 | 人口比 0〜0.44 | `steps.E036.ko_ratio` | E036 knockout/ | ○ |
| 表2 3A-1 | $0.06\to0.24$ | `steps.E037.early/late` | E037 | ○ |
| 表2 3A-1 必要性 | 3.0〜5.2 倍 | `steps.E037.ko_metric / ctrl_metric (系統ごと)` | E037 knockout/ | ○ |
| 表2 2D-2 | $0.33\to0.46$ | `steps.E040.early/late` | E040 | ○ |
| 表2 2D-2 必要性 | $+0.058$ | `steps.E040.ko_drop` | E040 (祖先との並走) | ○ |
| 表2 3A-2 | $0.01\to0.28$ | `steps.E102.early/late` | E102 | ○ |
| 表2 G3 | $0.30\to0.36$ | `steps.E104.early/late` | E104 | ○ |
| 5.2 指標の平均 | 平均0.011から0.278 | `steps.E102.early/late.mean` | E102 main/L*/timeseries | ○ |
| 5.2 上がり幅 | 0.193〜0.403 | `steps.E102.change` | E102 | ○ |
| 5.2 聞こえない対照 | $+0.007$ | `calib.E103_deaf.change.mean` | runs/calib_3A-2/E103_v1_deaf | ○ |
| 5.2 E102>E103 両側 | 0.0078 | `paired_call0["E102>E103"]` | E102, E103 | ○ |
| 5.2 呼ぶ個体 E102 | 0.47 | `probe.E102.caller_frac` | behavior_probe の npz | ○ |
| 5.2 呼ぶ個体 E103 | 0.11 | `probe.E103.caller_frac` | 同上 | ○ |
| 5.2 呼ぶ個体 両側p | 0.023 | `paired_caller["E102>E103"]` | 同上 | ○ |
| 5.2 呼ぶ・聞く系 | E102で6/8，E103で0/8 | `probe.*.call_listen_lineages` | 同上 | ○ |
| 5.2 E104 終盤 | 0.269〜0.463 | `steps.E104.late` | E104 | ○ |
| 5.2 呼ぶ個体 E104 | 0.65 | `probe.E104.caller_frac` | E104 の behavior_probe | ○ |
| 5.2 ΔA(1.5,4,7) | 0.48，0.35，0.08 | `probe.E104.dA*` | 同上 | ○ |
| 5.2 仲間・食料への応答 | $-0.075$ | `probe.E104.dA_food` | 同上 | ○ |
| 5.2 直接経路 | 98〜102 | `probe.E104.direct_share` | 同上 | ○ |
| 5.3 消音 同時攻撃 | 平均0.651から0.472 | `steps.E102.ctrl/ko_metric` | E102 knockout/, control/ | ○ |
| 5.3 消音 人口 | 0.36〜0.63 | `steps.E102.ko_ratio` | 同上 | ○ |
| 5.3 シャッフル 同時攻撃 | 平均0.671から0.543 | `steps.E104.ctrl/ko_metric` | E104 knockout/, control/ | ○ |
| 5.3 シャッフル 下がり幅 | 0.077〜0.159 | `steps.E104.ko_drop` | 同上 | ○ |
| 5.3 シャッフル 人口 | 0.52〜0.70 | `steps.E104.ko_ratio` | 同上 | ○ |
| 5.3 シャッフル 人口平均 | 平均0.58倍 | `steps.E104.ko_ratio.mean` | 同上 | ○ |
| 5.3 残る獲物 | 1.5〜3.6 | `intervention.E104_shuffle.megafauna_last25_ratio` | 同上 | ○ |
| 5.3 声の量 | 1.00〜1.17 | `intervention.E104_shuffle.signal_mag_ratio` | 同上 | ○ |
| 5.3 呼び声の指標 | $-0.012$〜$0.012$ | `intervention.E104_shuffle.call0_ko_ctrl` | 同上 | ○ |
| 5.3 E102へのシャッフル | 平均0.50倍 | `intervention.F006_shuffle.pop_last25_ratio` | runs/calib_G3/F006_shuffle | ○ |
| 5.3 E102の消音 | 平均0.51倍 | `intervention.E102_silence.pop_last25_ratio` | E102 knockout/ | ○ |
| 表3 E080 Δ | $+0.048$ | `calib.split_hear.change.mean` | E080 | ○ |
| 表3 E080 系統数・人口 | 0/8 & 503 | `calib.split_hear.n_ge_0.10 / pop_late` | E080 | ○ |
| 表3 E085 Δ | $+0.020$ | `calib.split_deaf.change.mean` | E085 | ○ |
| 表3 E085 系統数・人口 | 0/8 & 562 | `calib.split_deaf.n_ge_0.10 / pop_late` | E085 | ○ |
| 表3 E096 Δ | $+0.113$ | `calib.each_hear.change.mean` | E096 | ○ |
| 表3 E096 系統数・人口 | 6/8 & 1,824 | `calib.each_hear.n_ge_0.10 / pop_late` | E096 | ○ |
| 表3 E097 Δ | $+0.013$ | `calib.each_deaf.change.mean` | E097 | ○ |
| 表3 E097 系統数・人口 | 0/8 & 1,164 | `calib.each_deaf.n_ge_0.10 / pop_late` | E097 | ○ |
| 表3 E080+E080x Δ | $+0.047$ | `calib.split_hear_60k.change.mean` | E080+E080x | ○ |
| 表3 E080+E080x 系統数・人口 | 2/8 & 487 | `calib.split_hear_60k.n_ge_0.10 / pop_late` | E080+E080x | ○ |
| 表3 E096+E096x+E096xx Δ | $+0.300$ | `calib.each_hear_100k.change.mean` | E096+E096x+E096xx | ○ |
| 表3 E096+E096x+E096xx 系統数・人口 | 8/8 & 2,243 | `calib.each_hear_100k.n_ge_0.10 / pop_late` | E096+E096x+E096xx | ○ |
| 表3 E097+E097x+E097xx Δ | $+0.037$ | `calib.each_deaf_100k.change.mean` | E097+E097x+E097xx | ○ |
| 表3 E097+E097x+E097xx 系統数・人口 | 1/8 & 1,509 | `calib.each_deaf_100k.n_ge_0.10 / pop_late` | E097+E097x+E097xx | ○ |
| 5.4 差の差 | $+0.071$ | `contrasts_call0.interaction_paired` | E080, E085, E096, E097 | ○ |
| 5.4 頭割り 聞こえる−聞こえない | 6/8系統にとどまった（両側$p=0.15$） | `paired_call0["split: hear>deaf"]` | E080, E085 | ○ |
| 5.4 聞こえない世界の分け方 | $p=0.95$ | `paired_call0["deaf: each>split"]` | E085, E097 | ○ |
| 表4 E095 split | 1.017 (0.55) & 1.002 (0.55) | `benefit.E095_split(.by_lineage)` | E095 split | ○ |
| 表4 E095 each | 1.027 (0.11) & 1.011 (0.055) | `benefit.E095_each(.by_lineage)` | E095 each | ○ |
| 表4 F056a | 0.907 (0.008) & 0.935 (0.008) | `benefit.F056a_silenced(.by_lineage)` | F056a | ○ |
| 5.5 each と split の差 | $p=0.25$ | `benefit.each_vs_split_by_lineage_two_sided.lm` | E095 | ○ |
| 5.5 目印の割合 | 平均0.31 | `benefit.F056a_silenced.share_mean` | F056a | ○ |
| 6.1 平均寿命 | 約270 step | `time.mean_lifetime_steps_E104` | E104 result.json | ○ |
| 7 上限付近の期間 | 約23\% | `time.frac_records_pop_ge_2900_E104` | E104 | ○ |
| 6.2 呼び分けの較正 | 平均$+0.045$、対照$-0.017$、8/8 で正、0.10 以上 1/8 | `F072.a / F072.b` | F072 (runs/calib_G4/F072a_big40m150, F072b_big40m150_notype)。延長 F072x は進行中で、含めていない | ○ |

## 既存の記録と違う点

- **人口の「半減」は使わない。** E104 のシャッフルの人口比は 0.52〜0.70 (平均 0.58)。
- **検定。** 計画書では独立2群の Mann-Whitney 検定を使った比較がある。本文では、同じ番号の系統が同じ祖先から始まることを踏まえ、対応のある Wilcoxon 検定 (両側) に統一した。呼ぶ個体の割合の較正 10 万 step の差 (E096xx 対 E097xx) は、この検定では有意でない (両側 p = 0.25、計画書の Mann-Whitney は p = 0.025)。本文では使っていない。
- **呼ぶ得 (E095)。** 計画書は種ごとの 16 本を単位に片側 p = 0.025 (肉)、0.03 (子)。種どうしは同じ個体群から始まり独立でないので、本文は系統 (n = 8) を単位にした両側検定とし、有意でないと書いた。
