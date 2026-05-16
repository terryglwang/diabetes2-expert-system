FROM python:3.9-slim

LABEL maintainer="Diabetes Expert System"
LABEL version="4.0"
LABEL description="2型糖尿病辅助诊疗专家系统"

WORKDIR /app

RUN apt-get update && apt-get install -y \
    fonts-wqy-microhei \
    fonts-wqy-zenhei \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir gunicorn

COPY . .

RUN mkdir -p /app/logs /app/data /app/fonts \
    && if [ -f /usr/share/fonts/truetype/wqy/wqy-microhei.ttc ]; then \
        cp /usr/share/fonts/truetype/wqy/wqy-microhei.ttc /app/fonts/simhei.ttf; \
    fi

ENV PORT=5000
ENV DEBUG=False
ENV FLASK_ENV=production

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/ || exit 1

CMD ["gunicorn", "--workers", "4", "--bind", "0.0.0.0:5000", "--timeout", "120", \
     "--access-logfile", "/app/logs/access.log", \
     "--error-logfile", "/app/logs/error.log", \
     "--log-level", "info", \
     "app:app"]
