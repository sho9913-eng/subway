
import datetime

import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

api_key = st.secrets["seoulkey"]

plt.rc('font', family="NanumGothic")
plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(layout="wide")

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

selected_date = st.sidebar.date_input(
    "사용일자를 선택하세요",
    value=datetime.date.today()
)
use_dt = selected_date.strftime("%Y%m%d")

st.markdown("<h1 style='text-align: center;'>서울시 지하철 승하차 인원 분석</h1>", unsafe_allow_html=True)

with st.expander("프로젝트 설명서 보기(클릭해 보세요)"):
    st.write("이 웹 프로그램은 서울 열린데이터 광장의 지하철 호선별 역별 승하차 인원 API를 활용합니다.")
    st.write("사이드바의 달력에서 원하는 사용일자를 선택하면 해당 날짜의 승하차 데이터를 실시간으로 조회합니다.")
    st.write("조회된 데이터를 바탕으로 기본 통계 요약, 상위 3개 역 순위, 상위 10개 역/호선별 승하차 그래프를 제공합니다.")

st.divider()

url = f'http://openapi.seoul.go.kr:8088/{api_key}/json/CardSubwayStatsNew/1/1000/{use_dt}'

try:
    response = requests.get(url)
    data = response.json()

    if 'CardSubwayStatsNew' in data and 'row' in data['CardSubwayStatsNew']:
        df = pd.DataFrame(data['CardSubwayStatsNew']['row'])

        df['GTON_TNOPE'] = pd.to_numeric(df['GTON_TNOPE'])
        df['GTOFF_TNOPE'] = pd.to_numeric(df['GTOFF_TNOPE'])
        df['총승객 수'] = df['GTON_TNOPE'] + df['GTOFF_TNOPE']

        st.subheader("[데이터 기본 정보]")
        st.write(f"총 수집된 역/노선 수 : {len(df)}개")
        st.write(f"결측치 : {df.isnull().sum().sum()}개")
        st.write(f"중복 행 : {df.duplicated().sum()}개")

        st.subheader("[총승객수 통계 요약]")
        st.write(f"최대 총승객수: {df['총승객 수'].max():,.0f} 명")
        st.write(f"최소 총승객수: {df['총승객 수'].min():,.0f} 명")
        st.write(f"평균 총승객수: {df['총승객 수'].mean():,.0f} 명")

        top3_stations = df.groupby('SBWY_STNS_NM')['총승객 수'].sum().nlargest(3)
        st.subheader("[역명별 총승객수 상위 3개 역]")
        for i, (station, count) in enumerate(top3_stations.items(), 1):
            st.write(f"{i}위. {station} : {count:,.0f}명")

        df['역명(호선명)'] = df['SBWY_STNS_NM'] + "(" + df['SBWY_ROUT_LN_NM'] + ")"
        top10_df = df.groupby('역명(호선명)')[['GTON_TNOPE', 'GTOFF_TNOPE', '총승객 수']].sum().nlargest(10, '총승객 수')

        fig, ax1 = plt.subplots(figsize=(12, 6))

        ax1.bar(top10_df.index, top10_df['총승객 수'], width=0.8, color='skyblue', label='총승객수')
        ax1.set_ylabel('총승객수')
        ax1.tick_params(axis='x', rotation=45)
        ax1.yaxis.grid(True)

        ax2 = ax1.twinx()
        ax2.plot(top10_df.index, top10_df['GTON_TNOPE'], marker='o', color='red', linewidth=2, label='승차 승객수')
        ax2.plot(top10_df.index, top10_df['GTOFF_TNOPE'], marker='s', color='blue', linewidth=2, label='하차 승객수')
        ax2.set_ylabel('승하차 승객수')
        ax2.set_yticks(range(0, 140001, 20000))

        lines_1, labels_1 = ax1.get_legend_handles_labels()
        lines_2, labels_2 = ax2.get_legend_handles_labels()
        ax2.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper right')

        year = use_dt[:4]
        month = use_dt[4:6]
        day = use_dt[6:]
        plt.title(f'[{year}년 {month}월 {day}일] 지하철 역명(호선명) 기준 승하차 인원 상위 10개 항목')

        plt.tight_layout()
        st.pyplot(fig)
    else:
        st.warning("가져올 데이터가 없습니다. 다른 날짜를 선택해주세요.")
except Exception:
    st.error("데이터를 가져오는 중 오류가 발생했습니다. 다시 시도해주세요.")