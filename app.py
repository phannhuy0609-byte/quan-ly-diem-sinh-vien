
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cau hinh trang
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eff6ff, #f5f3ff);
}

h1 {
    color: #1e3a8a !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #3730a3 !important;
}

/* Màu sắc cho 4 ô thống kê */
div[data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetric"] {
    background: #dbeafe;
    border: 1px solid #60a5fa;
    padding: 20px;
    border-radius: 15px;
}

div[data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"] {
    background: #dcfce7;
    border: 1px solid #4ade80;
    padding: 20px;
    border-radius: 15px;
}

div[data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"] {
    background: #fee2e2;
    border: 1px solid #f87171;
    padding: 20px;
    border-radius: 15px;
}

div[data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {
    background: #fef3c7;
    border: 1px solid #fbbf24;
    padding: 20px;
    border-radius: 15px;
}
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

.stButton button {
    background: #4f46e5;
    color: white;
    border-radius: 10px;
    border: none;
}

hr {
    border-color: #c7d2fe;
}
</style>
""", unsafe_allow_html=True)

# 2. Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm của 10 sinh viên.")

# 3. Tao du lieu
data = {
   "Ho_ten": [
    "Nguyễn Văn An",
    "Trần Thị Bình",
    "Nguyễn Phương Chi",
    "Lê Minh Dũng",
    "Phạm Thu Hà",
    "Hoàng Thị Lan",
    "Đỗ Quang Minh",
    "Vũ Hải Nam",
    "Bùi Hoàng Phúc",
    "Đặng Thùy Trang"
],
    "Chuyen_can": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 6, 8, 7, 8, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 4. Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 5. Xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. Hien thi bang diem
st.subheader("1. BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    bang_diem,
    use_container_width=True,
    hide_index=True
)

# 7. Thong ke
st.subheader("2. THỐNG KÊ KẾT QUẢ")

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_max['Tong_ket']:.2f}")
col3.metric("Điểm thấp nhất", f"{sv_min['Tong_ket']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("Sinh viên cao nhất:", sv_max["Ho_ten"])
st.write("Sinh viên thấp nhất:", sv_min["Ho_ten"])

# 8. Chon sinh vien
st.subheader("3. TRA CỨU ĐIỂM SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"].tolist()
)

sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

st.markdown(f"### Thông tin: {sv['Ho_ten']}")

c1, c2, c3 = st.columns(3)

c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")

c4, c5 = st.columns(2)

c4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#dbeafe,#93c5fd);
    padding:22px;border-radius:15px;text-align:center;
    border-bottom:5px solid #2563eb;">
        <h4 style="color:#1e40af;">📊 Điểm trung bình</h4>
        <h1 style="color:#1e3a8a;">{diem_tb:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#dcfce7,#86efac);
    padding:22px;border-radius:15px;text-align:center;
    border-bottom:5px solid #16a34a;">
        <h4 style="color:#166534;">🏆 Điểm cao nhất</h4>
        <h1 style="color:#14532d;">{sv_max['Tong_ket']:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#fce7f3,#f9a8d4);
    padding:22px;border-radius:15px;text-align:center;
    border-bottom:5px solid #db2777;">
        <h4 style="color:#9d174d;">📉 Điểm thấp nhất</h4>
        <h1 style="color:#831843;">{sv_min['Tong_ket']:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#ffedd5,#fdba74);
    padding:22px;border-radius:15px;text-align:center;
    border-bottom:5px solid #ea580c;">
        <h4 style="color:#9a3412;">🎓 Sinh viên đạt</h4>
        <h1 style="color:#7c2d12;">{so_sv_dat}/10</h1>
    </div>
    """, unsafe_allow_html=True)

st.write("🏅 Sinh viên có điểm cao nhất:", sv_max["Ho_ten"])
st.write("📌 Sinh viên có điểm thấp nhất:", sv_min["Ho_ten"])
# 9. Bieu do
st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(12, 6))

bars = ax.bar(
    df["Ho_ten"],
    df["Tong_ket"],
    color="#4f46e5",
    edgecolor="#3730a3"
)

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

ax.bar_label(bars, fmt="%.2f", padding=4)

plt.xticks(rotation=35, ha="right")
ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 10. Thong tin nguoi tao
st.divider()
st.caption("Người tạo ứng dụng:Phan Thị Như Ý")
st.caption("MSSV: 042308112288")
st.caption("Lớp: AI79")
