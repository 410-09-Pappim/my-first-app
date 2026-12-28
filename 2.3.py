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



import streamlit as st

st.set_page_config(
    page_title="ระบบตรวจสอบห้องเรียน",
    page_icon="🏫",
    layout="centered"
)

st.title("🏫 ระบบตรวจสอบห้องเรียน")
st.write("เลือกห้องเรียนที่ต้องการตรวจสอบ")

# รายการตรวจสอบของแต่ละห้อง
checklists = {
    "ห้อง 101": [
        "ตรวจสอบโต๊ะและเก้าอี้",
        "ตรวจสอบกระดานไวท์บอร์ด",
        "ตรวจสอบโปรเจคเตอร์",
        "ตรวจสอบไฟส่องสว่าง",
        "ตรวจสอบเครื่องปรับอากาศ",
        "ตรวจสอบความสะอาดของห้อง"
    ],

    "ห้อง 102": [
        "ตรวจสอบโต๊ะและเก้าอี้",
        "ตรวจสอบคอมพิวเตอร์",
        "ตรวจสอบโปรเจคเตอร์",
        "ตรวจสอบไฟส่องสว่าง",
        "ตรวจสอบเครื่องปรับอากาศ",
        "ตรวจสอบความสะอาดของห้อง"
    ],

    "ห้อง 103": [
        "ตรวจสอบโต๊ะและเก้าอี้",
        "ตรวจสอบกระดาน",
        "ตรวจสอบอุปกรณ์การเรียน",
        "ตรวจสอบไฟส่องสว่าง",
        "ตรวจสอบพัดลม",
        "ตรวจสอบความสะอาดของห้อง"
    ],

    "ห้อง 104": [
        "ตรวจสอบโต๊ะและเก้าอี้",
        "ตรวจสอบคอมพิวเตอร์",
        "ตรวจสอบอินเทอร์เน็ต",
        "ตรวจสอบไฟส่องสว่าง",
        "ตรวจสอบเครื่องปรับอากาศ",
        "ตรวจสอบความสะอาดของห้อง"
    ],

    "ห้อง 105": [
        "ตรวจสอบโต๊ะและเก้าอี้",
        "ตรวจสอบกระดานไวท์บอร์ด",
        "ตรวจสอบโปรเจคเตอร์",
        "ตรวจสอบไฟส่องสว่าง",
        "ตรวจสอบเครื่องปรับอากาศ",
        "ตรวจสอบความสะอาดของห้อง"
    ]
}

# Input: เลือกห้องเรียน
selected_room = st.selectbox(
    "เลือกห้องเรียน",
    list(checklists.keys())
)

# ปุ่มแสดงรายการ
if st.button("แสดงรายการตรวจสอบ"):
    st.session_state["room"] = selected_room
    st.session_state["show"] = True

# Output: แสดง Checklist
if st.session_state.get("show", False):

    room = st.session_state["room"]

    st.divider()
    st.subheader(f"📋 รายการตรวจสอบ {room}")

    if st.session_state.get("check_room") != room:
        st.session_state["check_room"] = room
        st.session_state["checked"] = {}

    items = checklists[room]

    st.write("กรุณาทำเครื่องหมายเมื่อดำเนินการตรวจสอบแล้ว")

    for i, item in enumerate(items):
        key = f"{room}_{i}"

        st.session_state["checked"][key] = st.checkbox(
            item,
            key=key
        )

    # สรุปผลการตรวจสอบ
    completed = sum(st.session_state["checked"].values())
    total = len(items)

    st.divider()
    st.write(f"ตรวจสอบแล้ว {completed} / {total} รายการ")

    st.progress(completed / total)

    if completed == total:
        st.success("ตรวจสอบครบทุกข้อแล้ว")
    else:
        st.warning("ยังมีรายการที่ต้องตรวจสอบ")
