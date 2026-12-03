import streamlit as st
st.title('송윤정의 첫 웹앱!')
st.write('반갑습니다👀🍟')

import streamlit as st
import pandas as pd

# --------------------------------
# 1. 페이지 기본 설정
# --------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="😊",
    layout="centered"
)

# --------------------------------
# 2. 앱 제목
# --------------------------------
st.title("😊 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")
st.write("오늘의 급식을 평가하고 친구들과 의견을 나눠 보세요!")

st.divider()

# --------------------------------
# 3. 급식 메뉴 목록
# --------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# --------------------------------
# 4. 투표 데이터 저장
# --------------------------------
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"좋아요": 0, "싫어요": 0}
        for menu in menus
    }

# 리뷰 데이터 저장
if "reviews" not in st.session_state:
    st.session_state.reviews = []

# --------------------------------
# 5. 급식 메뉴와 투표 버튼
# --------------------------------
st.header("🍴 오늘의 급식 메뉴")

for i, menu in enumerate(menus):

    col1, col2, col3 = st.columns([3, 1, 1])

    # 메뉴 이름
    with col1:
        st.write(f"**{menu}**")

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

# --------------------------------
# 6. 급식 선호도 그래프
# --------------------------------
st.header("📊 급식 선호도 그래프")
st.write("메뉴별 좋아요와 싫어요 수를 비교해 보세요!")

# 그래프에 사용할 데이터 만들기
chart_data = pd.DataFrame(
    {
        "😊 좋아요": [
            st.session_state.votes[menu]["좋아요"]
            for menu in menus
        ],
        "😒 싫어요": [
            st.session_state.votes[menu]["싫어요"]
            for menu in menus
        ]
    },
    index=menus
)

# 막대그래프 표시
st.bar_chart(chart_data)

st.divider()

# --------------------------------
# 7. 투표 결과 확인
# --------------------------------
st.header("🏆 오늘의 급식 투표 결과")

for menu in menus:
    like = st.session_state.votes[menu]["좋아요"]
    dislike = st.session_state.votes[menu]["싫어요"]

    st.write(f"**{menu}**")
    st.write(f"😊 좋아요: {like}표")
    st.write(f"😒 싫어요: {dislike}표")

# 가장 인기 있는 메뉴 찾기
max_like = max(
    st.session_state.votes[menu]["좋아요"]
    for menu in menus
)

if max_like == 0:
    st.info("아직 투표가 없어요!")
else:
    st.subheader("🥇 오늘의 인기 메뉴")

    for menu in menus:
        if st.session_state.votes[menu]["좋아요"] == max_like:
            st.success(f"💖 {menu} ({max_like}표)")

st.divider()

# --------------------------------
# 8. 한 줄 리뷰 작성하기
# --------------------------------
st.header("💬 오늘의 급식 한 줄 리뷰")
st.write("오늘 급식은 어땠나요? 자유롭게 의견을 남겨 보세요!")

# 리뷰 입력창
review = st.text_input(
    "오늘의 급식 리뷰",
    placeholder="예: 오늘 꿀호떡이 정말 맛있었어요!"
)

# 리뷰 등록 버튼
if st.button("리뷰 등록하기 ✏️"):
    if review.strip():
        st.session_state.reviews.append(review.strip())
        st.success("리뷰가 등록되었어요! 💗")
        st.rerun()
    else:
        st.warning("리뷰 내용을 입력해 주세요!")

# --------------------------------
# 9. 작성된 리뷰 보여 주기
# --------------------------------
st.subheader("📝 친구들의 리뷰")

if len(st.session_state.reviews) == 0:
    st.write("아직 작성된 리뷰가 없어요. 첫 번째 리뷰를 남겨 보세요!")
else:
    for i, review in enumerate(st.session_state.reviews):
        st.info(f"💬 {review}")

# --------------------------------
# 10. 마무리
# --------------------------------
st.divider()
st.caption("💗 두근두근 급식실 | 오늘도 맛있는 점심!")
