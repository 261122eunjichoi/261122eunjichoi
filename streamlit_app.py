import streamlit as st

st.set_page_config(page_title="자기소개", page_icon="👋", layout="centered")

st.title("👋 안녕하세요!")
st.subheader("간단한 자기소개 페이지")

st.write(
    "안녕하세요 저는 영어교육학과 26학번 최은지입니다!"
)

st.markdown("---")

st.header("📌 기본 정보")
st.write("**이름:** 최은지")
st.write("**직업/학생:** 학생")
st.write("**지역:** 청주")

st.header("✨ 나에 대해")
st.write(
    "저는 고양이를 좋아하고, 제일 좋아하는 음식은 초밥이에요.\n"
    "취미는 피아노 치는 것이고, 음악을 즐기며 여유를 찾습니다.\n"
    "저는 밝고 활발한 성격입니다!"
)

st.header("📫 연락")
st.write("- 이메일: sophiaeunji@naver.com")

st.markdown("---")

st.info("이 페이지는 자기소개 템플릿입니다. 내용을 자유롭게 수정해 주세요.")
