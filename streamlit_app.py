import streamlit as st

# 페이지 설정
st.set_page_config(page_title="인천 맛집 가이드", page_icon="🍽️", layout="wide")

# 사이드바
st.sidebar.title("🍴 인천 맛집 탐색")
st.sidebar.write("지역별로 맛집을 필터링해보세요!")
region_filter = st.sidebar.selectbox("지역 선택", ["전체", "중구", "남동구", "강화군", "부평구", "서구"])

# 메인 제목
st.title("🌟 인천 맛집 가이드 🌟")
st.markdown("""
    <style>
    .big-font { font-size:20px !important; color: #FF6B6B; }
    .card { background-color: #F0F8FF; padding: 10px; border-radius: 10px; margin: 10px 0; }
    </style>
    """, unsafe_allow_html=True)
st.markdown('<p class="big-font">인천의 다양한 맛집들을 소개합니다! 지역별로 유명한 음식점들을 모아보았어요. 🍲🥢</p>', unsafe_allow_html=True)

# 맛집 데이터 (확장)
restaurants = [
    {
        "name": "차이나타운 🏮",
        "location": "인천 중구",
        "menu": "중국음식 (짜장면, 탕수육, 마파두부 등)",
        "description": "인천 차이나타운에서 다양한 중국 전통 음식을 맛볼 수 있는 곳입니다. 관광지로도 유명하며, 다양한 식당이 밀집해 있어요.",
        "price": "10,000원 ~ 30,000원",
        "hours": "11:00 ~ 22:00"
    },
    {
        "name": "소래포구 🐟",
        "location": "인천 남동구",
        "menu": "해산물 (회, 해물탕, 조개구이 등)",
        "description": "신선한 해산물을 직접 고를 수 있는 포구 마을. 싱싱한 해산물 요리가 일품이며, 바다를 보며 식사할 수 있어요.",
        "price": "20,000원 ~ 50,000원",
        "hours": "10:00 ~ 21:00"
    },
    {
        "name": "강화도민박촌 🍚",
        "location": "인천 강화군",
        "menu": "전통 한식 (비빔밥, 불고기, 약쑥떡 등)",
        "description": "강화도의 전통 음식을 즐길 수 있는 곳. 민박과 함께 식사를 즐길 수 있으며, 강화순대도 유명해요.",
        "price": "15,000원 ~ 35,000원",
        "hours": "09:00 ~ 20:00"
    },
    {
        "name": "부평 까치네 🍖",
        "location": "인천 부평구",
        "menu": "한식 (삼겹살, 갈비, 된장찌개 등)",
        "description": "부평에서 유명한 고기 전문점. 맛있는 삼겹살과 다양한 반찬이 인기이며, 가족 모임에 좋아요.",
        "price": "25,000원 ~ 40,000원",
        "hours": "17:00 ~ 23:00"
    },
    {
        "name": "인천대공원 근처 맛집 🌳",
        "location": "인천 남동구",
        "menu": "다양한 음식 (피자, 파스타, 샐러드 등)",
        "description": "공원 근처에서 편하게 즐길 수 있는 이탈리안 음식점. 가족 단위 방문에 좋으며, 야외 테라스가 있어요.",
        "price": "15,000원 ~ 30,000원",
        "hours": "11:00 ~ 22:00"
    },
    {
        "name": "문학경기장 주변 ⚽",
        "location": "인천 남동구",
        "menu": "패스트푸드 및 다양한 (버거, 피자, 한식 등)",
        "description": "경기장 주변의 다양한 음식점들. 경기 관람 후 간단한 식사를 할 수 있으며, 빠르고 맛있어요.",
        "price": "8,000원 ~ 20,000원",
        "hours": "10:00 ~ 24:00"
    },
    {
        "name": "월미도 🍦",
        "location": "인천 중구",
        "menu": "길거리 음식 (떡볶이, 튀김, 아이스크림 등)",
        "description": "월미도에서 즐기는 길거리 음식. 바다를 보며 산책하며 먹기 좋아요. 다양한 간식과 디저트가 있어요.",
        "price": "5,000원 ~ 15,000원",
        "hours": "09:00 ~ 22:00"
    },
    {
        "name": "인천공항 근처 🛫",
        "location": "인천 서구",
        "menu": "국제음식 (스시, 커리, 햄버거 등)",
        "description": "공항 근처에서 다양한 국제 음식을 맛볼 수 있어요. 여행 전후로 편리하며, 빠른 서비스가 장점입니다.",
        "price": "10,000원 ~ 25,000원",
        "hours": "24시간 (일부)"
    }
]

# 필터링
filtered_restaurants = [r for r in restaurants if region_filter == "전체" or region_filter in r["location"]]

# 컬럼으로 표시
cols = st.columns(2)
for i, restaurant in enumerate(filtered_restaurants):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="card">
        <h3>{restaurant["name"]}</h3>
        <p><strong>위치:</strong> {restaurant['location']}</p>
        <p><strong>추천 메뉴:</strong> {restaurant['menu']}</p>
        <p><strong>설명:</strong> {restaurant['description']}</p>
        <p><strong>가격대:</strong> {restaurant['price']}</p>
        <p><strong>영업시간:</strong> {restaurant['hours']}</p>
        </div>
        """, unsafe_allow_html=True)

st.divider()
st.write("🍽️ 더 많은 맛집 정보를 추가하고 싶으시면 알려주세요! 인천 여행 즐겁게 하세요! 🎉")
