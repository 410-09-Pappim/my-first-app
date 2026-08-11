import streamlit as st

st.title("💪คำนวณค่าดัชนีมวลกาย BMI ️‍🔥")
st.markdown("# :red[💪คำนวณค่าดัชนีมวลกาย BMI ️‍🔥")
st.write("กรอกข้อมูลน้ำหนักและส่วนสูงของคุณ เพื่อเช็กสุขภาพเบื้องต้น")
weight = st.number_input("กรอกน้ำหนักของคุณ (กิโลกรัม):", min_value=1.0, value+1.0)
height_cm = st.number_input("กรอกส่วนสูงของคุณ (เซนติเมตร):", min_value=1.0, value+1.0)
height_m = height_cm / 100
bmi = weight / (height_m ** 2)
st.divider()
st.subheader(f"ค่า BMI ของคุณคือ: **{bmi:.2f}**")
