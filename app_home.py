import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_home():
    st.header('앱 소개')
    st.write('이 앱은 data/50_Startups.csv 데이터를 사용해 수익(Profit)을 예측하는 예제 앱입니다.')
    st.write('상단 메뉴에서 EDA(데이터 탐색)와 ML(모델 학습/예측)을 사용하세요.')

    # 데이터 로드 (앱 위치 기준의 상대 경로 사용)
    data_path = os.path.join(os.path.dirname(__file__), 'data', '50_Startups.csv')
    df = pd.read_csv(data_path)

    st.subheader('데이터 미리보기')
    st.dataframe(df.head())

    st.subheader('기본 통계 (수치형)')
    st.write(df.describe())

    st.subheader('State별 샘플 수')
    st.bar_chart(df['State'].value_counts())

    st.subheader('수치형 변수 상관관계')
    corr = df.select_dtypes(include='number').corr()
    fig, ax = plt.subplots(figsize=(6,4))
    sns.heatmap(corr, annot=True, cmap='Blues', ax=ax)
    st.pyplot(fig)

    st.subheader('간단한 입력 예시 (모델 미적용)')
    with st.form('sample_input'):
        rd = st.number_input('R&D Spend', value=100000.0, step=1000.0)
        admin = st.number_input('Administration', value=100000.0, step=1000.0)
        mkt = st.number_input('Marketing Spend', value=100000.0, step=1000.0)
        state = st.selectbox('State', df['State'].unique())
        submitted = st.form_submit_button('입력 확인')

    if submitted:
        st.info('이 화면은 예시 입력만 보여줍니다. ML 메뉴에서 학습된 모델로 예측을 실행하세요.')
        st.write({'R&D Spend': rd, 'Administration': admin, 'Marketing Spend': mkt, 'State': state})
