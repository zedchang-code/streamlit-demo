import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Streamlit Demo", page_icon="📊", layout="wide")
st.title("📊 Streamlit 数据探索示例")

with st.sidebar:
    st.header("参数")
    n = st.slider("数据点数量", 50, 1000, 200, step=50)
    trend = st.slider("趋势斜率", -2.0, 2.0, 0.5, step=0.1)
    noise = st.slider("噪声强度", 0.0, 5.0, 1.0, step=0.1)
    seed = st.number_input("随机种子", value=42, step=1)


@st.cache_data
def make_data(n, trend, noise, seed):
    rng = np.random.default_rng(int(seed))
    x = np.arange(n)
    y = trend * x / 10 + rng.normal(0, noise, n).cumsum()
    return pd.DataFrame({"x": x, "y": y})


df = make_data(n, trend, noise, seed)

c1, c2, c3 = st.columns(3)
c1.metric("均值", f"{df.y.mean():.2f}")
c2.metric("最大值", f"{df.y.max():.2f}")
c3.metric("最小值", f"{df.y.min():.2f}")

tab1, tab2 = st.tabs(["折线图", "数据表"])
with tab1:
    st.line_chart(df, x="x", y="y")
with tab2:
    st.dataframe(df, width="stretch")
    st.download_button("下载 CSV", df.to_csv(index=False).encode(), "data.csv", "text/csv")
