# GameCodex – Companion-App (Copyright (c) 2026 by: Sascha Pick)
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 HOME=/data PIP_NO_CACHE_DIR=1 PYTHONUNBUFFERED=1 GC_DATA=/data GC_CONTENT=/app/content TZ=Europe/Berlin
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY content ./content
COPY VERSION start.sh ./
RUN mkdir -p /data && chown -R 99:100 /data
# Unraid-Standard: nobody:users
USER 99:100
EXPOSE 8765
VOLUME ["/data"]
HEALTHCHECK --interval=60s --timeout=5s --start-period=20s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8765/api/health',timeout=4)" || exit 1
CMD ["sh", "/app/start.sh"]
