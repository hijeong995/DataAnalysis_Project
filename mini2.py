# 국내여행 트렌드 분석 및 관광 의사결정 지원 대시보드
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="국내여행 트렌드 분석 및 관광 의사결정 지원 대시보드", layout="wide")
sns.set_theme(style="whitegrid", font="Malgun Gothic", rc={"axes.unicode_minus": False})

travel_df = pd.read_excel('travel.xlsx', parse_dates=["START_DATE, END_DATE"])
spot_df = pd.read_excel('spot.xlsx', parse_dates=["START_DATE, END_DATE"])

ms = (travel_df.groupby("month")["sales"].sum() / 1e6).reset_index()
cat = (df.groupby("category")["sales"].sum().sort_values(ascending=False)
 / 1e6).reset_index()
ch = (df.groupby("channel")["sales"].sum() / 1e6).reset_index()

# 1. 거주 지역(BARA) 별로 여행 방문 지역(SPOT.SPOT) 찾아보기
# 2. 거주 지역(BARA) 별 지역 간 이동수단(B7A_1, B7A_2, B7A_3)
# 3. 연령(BAGE) 별 선호 숙박 시설(Q6_Ar)
# 4. 월(BMON)별 여행 건수
# 5. 연령 별 여행지 선택 이유(A3_1, A3_2, A3_3)
# 6. 연령 별 지출 비용(ONE_COST)
