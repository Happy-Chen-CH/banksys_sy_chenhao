"""banksys_sy_chenhao — 银行营销数据分析与在线预测系统入口."""

import streamlit as st

st.set_page_config(
    page_title="BankSys · 银行营销系统",
    page_icon="🏦",
    layout="wide",
)

st.title("🏦 银行电话营销数据分析与预测系统")
st.markdown("---")

# 双页导航
col1, col2 = st.columns(2)
with col1:
    st.page_link("src/ui_analysis.py", label="📊 数据分析", icon="📊")
    st.caption("交互式探索客户特征分布、认购率影响因素与统计摘要")
with col2:
    st.page_link("src/ui_prediction.py", label="🔮 在线预测", icon="🔮")
    st.caption("输入客户特征,实时预测定期存款认购概率")

st.markdown("---")
st.markdown("#### 数据概览")

try:
    from pathlib import Path

    import pandas as pd

    data_path = Path(__file__).parent / "data" / "train.csv"
    if data_path.exists():
        df = pd.read_csv(data_path)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("训练样本数", f"{len(df):,}")
        c2.metric("特征数", len(df.columns) - 1)
        c3.metric(
            "认购率",
            f"{df['subscribe'].value_counts(normalize=True).get('yes', 0):.1%}",
        )
        c4.metric("数据年份", "2008–2013")
    else:
        st.warning("数据文件未找到,请确认 data/train.csv 存在")
except ImportError:
    st.info("pandas 未安装,数据概览暂不可用")
