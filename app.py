# app.py
import streamlit as st
from vibe_db import VIBE_DB  # 분리해 둔 VIBE_DB 가져오기

st.set_page_config(page_title="LOVELOP MVP", layout="centered")

st.title("로컬 브랜딩 헬퍼 💡 LOVELOP (MVP)")
st.write(
    "동네 · 업종 · 사용자 유형을 선택하면, "
    "골목 VIBE와 브랜딩 아이디어를 보여주는 데모입니다."
)

# 1) 사용자 유형 선택 (예비 소상공인 / 기존 소상공인 / 지자체)
role = st.radio(
    "사용자 유형을 선택하세요",
    ["예비 창업자", "기존 소상공인", "지자체 / 축제 담당자"],
    horizontal=True
)

st.markdown("---")

# 2) 공통 입력 영역 (지역 / 업종 / 타깃)
col1, col2, col3 = st.columns(3)

with col1:
    region = st.selectbox("동네 선택", list(VIBE_DB.keys()))

with col2:
    categories = list(VIBE_DB[region].keys())
    category = st.selectbox("업종 선택", categories)

# with col3:
  #  targets = list(VIBE_DB[region][category].keys())
    # target = st.selectbox("타깃 선택", targets)

st.markdown("---")

# 3) 버튼 클릭 시 결과 출력
if st.button("브랜딩 리포트 보기"):
    data = VIBE_DB[region][category] #[target]

    # 공통 정보
    st.subheader(f"📍 {region} · {category}  타깃 VIBE 요약")
    st.write(data["vibe_desc"])

    st.markdown("---")

    # 사용자 유형별로 보여주는 방식만 다르게
    if role == "예비 창업자":
        st.subheader("🎯 이 지역에서 추천하는 매장 콘셉트")
        st.markdown(f"**{data['concept']}**")

        st.subheader("📝 SNS 소개글 예시")
        st.code(data["copy"])

        st.subheader("🏷 추천 해시태그")
        st.write(" ".join(data["hashtags"]))

        st.info(
            "이 리포트는 ‘이 골목에 어떤 컨셉의 매장을 내면 좋은지’를 "
            "예비 창업자 입장에서 정리한 예시입니다."
        )

    elif role == "기존 소상공인":
        st.subheader("🔄 현재 골목 VIBE에 맞춘 리포지셔닝 방향")
        st.markdown(
            f"**제안 콘셉트:** {data['concept']}  \n"
            "해당 골목의 VIBE와 타깃 고객을 고려했을 때, "
            "현재 매장의 분위기와 강점을 살리면서, " \
            "위와 같은 방향을 참고해 조금씩 조정해 보시는 것도 하나의 방법이 될 수 있습니다."
        )

        st.subheader("📣 프로모션/콘텐츠 아이디어 예시")
        st.write(
            "- 골목 VIBE에 맞는 이벤트 기획\n"
            "- 인스타그램 피드/스토리에 위 콘셉트를 녹여서 브랜딩\n"
            "- 해시태그를 활용한 UGC(손님 후기) 유도"
        )

        st.subheader("🏷 활용하면 좋은 해시태그")
        st.write(" ".join(data["hashtags"]))

        st.info(
            "이 리포트는 ‘이미 이 골목에 가게를 운영 중인 사장님’이 "
            "골목 VIBE에 맞게 브랜딩을 조정하는 데 참고할 수 있는 예시입니다."
        )

    else:  # 지자체 / 축제 담당자
        st.subheader("🎡 이 지역에 어울리는 축제/행사 콘셉트")
        st.markdown(
            f"- 골목 VIBE 요약: {data['vibe_desc']}\n"
            f"- 제안 콘셉트 키워드: **{data['concept']}**"
        )

        st.subheader("🎪 프로그램 / 부스 구성 아이디어")
        st.write(
            "- 로컬 상권(카페, 디저트, 술집)과 연계한 스탬프 투어\n"
            "- 골목 VIBE에 맞춘 포토존/야간 조명 연출\n"
            "- 축제 인증샷 업로드 후 1시간 동안 ‘좋아요’ 순위 1~3등에게 로컬쿠폰 증정 이벤트"
        )

        st.subheader("🏷 온라인 홍보 시 활용할 키워드/해시태그")
        st.write(" ".join(data["hashtags"]))

        st.info(
            "이 리포트는 ‘축제/행사를 이 골목의 상권과 어떻게 연결할지’에 대한 "
            "콘셉트 아이디어를 제공하는 예시입니다."
        )
