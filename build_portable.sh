#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$ROOT_DIR/dist"
PKG_NAME="bank_operator_simulator-portable"
STAGE_DIR="$DIST_DIR/$PKG_NAME"

rm -rf "$STAGE_DIR"
mkdir -p "$STAGE_DIR"

cp -r "$ROOT_DIR/src" "$STAGE_DIR/"
cp "$ROOT_DIR/pyproject.toml" "$ROOT_DIR/uv.lock" "$ROOT_DIR/start.sh" "$ROOT_DIR/install.sh" "$STAGE_DIR/"
[ -f "$ROOT_DIR/README.md" ] && cp "$ROOT_DIR/README.md" "$STAGE_DIR/"

find "$STAGE_DIR/src" -type d -name "__pycache__" -exec rm -rf {} +
chmod +x "$STAGE_DIR/start.sh" "$STAGE_DIR/install.sh"

tar -czf "$DIST_DIR/${PKG_NAME}.tar.gz" -C "$DIST_DIR" "$PKG_NAME"
rm -rf "$STAGE_DIR"

echo "Собран архив: $DIST_DIR/${PKG_NAME}.tar.gz"