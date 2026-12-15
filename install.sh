#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${CFMOTO_450MT_REPO_URL:-https://github.com/LeeHoo29/cfmoto-450mt-maintenance}"
BRANCH="${CFMOTO_450MT_BRANCH:-main}"
SKILLS_ROOT="${DOUBAO_SKILLS_DIR:-$HOME/Doubao/skills}"
TARGET_DIR="${SKILLS_ROOT}/cfmoto-450mt-maintenance"

mkdir -p "$SKILLS_ROOT"

if [ -d "$TARGET_DIR/.git" ] && command -v git >/dev/null 2>&1; then
  git -C "$TARGET_DIR" fetch origin "$BRANCH"
  git -C "$TARGET_DIR" reset --hard "origin/$BRANCH"
  echo "[OK] 已更新 春风450MT维保 技能至最新版本: $TARGET_DIR"
  exit 0
fi

if command -v git >/dev/null 2>&1; then
  rm -rf "$TARGET_DIR"
  git clone --depth 1 --branch "$BRANCH" "${REPO_URL}.git" "$TARGET_DIR"
else
  TMP_DIR="$(mktemp -d)"
  trap 'rm -rf "$TMP_DIR"' EXIT
  curl -fsSL "${REPO_URL}/archive/refs/heads/${BRANCH}.tar.gz" -o "$TMP_DIR/skill.tar.gz"
  tar -xzf "$TMP_DIR/skill.tar.gz" -C "$TMP_DIR"
  EXTRACTED="$(find "$TMP_DIR" -maxdepth 2 -name "SKILL.md" -exec dirname {} \; | head -n 1)"
  if [ -z "$EXTRACTED" ]; then
    echo "[ERROR] 下载包中未找到 SKILL.md" >&2
    exit 1
  fi
  rm -rf "$TARGET_DIR"
  cp -R "$EXTRACTED" "$TARGET_DIR"
fi

echo "[OK] 已安装 春风450MT维保 技能到: $TARGET_DIR"
