# banksys_sy_chenhao

银行电话营销数据分析与定期存款认购预测系统。

## 功能

- **数据分析看板**: 交互式探索银行营销数据,多维度可视化与统计摘要
- **在线预测系统**: 基于机器学习模型,点选表单输入客户特征,实时预测认购概率

## 技术栈

Python 3.11 · Streamlit · scikit-learn · pandas · plotly · pytest · ruff · Docker

## 快速启动

```bash
# 安装依赖
pip install -r requirements.txt

# 启动应用 (http://localhost:8888)
streamlit run app.py --server.port 8888
```

## Docker

```bash
docker build -t banksys_sy_chenhao .
docker run -d -p 8888:8888 banksys_sy_chenhao
```

健康检查: `http://localhost:8888/healthz`

## 项目规范

详见 `standards/` 目录。
