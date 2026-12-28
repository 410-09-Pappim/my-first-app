import streamlit as st

# ตั้งค่าหน้าเว็บไซต์
st.set_page_config(
    page_title="ระบบตรวจสอบห้องเรียน",
    page_icon="🏫",
    layout="centered"
)

# หัวข้อ
st.title("🏫 ระบบตรวจสอบห้องเรียน")
st.write("กรุณาเลือกห้องเรียนที่ต้องการตรวจสอบ")

# รายชื่อห้องเรียน
rooms = [
    "ห้อง 101",
    "ห้อง 102",
    "ห้อง 103",
    "ห้อง 104",
    "ห้อง 105"
]

# Input: เลือกห้องเรียน
selected_room = st.radio(
    "เลือกห้องเรียน",
    rooms
)

# ปุ่มตรวจสอบ
if st.button("ตรวจสอบห้องเรียน"):
    st.success(f"คุณเลือกตรวจสอบ {selected_room}")
