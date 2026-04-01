import pandas as pd
import streamlit as st
import plotly.express as px

data = {
    'Customer': ['Alpha Corp', 'Beta Systems', 'Gamma Logic', 'Delta Tech', 'Echo Inc', 'Fox Media', 'Golf Solutions', 'Hotel Net', 'India Soft', 'Juliet AI'],
    'Monthly_Fee': [1200, 2500, 800, 5000, 1500, 9500, 600, 2200, 1100, 4800],
    'Usage_Score': [75, 15, 88, 25, 60, 10, 92, 45, 98, 20],
    'Plan': ['Pro', 'Enterprise', 'Basic', 'Enterprise', 'Pro', 'Enterprise', 'Basic', 'Pro', 'Pro', 'Enterprise']
}
df = pd.DataFrame(data)

st.set_page_config(layout="wide")
st.title("Revenue Intelligence Dashboard")

st.sidebar.header("Settings")
threshold = st.sidebar.slider("Select Churn Risk Threshold (Usage Score)", 0, 100, 30)

df['Is_At_Risk'] = df['Usage_Score'] < threshold
at_risk_count = df['Is_At_Risk'].sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Monthly Revenue", f"${df['Monthly_Fee'].sum():,}")
    st.write("### Customer Database")
    st.dataframe(df)

with col2:
    st.write(f"### Customers under {threshold}% Usage")
    fig = px.bar(df, x='Customer', y='Usage_Score', color='Is_At_Risk', 
                 color_discrete_map={True: 'red', False: 'green'})
    st.plotly_chart(fig)

if at_risk_count > 0:
    st.error(f"ATTENTION: {at_risk_count} customers are falling below the threshold!")
else:
    st.success("All customers are healthy!")
