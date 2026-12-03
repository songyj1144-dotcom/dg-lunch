import streamlit as st
st.title('송윤정의 첫 웹앱!')
st.write('반갑습니다👀🍟')

import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="😊",
    layout="centered"
)

# 앱 제목
st.title("😊 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")
st.write("오늘의 급식 메뉴를 보고 좋아요와 싫어요를 눌러 보세요!")

st.divider()

# 오늘의 급식 메뉴
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 메뉴별 좋아요와 싫어요 개수 저장
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"좋아요": 0, "싫어요": 0}
        for menu in menus
    }

# 메뉴별 버튼 만들기
for i, menu in enumerate(menus):
    col1, col2, col3 = st.columns([3, 1, 1])

    # 메뉴 이름 표시
    with col1:
        st.write(f"🍴 {menu}")

    # 좋아요 버튼
    with col2:
        if st.button(
            f"😊 {st.session_state.votes[menu]['좋아요']}",
            key=f"like_{i}"
        ):
            st.session_state.votes[menu]["좋아요"] += 1
            st.rerun()

    # 싫어요 버튼
    with col3:
        if st.button(
            f"😒 {st.session_state.votes[menu]['싫어요']}",
            key=f"dislike_{i}"
        ):
            st.session_state.votes[menu]["싫어요"] += 1
            st.rerun()

st.divider()

# 투표 결과 표시
st.subheader("📊 급식 투표 결과")

for menu in menus:
    like = st.session_state.votes[menu]["좋아요"]
    dislike = st.session_state.votes[menu]["싫어요"]

    st.write(f"**{menu}**")
    st.write(f"😊 좋아요: {like}표")
    st.write(f"😒 싫어요: {dislike}표")

    st.divider()

# 가장 인기 있는 메뉴 찾기
st.subheader("🏆 오늘의 인기 메뉴")

max_like = max(
    st.session_state.votes[menu]["좋아요"]
    for menu in menus
)

if max_like == 0:
    st.write("아직 투표가 없어요!")
else:
    for menu in menus:
        if st.session_state.votes[menu]["좋아요"] == max_like:
            st.success(f"😊 {menu} ({max_like}표)")
