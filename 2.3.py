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




import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="ระบบตรวจสอบห้องเรียน",
    page_icon="🏫"
)

st.title("🏫 ระบบตรวจสอบห้องเรียน")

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
    ]
}

# เก็บข้อมูลผลการตรวจสอบ
if "records" not in st.session_state:
    st.session_state.records = {}

if "current_room" not in st.session_state:
    st.session_state.current_room = None

# เลือกห้องเรียน
room = st.selectbox(
    "เลือกห้องเรียน",
    list(checklists.keys())
)

# เมื่อเปลี่ยนห้อง ให้โหลดข้อมูลของห้องนั้น
if st.session_state.current_room != room:
    st.session_state.current_room = room

    saved = st.session_state.records.get(room, {})

    for i, item in enumerate(checklists[room]):
        st.session_state[f"check_{room}_{i}"] = saved.get(item, False)

st.divider()

st.subheader(f"📋 รายการตรวจสอบ {room}")
st.write("กรุณาติ๊กถูกเมื่อดำเนินการตรวจสอบเรียบร้อยแล้ว")

# แสดง Checkbox
for i, item in enumerate(checklists[room]):
    st.checkbox(
        item,
        key=f"check_{room}_{i}"
    )

st.divider()

# ปุ่มบันทึกข้อมูล
if st.button("💾 บันทึกข้อมูล", type="primary"):

    result = {}

    for i, item in enumerate(checklists[room]):
        result[item] = st.session_state[
            f"check_{room}_{i}"
        ]

    # บันทึกข้อมูลลง Session State
    st.session_state.records[room] = result

    st.session_state.records[room + "_time"] = (
        datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    )

    st.success("บันทึกข้อมูลเรียบร้อยแล้ว!")

# แสดงผลสรุป
st.divider()
st.subheader("📊 สรุปผลการตรวจสอบ")

saved_data = st.session_state.records.get(room, {})

if saved_data:
    completed = sum(saved_data.values())
    total = len(checklists[room])

    st.write(f"ห้องเรียน: {room}")
    st.write(f"ตรวจสอบแล้ว: {completed}/{total} รายการ")

    st.progress(completed / total)

    if completed == total:
        st.success("ตรวจสอบครบทุกข้อแล้ว")
    else:
        st.warning("ยังมีรายการที่ไม่ได้ตรวจสอบ")

    st.write(
        "เวลาบันทึก:",
        st.session_state.records.get(room + "_time", "-")
    )
else:
    st.info("ยังไม่มีข้อมูลที่บันทึก")





# ปุ่มบันทึกข้อมูล
if st.button("💾 บันทึกข้อมูล", type="primary"):

    # ตรวจสอบ Checkbox ทุกข้อ
    completed = []

    for i, item in enumerate(checklists[room]):
        status = st.session_state[
            f"check_{room}_{i}"
        ]
        completed.append(status)

    # Decision: ตรวจสอบว่าติ๊กครบหรือไม่
    if all(completed):

        # YES: ติ๊กครบทุกข้อ
        result = {}

        for i, item in enumerate(checklists[room]):
            result[item] = True

        st.session_state.records[room] = result

        from datetime import datetime

        st.session_state.records[room + "_time"] = (
            datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        )

        st.success("✅ ตรวจสอบครบทุกข้อ!")
        st.success("บันทึกข้อมูลเรียบร้อยแล้ว")

    else:

        # NO: ติ๊กไม่ครบ
        remaining = completed.count(False)

        st.error(
            f"❌ ยังตรวจสอบไม่ครบ "
            f"เหลืออีก {remaining} รายการ"
        )

        # แสดงรายการที่ยังไม่ได้ตรวจสอบ
        st.warning("รายการที่ยังไม่ได้ตรวจสอบ")

        for i, item in enumerate(checklists[room]):
            if not completed[i]:
                st.write(f"☐ {item}")
