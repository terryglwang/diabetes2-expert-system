#!/bin/bash

# 生产环境启动脚本

set -e

APP_DIR="$(cd "$(dirname "$0")" && pwd)"
LOG_DIR="$APP_DIR/logs"
FONT_PATH="$APP_DIR/fonts/simhei.ttf"

# 创建必要目录
mkdir -p "$LOG_DIR"
mkdir -p "$APP_DIR/data"

# 检查虚拟环境
if [ ! -d "$APP_DIR/venv" ]; then
    echo "虚拟环境不存在，正在创建..."
    python3 -m venv "$APP_DIR/venv"
    source "$APP_DIR/venv/bin/activate"
    pip install --upgrade pip
    pip install -r "$APP_DIR/requirements.txt"
    pip install gunicorn
else
    source "$APP_DIR/venv/bin/activate"
fi

# 检查中文字体
if [ ! -f "$FONT_PATH" ]; then
    echo "警告：未找到中文字体文件，PDF功能可能无法正常使用"
    echo "请将simhei.ttf字体文件放置到: $FONT_PATH"
fi

# 配置环境变量
export PORT=5000
export DEBUG=False
export FLASK_ENV=production

# 停止旧进程
pkill -f gunicorn || true
sleep 2

# 启动Gunicorn
echo "启动应用服务..."
nohup gunicorn \
    --workers 4 \
    --bind 0.0.0.0:5000 \
    --timeout 120 \
    --access-logfile "$LOG_DIR/access.log" \
    --error-logfile "$LOG_DIR/error.log" \
    --log-level info \
    --daemon \
    app:app \
    > "$LOG_DIR/gunicorn.log" 2>&1

sleep 3

# 健康检查
if pgrep -f "gunicorn" > /dev/null; then
    echo "✓ 服务启动成功"
    echo "访问地址: http://localhost:5000"
    echo ""
    echo "查看日志:"
    echo "  tail -f $LOG_DIR/access.log"
    echo "  tail -f $LOG_DIR/error.log"
else
    echo "✗ 服务启动失败"
    tail -20 "$LOG_DIR/error.log" 2>/dev/null || true
    exit 1
fi
