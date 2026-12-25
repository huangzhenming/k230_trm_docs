FROM debian:bookworm-slim

# 安装 pandoc、weasyprint 和中文字体及依赖
# 使用 Liberation Sans (Arimo) 作为 Arial 的替代字体
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    pandoc \
    python3 \
    python3-pip \
    fonts-liberation \
    fonts-noto-cjk \
    fonts-noto-cjk-extra \
    fonts-droid-fallback \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf-2.0-0 \
    libffi8 \
    libcairo2 \
    shared-mime-info \
    && rm -rf /var/lib/apt/lists/*

# 安装 weasyprint
RUN pip3 install --no-cache-dir --break-system-packages weasyprint==61.2

WORKDIR /data

ENTRYPOINT ["pandoc"]