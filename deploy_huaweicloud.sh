#!/bin/bash

# 华为云ECS自动部署脚本
# 用法: bash deploy_huaweicloud.sh

set -e

echo "=========================================="
echo "  2型糖尿病辅助诊疗专家系统 - 华为云部署"
echo "=========================================="
echo ""

# 配置变量
APP_DIR="/opt/diabetes-app"
APP_PORT=5000
WORKERS=4

# 检查是否为root用户
if [ "$EUID" -ne 0 ]; then
    echo "请使用root用户或sudo执行此脚本"
    exit 1
fi

echo "[1/8] 安装系统依赖..."
apt update
apt install -y python3 python3-pip python3-venv nginx curl wget fonts-wqy-microhei fonts-wqy-zenhei

echo ""
echo "[2/8] 创建应用目录..."
mkdir -p $APP_DIR
mkdir -p $APP_DIR/logs
mkdir -p $APP_DIR/data
mkdir -p $APP_DIR/fonts
mkdir -p $APP_DIR/backups

echo ""
echo "[3/8] 配置中文字体..."
if [ -f "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc" ]; then
    cp /usr/share/fonts/truetype/wqy/wqy-microhei.ttc $APP_DIR/fonts/simhei.ttf
    echo "✓ 字体配置完成"
else
    echo "⚠ 未找到系统字体，PDF功能可能无法正常使用"
fi

echo ""
echo "[4/8] 创建Python虚拟环境..."
cd $APP_DIR
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate

echo ""
echo "[5/8] 安装Python依赖..."
pip install --upgrade pip
pip install flask fpdf2 gunicorn

echo ""
echo "[6/8] 配置环境变量..."
cat > $APP_DIR/.env << EOF
PORT=$APP_PORT
DEBUG=False
FLASK_ENV=production
EOF

echo ""
echo "[7/8] 创建系统服务..."
cat > /etc/systemd/system/diabetes-app.service << EOF
[Unit]
Description=Diabetes Expert System Application
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=$APP_DIR
Environment="PATH=$APP_DIR/venv/bin"
ExecStart=$APP_DIR/venv/bin/gunicorn \\
    --workers $WORKERS \\
    --bind 0.0.0.0:$APP_PORT \\
    --timeout 120 \\
    --access-logfile $APP_DIR/logs/access.log \\
    --error-logfile $APP_DIR/logs/error.log \\
    --log-level info \\
    app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload

echo ""
echo "[8/8] 配置Nginx反向代理..."
cat > /etc/nginx/sites-available/diabetes-app << 'EOF'
server {
    listen 80;
    server_name _;
    
    client_max_body_size 20M;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
        proxy_read_timeout 300s;
    }
}
EOF

ln -sf /etc/nginx/sites-available/diabetes-app /etc/nginx/sites-enabled/
rm -f /etc/nginx/sites-enabled/default
systemctl restart nginx

echo ""
echo "=========================================="
echo "  部署环境准备完成！"
echo "=========================================="
echo ""
echo "后续步骤："
echo "1. 将应用代码上传到 $APP_DIR 目录"
echo "   可使用: scp -r ./* root@你的ECS_IP:$APP_DIR/"
echo ""
echo "2. 启动应用服务："
echo "   systemctl start diabetes-app"
echo ""
echo "3. 设置开机自启："
echo "   systemctl enable diabetes-app"
echo ""
echo "4. 查看服务状态："
echo "   systemctl status diabetes-app"
echo ""
echo "5. 查看应用日志："
echo "   tail -f $APP_DIR/logs/access.log"
echo "   tail -f $APP_DIR/logs/error.log"
echo ""
echo "访问地址：http://你的ECS公网IP"
echo "=========================================="
