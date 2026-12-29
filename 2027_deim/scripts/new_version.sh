#!/usr/bin/env bash
# 原稿に次の番号を振り、versions/<番号>/ に保存する。
#   scripts/new_version.sh "変更内容"            … 1-1 の次は 1-2
#   scripts/new_version.sh --draft 2 "変更内容"  … 第2稿を 2-1 から始める
# 保存する写しだけからビルドし、通らなければ番号は進めない。番号は原稿の中には書かない。
set -euo pipefail
cd "$(dirname "$0")/.."
draft=""
if [ "${1:-}" = "--draft" ]; then draft="${2:?稿の番号がない}"; shift 2; fi
note="${1:?変更内容を書く}"
command -v uplatex >/dev/null || export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
mkdir -p versions
last=$(find versions -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | grep -E '^[0-9]+-[0-9]+$' | sort -t- -k1,1n -k2,2n | tail -1 || true)
if [ -z "$last" ]; then id="${draft:-1}-1"
elif [ -z "$draft" ] || [ "$draft" = "${last%-*}" ]; then id="${last%-*}-$((${last#*-} + 1))"
elif [ "$draft" -gt "${last%-*}" ]; then id="$draft-1"
else echo "第$draft稿には戻れない (最新は $last)" >&2; exit 1; fi

tmp=$(mktemp -d versions/.tmp.XXXXXX); trap 'rm -rf "$tmp"' EXIT
name="deim2027_$id"
cp main.tex "$tmp/$name.tex"
cp -r reference.bib deimj.cls latexmkrc image "$tmp/"
if [ -n "$last" ]; then
  old="versions/$last"
  if cmp -s main.tex "$old/deim2027_$last.tex" && diff -q reference.bib "$old/reference.bib" >/dev/null \
     && diff -q deimj.cls "$old/deimj.cls" >/dev/null && diff -q latexmkrc "$old/latexmkrc" >/dev/null \
     && diff -rq image "$old/image" >/dev/null; then
    echo "$last から変わっていないので、番号は進めない"; exit 0
  fi
fi
(cd "$tmp" && latexmk "$name.tex" >build.out 2>&1) || { tail -30 "$tmp/build.out" >&2; echo "ビルドに失敗したので、番号は進めない" >&2; exit 1; }
if grep -E 'undefined|multiply defined' "$tmp/.build/$name.log" >&2; then echo "未定義の参照があるので、番号は進めない" >&2; exit 1; fi
pages=$(sed -nE 's/^Output written on .*\(([0-9]+) pages?.*/\1/p' "$tmp/.build/$name.log")
mv "$tmp/.build/$name.pdf" "$tmp/"; rm -rf "$tmp/.build" "$tmp/build.out"
chmod 755 "$tmp"; mv "$tmp" "versions/$id"; trap - EXIT
[ -f VERSIONS.md ] || printf '# 原稿の版\n\n| ID | 日時 | ページ | 変更内容 |\n|---|---|---|---|\n' > VERSIONS.md
printf '| %s | %s | %s | %s |\n' "$id" "$(date '+%Y-%m-%d %H:%M')" "$pages" "${note//|/／}" >> VERSIONS.md
echo "$id → versions/$id/$name.pdf ($pages ページ)"
