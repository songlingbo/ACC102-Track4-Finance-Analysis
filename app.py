import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="ACC102 Track 4 Finance Analysis", layout="wide")
st.title("📊 ACC102 Track 4 Interactive Company Financial Analysis")
st.subheader("For Course Assignment | 5 Companies Local CSV Data")

# 直接读取你本地的CSV文件，文件名精准匹配
@st.cache_data
def load_local_data():
    df = pd.read_csv("five_companies_finance.csv")
    df = df.dropna()
    return df

df = load_local_data()

# 完整数据展示
st.subheader("✅ Raw Data Preview (Your 5 Companies Dataset)")
st.dataframe(df, use_container_width=True)

# 侧边交互筛选
st.sidebar.header("Analysis Control Panel")

# 识别公司列
company_col = None
for col in df.columns:
    if "company" in str(col).lower():
        company_col = col
        break

# 公司多选筛选
if company_col:
    company_list = df[company_col].unique().tolist()
    selected_companies = st.sidebar.multiselect("Select Companies", company_list, default=company_list)
    df_show = df[df[company_col].isin(selected_companies)]
else:
    df_show = df

# 财务指标选择
num_cols = df.select_dtypes(["number"]).columns.tolist()
selected_metric = st.sidebar.selectbox("Choose Financial Metric", num_cols)

# 统计分析
st.subheader(f"📈 Statistics for {selected_metric}")
st.table(df_show[selected_metric].describe())

# 可视化图表
st.subheader(f"📊 {selected_metric} Comparison Chart")
fig, ax = plt.subplots(figsize=(10,5))

if company_col:
    ax.bar(df_show[company_col], df_show[selected_metric], color="#4287f5")
    plt.xticks(rotation=30)
else:
    ax.bar(range(len(df_show)), df_show[selected_metric])

ax.set_ylabel(selected_metric)
plt.tight_layout()
st.pyplot(fig)

st.success("🎉 Successfully loaded your local 5 companies CSV file!")