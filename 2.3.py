
import tkinter as tk
from tkinter import messagebox

# สร้างหน้าต่างหลัก
window = tk.Tk()
window.title("ระบบตรวจสอบห้องเรียน")
window.geometry("400x350")

# หัวข้อ
title = tk.Label(
    window,
    text="กรุณาเลือกห้องเรียนที่ต้องการตรวจสอบ",
    font=("Arial", 14, "bold")
)
title.pack(pady=20)

# ตัวแปรเก็บห้องเรียนที่เลือก
selected_room = tk.StringVar(value="")

# รายชื่อห้องเรียน
rooms = ["ห้อง 101", "ห้อง 102", "ห้อง 103",
         "ห้อง 104", "ห้อง 105"]

# สร้างปุ่มเลือกห้องเรียน
for room in rooms:
    tk.Radiobutton(
        window,
        text=room,
        variable=selected_room,
        value=room,
        font=("Arial", 12)
    ).pack(anchor="w", padx=120)

# ฟังก์ชันตรวจสอบห้องเรียน
def check_room():
    room = selected_room.get()

    if room == "":
        messagebox.showwarning(
            "แจ้งเตือน",
            "กรุณาเลือกห้องเรียนก่อน"
        )
    else:
        messagebox.showinfo(
            "ผลการเลือก",
            f"คุณเลือกตรวจสอบ {room}"
        )

# ปุ่มยืนยัน
tk.Button(
    window,
    text="ตรวจสอบห้องเรียน",
    command=check_room,
    bg="lightblue",
    font=("Arial", 12)
).pack(pady=20)

# เริ่มต้นโปรแกรม
window.mainloop()
