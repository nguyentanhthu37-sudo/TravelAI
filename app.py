import streamlit as st

st.set_page_config(
    page_title="TravelAI",
    page_icon="🌏",
    layout="wide"
)

st.title("🌏 TravelAI")
st.subheader("Trợ lý tư vấn du lịch thông minh")
st.write("Khám phá chuyến đi phù hợp với ngân sách và sở thích của bạn.")

# Dữ liệu địa điểm mẫu
destinations = {
    "Đà Nẵng": [
        {"name": "Biển Mỹ Khê", "type": "Biển", "cost": 100000},
        {"name": "Bán đảo Sơn Trà", "type": "Thiên nhiên", "cost": 50000},
        {"name": "Ngũ Hành Sơn", "type": "Văn hóa", "cost": 40000},
        {"name": "Chợ Cồn", "type": "Ẩm thực", "cost": 150000},
        {"name": "Bà Nà Hills", "type": "Nghỉ dưỡng", "cost": 950000},
    ],
    "Đà Lạt": [
        {"name": "Hồ Xuân Hương", "type": "Thiên nhiên", "cost": 0},
        {"name": "Thung lũng Tình Yêu", "type": "Nghỉ dưỡng", "cost": 250000},
        {"name": "Chợ Đà Lạt", "type": "Ẩm thực", "cost": 100000},
        {"name": "Đồi chè Cầu Đất", "type": "Thiên nhiên", "cost": 50000},
    ],
    "Hội An": [
        {"name": "Phố cổ Hội An", "type": "Văn hóa", "cost": 120000},
        {"name": "Biển An Bàng", "type": "Biển", "cost": 50000},
        {"name": "Chợ Hội An", "type": "Ẩm thực", "cost": 100000},
    ],
    "Nha Trang": [
        {"name": "Biển Nha Trang", "type": "Biển", "cost": 0},
        {"name": "Tháp Bà Ponagar", "type": "Văn hóa", "cost": 30000},
        {"name": "Chợ Đầm", "type": "Ẩm thực", "cost": 100000},
    ]
}

st.divider()

st.header("✈️ Thông tin chuyến đi")

destination = st.selectbox(
    "Bạn muốn đi đâu?",
    list(destinations.keys())
)

days = st.number_input(
    "Số ngày du lịch",
    min_value=1,
    max_value=7,
    value=3
)

budget = st.number_input(
    "Ngân sách dự kiến (VNĐ)",
    min_value=500000,
    value=3000000,
    step=500000
)

interests = st.multiselect(
    "Bạn thích hoạt động nào?",
    ["Biển", "Thiên nhiên", "Ẩm thực", "Văn hóa", "Nghỉ dưỡng"]
)

if st.button("✨ TẠO LỊCH TRÌNH"):

    places = destinations[destination]

    # Chấm điểm theo sở thích
    recommendations = []

    for place in places:
        score = 0

        if place["type"] in interests:
            score += 2

        recommendations.append((score, place))

    recommendations.sort(
        key=lambda x: x[0],
        reverse=True
    )

    st.divider()
    st.header("🎯 Lịch trình gợi ý")

    selected = [
        place for score, place in recommendations
        if score > 0
    ]

    if not selected:
        selected = places

    for day in range(int(days)):
        st.subheader(f"📅 Ngày {day + 1}")

        place = selected[day % len(selected)]

        st.write(f"📍 {place['name']}")
        st.write(f"Loại hình: {place['type']}")
        st.write(f"Chi phí tham khảo: {place['cost']:,} VNĐ")

    st.success("Đã tạo lịch trình theo sở thích của bạn!")
