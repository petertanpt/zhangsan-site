#!/usr/bin/env bash
# 一键发布到演示服务器（VPS115）
# 用法：./tools/deploy.sh            # 只更新文件
#      ./tools/deploy.sh --dry-run   # 只看会改动什么
set -euo pipefail

cd "$(dirname "$0")/.."
REMOTE=vps115
TARGET=/var/www/zhangsan-site/
RSYNC_OPTS=(-az --delete --info=progress2)
if [[ "${1:-}" == "--dry-run" ]]; then RSYNC_OPTS+=(--dry-run); fi

echo "→ 同步文件到 $REMOTE:$TARGET"
rsync "${RSYNC_OPTS[@]}" index.html robots.txt sitemap.xml assets "$REMOTE:$TARGET"

# 修正权限（rsync 会保留本地权限，nginx 需要可读）
ssh "$REMOTE" "chown -R root:root $TARGET && find $TARGET -type d -exec chmod 755 {} \; && find $TARGET -type f -exec chmod 644 {} \; && nginx -t >/dev/null && systemctl reload nginx"

echo "→ 验证"
curl -s -o /dev/null -w "  首页 HTTP %{http_code}\n" https://zhangsan.69-62-108-115.sslip.io/
echo "完成：https://zhangsan.69-62-108-115.sslip.io/"
