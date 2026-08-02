# banksys_sy_chenhao — 银行营销数据分析与在线预测系统
# 构建: docker build --build-arg PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple -t banksys_sy_chenhao .
# 运行: docker run -d -p 8888:8888 banksys_sy_chenhao

FROM python:3.11-slim

ARG PIP_INDEX_URL=https://pypi.org/simple
ENV PIP_INDEX_URL=${PIP_INDEX_URL}

WORKDIR /app

# 安装系统依赖(curl 用于健康检查)
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖
COPY requirements.txt .
RUN pip install --no-cache-dir --timeout 120 -i "${PIP_INDEX_URL}" -r requirements.txt

# 复制应用代码与数据
COPY app.py .
COPY src/ ./src/
COPY data/ ./data/

# Streamlit 服务端口
EXPOSE 8888

# 健康检查: 使用 Streamlit 内置 _stcore/health 端点
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD curl -fsS http://localhost:8888/_stcore/health || exit 1

# 启动 Streamlit
CMD streamlit run app.py --server.port=8888 --server.address=0.0.0.0 --server.headless=true
