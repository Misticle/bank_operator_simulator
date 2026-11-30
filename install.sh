#!/usr/bin/env bash
set -e

SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${1:-$HOME/apps/bank_operator_simulator}"

echo "Установка в: $TARGET_DIR"
mkdir -p "$TARGET_DIR"

# 1. Копируем только нужные файлы приложения
cp -r "$SOURCE_DIR/src" "$TARGET_DIR/"
cp "$SOURCE_DIR/pyproject.toml" "$SOURCE_DIR/uv.lock" "$SOURCE_DIR/start.sh" "$TARGET_DIR/"
[ -f "$SOURCE_DIR/README.md" ] && cp "$SOURCE_DIR/README.md" "$TARGET_DIR/"

# Убираем __pycache__ из скопированного src/
find "$TARGET_DIR/src" -type d -name "__pycache__" -exec rm -rf {} +

chmod +x "$TARGET_DIR/start.sh"

# 2. Проверяем наличие uv (если нет — ставим автоматически)
if ! command -v uv >/dev/null 2>&1; then
    echo "uv не найден, устанавливаем..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi

# 3. Разворачиваем изолированное окружение в целевой папке
cd "$TARGET_DIR"
unset VIRTUAL_ENV
uv sync --no-dev

echo "Готово! Запускайте: $TARGET_DIR/start.sh"