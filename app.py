import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
data = {
    "Họ và tên": ["An", "Bình", "Cường", "Dung", "Minh", "Hoàng", "Hoà", "Kim", "Phát", "Thọ"],
    "Điểm chuyên cần": [9, 3, 5, 6, 9.5, 8, 7, 5, 6, 9],
    "Điểm giữa kì": [6, 8, 4, 8.5, 9, 8, 5, 2, 7, 9],
    "Điểm cuối kì": [7, 9, 4, 8, 9, 9.5, 7, 9, 4, 8]
}
df = pd.DataFrame(data)
df.index = range(1, 11)
diem_chuyen_can = df["Điểm chuyên cần"] * 0.2
diem_giua_ki = df["Điểm giữa kì"] * 0.3
diem_cuoi_ki = df["Điểm cuối kì"] * 0.5
df["Tong_ket"] = (diem_chuyen_can + diem_giua_ki + diem_cuoi_ki).round(2)

dieu_kien = [
    df["Tong_ket"] >= 8.5,
    (df["Tong_ket"] >= 7.0) & (df["Tong_ket"] < 8.5),
    (df["Tong_ket"] >= 5.0) & (df["Tong_ket"] < 7.0),
    df["Tong_ket"] <5.0
]
xep_loai = ["Giỏi", "Khá", "Trung bình", "Yếu"]
df["Xep_loai"] = np.select(dieu_kien, xep_loai, default="Yếu")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >=5.0).sum()

st.dataframe(df)
st.write(f"Điểm tổng kết trung bình của lớp: {diem_tb:.2f}")
st.write(f"Sinh viên có điểm cao nhất: {sv_cao_nhat['Họ và tên']} ({sv_cao_nhat['Tong_ket']}) điểm)")
st.write(f"Sinh viên có điểm thấp nhất: {sv_thap_nhat['Họ và tên']} ({sv_thap_nhat['Tong_ket']}) điểm)")
st.write(f"Số sinh viên đạt: {so_sv_dat}")
ten_sv = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv_chon = df[df["Họ và tên"] == ten_sv].iloc[0]
st.write("Điểm chuyên cần:", sv_chon["Điểm chuyên cần"])
st.write("Điểm giữa kì:", sv_chon["Điểm giữa kì"])
st.write("Điểm cuối kì:", sv_chon["Điểm cuối kì"])
st.write("Điểm tổng kết:", sv_chon["Tong_ket"])
st.write("Xếp loại:", sv_chon["Xep_loai"])
fig, ax = plt.subplots()
ax.barh(df["Họ và tên"], df["Tổng kết"])
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
st.invert_yaxis()
st.pyplot(fig)
st.caption("Nguyễn Thị Khánh Băng - MSSV: 045308003227")


