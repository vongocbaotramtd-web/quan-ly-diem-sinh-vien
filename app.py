
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CAU HINH TRANG WEB
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

# 2. TAO DU LIEU
data = {
    'Ho_ten': [
        'Nguyen Van An',
        'Tran Thi Binh',
        'Le Minh Chi',
        'Pham Quoc Dung',
        'Hoang Ngoc Ha',
        'Vo Thanh Lan',
        'Nguyen Duc Minh',
        'Tran Hoang Nam',
        'Le Gia Phuc',
        'Pham Minh Trang'
    ],
    'Chuyen_can': [9, 8, 10, 7, 9, 8, 10, 7, 9, 10],
    'Giua_ky': [8, 7, 9, 8, 7, 6, 9, 8, 8, 9],
    'Cuoi_ky': [9, 8, 8, 9, 8, 7, 9, 7, 8, 10]
}

df = pd.DataFrame(data)

# 3. TINH DIEM TONG KET
df['Tong_ket'] = (
    df['Chuyen_can'] * 0.2
    + df['Giua_ky'] * 0.3
    + df['Cuoi_ky'] * 0.5
).round(2)

# 4. XEP LOAI SINH VIEN
def xep_loai(diem):
    if diem >= 8.5:
        return 'Gioi'
    elif diem >= 7:
        return 'Kha'
    elif diem >= 5:
        return 'Trung binh'
    else:
        return 'Yeu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# 5. TIEU DE
st.title("QUAN LY DIEM SINH VIEN")
st.write("Ung dung quan ly diem sinh vien")

st.divider()

# 6. BANG DIEM
st.header("1. Bang diem sinh vien")

st.dataframe(df, use_container_width=True)

# 7. THONG KE
st.header("2. Thong ke ket qua")

diem_tb = df['Tong_ket'].mean()
sv_cao = df.loc[df['Tong_ket'].idxmax()]
sv_thap = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Diem trung binh", round(diem_tb, 2))
col2.metric("So sinh vien dat", int(so_sv_dat))
col3.metric("Tong so sinh vien", len(df))

st.write(
    "Sinh vien cao nhat:",
    sv_cao['Ho_ten'],
    "-",
    sv_cao['Tong_ket']
)

st.write(
    "Sinh vien thap nhat:",
    sv_thap['Ho_ten'],
    "-",
    sv_thap['Tong_ket']
)

st.divider()

# 8. CHON SINH VIEN
st.header("3. Tra cuu sinh vien")

ten_sv = st.selectbox(
    "Chon sinh vien",
    df['Ho_ten']
)

sv = df[df['Ho_ten'] == ten_sv].iloc[0]

st.write("Thong tin sinh vien:", ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyen can", sv['Chuyen_can'])
col2.metric("Giua ky", sv['Giua_ky'])
col3.metric("Cuoi ky", sv['Cuoi_ky'])

st.write("Diem tong ket:", sv['Tong_ket'])
st.write("Xep loai:", sv['Xep_loai'])

st.divider()

# 9. BIEU DO
st.header("4. Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df['Ho_ten'], df['Tong_ket'])

ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_title("BIEU DO DIEM TONG KET")

ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)

st.pyplot(fig)

plt.close(fig)

# 10. THONG TIN NGUOI TAO
st.divider()

st.caption("Nguoi tao ung dung: Vo Ngoc Bao Tram")
st.caption("MSSV: [051308011871]")
