import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình trang
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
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
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}
hr {
    border-color: #c7d2fe;
}
</style>
""", unsafe_allow_html=True)

# 2. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm của 10 sinh viên.")

# 3. Tạo dữ liệu
data = {
    "Ho_ten": [
        "Nguyễn Văn An", "Trần Thị Bình", "Nguyễn Phương Chi", "Lê Minh Dũng",
        "Phạm Thu Hà", "Hoàng Thị Lan", "Đỗ Quang Minh", "Vũ Hải Nam",
        "Bùi Hoàng Phúc", "Đặng Thùy Trang"
    ],
    "Chuyen_can": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 6, 8, 7, 8, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 4. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 5. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. Bảng điểm
st.subheader("1. BẢNG ĐIỂM SINH VIÊN")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_diem, use_container_width=True, hide_index=True)

# 7. Thống kê
st.subheader("2. THỐNG KÊ KẾT QUẢ")
diem_tb = df["Tong_ket"].mean()
diem_max = df["Tong_ket"].max()
diem_min = df["Tong_ket"].min()
sv_max = df[df["Tong_ket"] == diem_max]["Ho_ten"].tolist()
sv_min = df[df["Tong_ket"] == diem_min]["Ho_ten"].tolist()
so_sv_dat = int((df["Tong_ket"] >= 5).sum())
tong_sv = len(df)

col1, col2, col3, col4 = st.columns(4)
cards = [
    (col1, "#dbeafe", "#93c5fd", "#2563eb", "#1e40af", "#1e3a8a", "📊 Điểm trung bình", f"{diem_tb:.2f}"),
    (col2, "#dcfce7", "#86efac", "#16a34a", "#166534", "#14532d", "🏆 Điểm cao nhất", f"{diem_max:.2f}"),
    (col3, "#fce7f3", "#f9a8d4", "#db2777", "#9d174d", "#831843", "📉 Điểm thấp nhất", f"{diem_min:.2f}"),
    (col4, "#ffedd5", "#fdba74", "#ea580c", "#9a3412", "#7c2d12", "🎓 Sinh viên đạt", f"{so_sv_dat}/{tong_sv}"),
]
for col, bg1, bg2, border, h_col, v_col, label, val in cards:
    with col:
        st.markdown(
            f"""
            <div style="background:linear-gradient(135deg,{bg1},{bg2});
            padding:22px;border-radius:15px;text-align:center;
            border-bottom:5px solid {border};">
                <h4 style="color:{h_col};">{label}</h4>
                <h1 style="color:{v_col};">{val}</h1>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("🏅 Sinh viên có điểm cao nhất:", ", ".join(sv_max))
st.write("📌 Sinh viên có điểm thấp nhất:", ", ".join(sv_min))

# 8. Tra cứu sinh viên
st.subheader("3. TRA CỨU ĐIỂM SINH VIÊN")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

st.markdown(f"### Thông tin: {sv['Ho_ten']}")
c1, c2, c3 = st.columns(3)
c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")

c4, c5 = st.columns(2)
c4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])

# 9. Biểu đồ
st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")
fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"], color="#4f46e5", edgecolor="#3730a3")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10.8)
ax.bar_label(bars, fmt="%.2f", padding=4)
plt.xticks(rotation=35, ha="right")
ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 10. Thông tin người tạo
st.divider()
st.caption("Người tạo ứng dụng: Phan Thị Như Ý")
st.caption("MSSV: 042308112288")
st.caption("Lớp: AI79")
