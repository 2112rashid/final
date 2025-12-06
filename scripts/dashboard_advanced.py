# dashboard_advanced.py (Streamlit)
import streamlit as st, pandas as pd, plotly.express as px
st.set_page_config(page_title='E-commerce Pricing EDA', layout='wide')
st.title('E-commerce Product Pricing — Demo')
uploaded = st.file_uploader('Upload features CSV (features_products.csv recommended)', type=['csv'])
if uploaded is not None:
    df = pd.read_csv(uploaded, low_memory=False)
    st.dataframe(df.head())
    if 'price_num' in df.columns:
        fig = px.histogram(df, x='price_num', nbins=50, title='Price distribution')
        st.plotly_chart(fig, use_container_width=True)
    if 'cluster' in df.columns:
        counts = df['cluster'].value_counts().reset_index(); counts.columns=['cluster','count']
        fig2 = px.bar(counts, x='cluster', y='count', text='count', title='Cluster counts')
        st.plotly_chart(fig2, use_container_width=True)
else:
    st.info('Upload a processed CSV to explore the dashboard.')
