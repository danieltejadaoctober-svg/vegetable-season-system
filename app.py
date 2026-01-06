import streamlit as st

vegetables = [
    {"name": "Tomato", "variety": "Roma", "plant_season": "Dry", "days": 75},
    {"name": "Tomato", "variety": "Cherry", "plant_season": "Dry", "days": 65},
    {"name": "Eggplant", "variety": "Long Purple", "plant_season": "Dry", "days": 80},
    {"name": "Cabbage", "variety": "Green", "plant_season": "Rainy", "days": 90},
    {"name": "Okra", "variety": "Clemson", "plant_season": "Rainy", "days": 60},
    {"name": "Carrot", "variety": "Nantes", "plant_season": "Cool", "days": 70},
    {"name": "Lettuce", "variety": "Iceberg", "plant_season": "Cool", "days": 45}
]

def group_by_season(data):
    groups = {}
    for v in data:
        groups.setdefault(v["plant_season"], []).append(v)
    return groups

def radix_sort(data):
    arr = data[:]
    max_days = max(v["days"] for v in arr)
    place = 1
    while max_days // place > 0:
        buckets = [[] for _ in range(10)]
        for v in arr:
            buckets[(v["days"] // place) % 10].append(v)
        arr = [v for b in buckets for v in b]
        place *= 10
    return arr

st.title("🌱 Vegetable Planting & Harvest System")
st.write("Side-by-side season comparison")

groups = group_by_season(vegetables)
seasons = list(groups.keys())

col1, col2 = st.columns(2)
with col1:
    season1 = st.selectbox("Select Season 1", seasons)
with col2:
    season2 = st.selectbox("Select Season 2", seasons)

if st.button("Compare Seasons"):
    if season1 == season2:
        st.error("Please select two different seasons.")
    else:
        list1 = radix_sort(groups[season1])
        list2 = radix_sort(groups[season2])

        table = []
        max_len = max(len(list1), len(list2))
        for i in range(max_len):
            left = list1[i] if i < len(list1) else {}
            right = list2[i] if i < len(list2) else {}
            table.append({
                f"{season1} Vegetable": f"{left.get('name','')} ({left.get('variety','')})",
                f"{season1} Days": left.get("days",""),
                f"{season2} Vegetable": f"{right.get('name','')} ({right.get('variety','')})",
                f"{season2} Days": right.get("days","")
            })

        st.table(table)
