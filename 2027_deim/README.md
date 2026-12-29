# DEIM 2027 論文 (第1稿)

「進化カリキュラムを用いた人工エージェントにおける機能的コミュニケーションの創発とその成立条件」

| ファイル | 内容 |
|---|---|
| `main.tex`, `reference.bib` | 本文と参考文献 (引用したものだけ) |
| `deimj.cls` | 2027 公式テンプレートのもの (変更なし) |
| `versions/1-n/` | 番号を振った版 (`deim2027_1-n.pdf` / `.tex` と、ビルドに要るもの一式)。後から書き換えない |
| `VERSIONS.md` | 版の一覧 (ID、日時、変更内容) |
| `image/` | 図 (`scripts/make_figures.py` が作る) |
| `data/` | `runs/` から再集計した数値 |
| `docs/evidence_map.md` | 本文の数値・図表・実験IDと出典の対応 |
| `docs/literature.md` | 引用文献の記録 (URL、DOI、確認日、読んだ範囲、引用箇所) |
| `docs/deim2027_rules.md` | 投稿規定の要点、2026 との差分、適合の確認 |
| `docs/open_issues.md` | 未確認事項と提出までの作業 |
| `docs/literature_summary/literature_summary.pdf` | 手元の PDF 36 件の要約集 (31 ページ)。元は同じ場所の `.tex` |
| `docs/citation_check.md` | 原稿の引用と PDF の照合の結果 |
| `docs/research/` | 文献・規定の調査の全文 |
| `literature_pdf/` | 取得した文献の PDF (著作物なので Git に入れない) |

## 版の番号

第1稿を提出するまで 1-1, 1-2, … と振る。`main.tex` を編集し、どんな小さな変更でも次を実行して番号を進める。番号は論文の中には書かない。

```bash
scripts/new_version.sh "変更内容"
```

本文・文献・図・スタイルのどれかが変わったときだけ番号が進む。`docs/` だけの変更では進まない。

## ビルド

```bash
cd 2027_deim
export PATH=~/.TinyTeX/bin/x86_64-linux:$PATH   # TeX Live があれば不要
latexmk main.tex                                # → .build/main.pdf
```

TinyTeX で足りないパッケージ (2026-12-29 に導入済み):

```bash
tlmgr update --self
tlmgr install uptex uplatex platex platex-tools jsclasses japanese-otf ptex-fontmaps haranoaji adobemapping pbibtex-base pgf booktabs etoolbox lm txfonts ascmac ipaex
```

`.devcontainer/` (昨年の環境) でもエンジンは同じだが、この原稿では試していない。

要約集は `docs/literature_summary/` で `latexmk` し、`.build/` の PDF を同じ場所に写す。

## 数値と図の作り直し

```bash
# ProtoSphere のルートで。runs/ は読むだけ
PD=paper/vscode-uplatex-settings/2027_deim
.venv/bin/python $PD/scripts/aggregate.py . $PD/data
# 図 (ProtoSphere の .venv には触らない)
cd $PD && uv run --no-project --python 3.12 --with 'matplotlib==3.10.*' --with numpy python scripts/make_figures.py
```

図の字形には TinyTeX の原ノ味角ゴシックを使う。

## テンプレートについて

- 公式の `deimj.cls` は連続する引用の区切りが「?」に文字化けしている (`[1]?[3]`)。クラスは変えず、`main.tex` の先頭で直した。
- 昨年の `2026_deim/` は変更していない。
