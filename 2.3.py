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
from datetime import datetime

st.set_page_config(
    page_title="ระบบตรวจสอบห้องเรียน",
    page_icon="🏫",
    layout="centered"
)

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

# เตรียมข้อมูล
if "records" not in st.session_state:
    st.session_state.records = {}

if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_room" not in st.session_state:
    st.session_state.selected_room = "ห้อง 101"


# ==================================
# หน้าที่ 1 : หน้าหลัก Dashboard
# ==================================

if st.session_state.page == "home":

    st.title("🏫 ระบบตรวจสอบห้องเรียน")
    st.subheader("📊 ภาพรวมสถานะห้องเรียน")

    completed_rooms = sum(
        1 for room in checklists
        if st.session_state.records.get(room, {}).get("status") == "เรียบร้อย"
    )

    total_rooms = len(checklists)

    col1, col2 = st.columns(2)

    col1.metric("จำนวนห้องทั้งหมด", total_rooms)
    col2.metric("ตรวจสอบเรียบร้อย", completed_rooms)

    st.progress(completed_rooms / total_rooms)

    st.divider()

    st.subheader("📋 สรุปผลการตรวจสอบ")

    for room in checklists:

        record = st.session_state.records.get(room, {})

        if record.get("status") == "เรียบร้อย":
            st.success(
                f"✅ {room} : ดำเนินการเรียบร้อยแล้ว"
            )
            st.caption(
                f"เวลาบันทึก: {record['time']}"
            )
        else:
            st.warning(
                f"⏳ {room} : ยังดำเนินการไม่เรียบร้อย"
            )

    st.divider()

    if st.button(
        "🔍 เลือกห้องเรียนเพื่อตรวจสอบ",
        key="go_check"
    ):
        st.session_state.page = "check"
        st.rerun()


# ==================================
# หน้าที่ 2 : หน้าตรวจสอบห้องเรียน
# ==================================

elif st.session_state.page == "check":

    st.title("📋 ตรวจสอบห้องเรียน")

    # เลือกห้องเรียน
    room = st.selectbox(
        "เลือกห้องเรียน",
        list(checklists.keys()),
        key="room_select"
    )

    st.session_state.selected_room = room

    st.divider()

    st.subheader(f"รายการตรวจสอบ {room}")

    # โหลดสถานะเดิม
    saved = st.session_state.records.get(room, {})

    for i, item in enumerate(checklists[room]):

        key = f"check_{room}_{i}"

        if key not in st.session_state:
            st.session_state[key] = saved.get(item, False)

    # แสดง Checkbox
    for i, item in enumerate(checklists[room]):

        st.checkbox(
            item,
            key=f"check_{room}_{i}"
        )

    # ปุ่มบันทึกข้อมูล
    if st.button(
        "💾 บันทึกข้อมูล",
        type="primary",
        key="save_checklist"
    ):

        completed = [
            st.session_state[f"check_{room}_{i}"]
            for i in range(len(checklists[room]))
        ]

        # Decision
        if all(completed):

            st.session_state.records[room] = {
                "status": "เรียบร้อย",
                "time": datetime.now().strftime(
                    "%d/%m/%Y %H:%M:%S"
                ),
                "items": {
                    item: True
                    for item in checklists[room]
                }
            }

            st.success("บันทึกข้อมูลเรียบร้อยแล้ว!")

            # กลับหน้าหลัก
            st.session_state.page = "home"
            st.rerun()

        else:

            remaining = completed.count(False)

            st.error(
                f"ตรวจสอบไม่ครบ! "
                f"ยังเหลืออีก {remaining} รายการ"
            )

    st.divider()

    # ปุ่มกลับหน้าหลัก
    if st.button(
        "🏠 กลับหน้าหลัก",
        key="back_home"
    ):
        st.session_state.page = "home"
        st.rerun()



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





if st.button("แสดงรายการตรวจสอบ", key="show_button"):
    st.session_state["show"] = True

# ปุ่มบันทึกข้อมูล
if st.button(
    "💾 บันทึกข้อมูล",
    type="primary",
    key="save_button"
):
    st.success("บันทึกข้อมูลเรียบร้อยแล้ว")

# ปุ่มล้างข้อมูล
if st.button("ล้างข้อมูล", key="clear_button"):
    st.info("ล้างข้อมูลเรียบร้อยแล้ว")
