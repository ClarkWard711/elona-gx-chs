#!/bin/bash
# 一次性发布脚本（在 elona-gx-chs 目录里跑）
set -e
ZIP="/Volumes/Extension/ElonaPlus/release/ElonaPlusGX-Chs-2.32.1.2.zip"

echo "== 1/3 检查登录 =="
gh auth status || { echo "先跑: gh auth login"; exit 1; }

echo "== 2/3 创建仓库并推送 =="
if ! git remote get-url origin >/dev/null 2>&1; then
  gh repo create elona-gx-chs --public --source=. --remote=origin --push
else
  git push -u origin main
fi

echo "== 3/3 创建 Release 并上传整合包（82MB，需要几分钟）=="
gh release create v2.32.1.2 "$ZIP" \
  --title "Elona+ Custom-GX 简体中文版 2.32.1.2" \
  --notes-file RELEASE_NOTES.md
echo "完成：$(gh release view v2.32.1.2 --json url -q .url)"
