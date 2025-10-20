import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

@st.cache_data
def load_data():
    path = os.path.join(os.path.dirname(__file__), 'data', '50_Startups.csv')
    return pd.read_csv(path)

def run_eda():
    st.header('EDA - 데이터 탐색')
    df = load_data()

    st.subheader('데이터 미리보기')
    st.dataframe(df.head())

    st.subheader('수치형 기초 통계')
    st.write(df.select_dtypes(include='number').describe())

    st.subheader('결측치 확인')
    miss = df.isnull().sum()
    st.write(miss[miss > 0] if miss.sum() > 0 else '결측치 없음')

    st.subheader('State별 분포')
    st.bar_chart(df['State'].value_counts())

    st.subheader('수치형 변수 분포 히스토그램')
    num_cols = df.select_dtypes(include='number').columns.tolist()
    selected = st.multiselect('히스토그램으로 볼 컬럼 선택', num_cols, default=num_cols[:3])
    if selected:
        fig, axes = plt.subplots(len(selected), 1, figsize=(6, 3*len(selected)))
        if len(selected) == 1:
            axes = [axes]
        for ax, col in zip(axes, selected):
            sns.histplot(df[col], kde=True, ax=ax)
            ax.set_title(col)
        st.pyplot(fig)

    st.subheader('수치형 변수 상관관계')
    corr = df.select_dtypes(include='number').corr()
    fig2, ax2 = plt.subplots(figsize=(6,5))
    sns.heatmap(corr, annot=True, cmap='Blues', ax=ax2)
    st.pyplot(fig2)

    st.subheader('산점도 / 박스플롯 (상호작용)')
    x_col = st.selectbox('X축 (수치형)', num_cols, index=0)
    y_col = st.selectbox('Y축 (수치형)', num_cols, index=len(num_cols)-1)
    color_by_state = st.checkbox('State별 색상 구분', value=True)

    fig3, ax3 = plt.subplots(figsize=(6,4))
    if color_by_state:
        sns.scatterplot(data=df, x=x_col, y=y_col, hue='State', ax=ax3)
    else:
        sns.scatterplot(data=df, x=x_col, y=y_col, ax=ax3)
    ax3.set_title(f'{x_col} vs {y_col}')
    st.pyplot(fig3)

    st.subheader('박스플롯으로 그룹별 분포 확인')
    box_feat = st.selectbox('박스플롯 수치형 컬럼 선택', num_cols, index=0)
    fig4, ax4 = plt.subplots(figsize=(6,4))
    sns.boxplot(x='State', y=box_feat, data=df, ax=ax4)
    st.pyplot(fig4)

    st.subheader('원시 데이터 다운로드 (CSV)')
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button('CSV 다운로드', csv, file_name='50_Startups_sample.csv', mime='text/csv')
