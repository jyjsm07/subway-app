import streamlit as st
import pandas as pd
import datetime
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams['font.family'] = 'NanumGothic'
plt.rcParams['axes.unicode_minus'] = False

st.title("🚇 서울시 지하철 승하차 분석 대시보드")

with st.expander("프로젝트 설명서 보기 (클릭해 보세요)"):
    st.write("서울시 지하철 호선별 역별 승하차 인원 분석 웹 대시보드입니다.")
    st.write("주요 기능: 날짜별 승객 통계 확인, 상위 5개 역 승하차 시각화, 전체 데이터 조회")

selected_date = st.date_input("조회할 날짜를 선택하세요", datetime.date(2026, 10, 26))

sample_data = {
    '호선': ['1호선', '2호선', '2호선', '2호선', '3호선', '4호선', '7호선', '2호선', '3호선', '5호선'],
    '역명': ['서울역', '강남', '잠실(송파구청)', '홍대입구', '고속터미널', '사당', '가산디지털단지', '신림', '양재(서초구청)', '여의도'],
    '승차승객수': [52300, 89200, 75400, 68100, 54200, 48900, 46500, 51200, 42100, 39800],
    '하차승객수': [50100, 87600, 73200, 71200, 52800, 47300, 45900, 49800, 41500, 38700]
}

df = pd.DataFrame(sample_data)
df['총승객수'] = df['승차승객수'] + df['하차승객수']

st.subheader(f"[{selected_date}] 승객수 통계 요약")
col1, col2, col3, col4 = st.columns(4)
col1.metric("수집된 역 수", f"{len(df):,} 개")
col2.metric("최대 총승객수", f"{int(df['총승객수'].max()):,} 명")
col3.metric("최소 총승객수", f"{int(df['총승객수'].min()):,} 명")
col4.metric("평균 총승객수", f"{int(df['총승객수'].mean()):,} 명")

st.divider()

st.subheader("총승객수 상위 5개 역")
top5 = df.sort_values(by='총승객수', ascending=False).head(5)

fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(data=top5, x='역명', y='총승객수', ax=ax, palette='Blues_r')
ax.set_ylabel("총승객수 (명)")
ax.set_xlabel("지하철역")
for p in ax.patches:
    height = int(p.get_height())
    ax.annotate(f"{height:,}", (p.get_x() + p.get_width() / 2., height), ha='center', va='bottom', fontsize=9)
st.pyplot(fig)

with st.expander("전체 데이터 상세 보기"):
    st.dataframe(df[['호선', '역명', '승차승객수', '하차승객수', '총승객수']], use_container_width=True)
