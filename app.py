import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

st.set_page_config(page_title="3D Heart Animation – AYS", layout="wide")

st.title("💖 Virtual Lab – Animasi Heart 3D dengan Tulisan AYS")
st.write("Eksplorasi bentuk hati (heart shape) 3D dengan animasi interaktif dan teks AYS di dalamnya.")

# =============================== PARAMETER ===============================
st.sidebar.header("Controls")

rotate_speed = st.sidebar.slider("Kecepatan Rotasi", 0.01, 0.2, 0.05)
scale = st.sidebar.slider("Ukuran Heart", 0.5, 3.0, 1.5)
elev = st.sidebar.slider("Ketinggian Kamera (elev)", 0, 90, 30)
azim = st.sidebar.slider("Sudut Kamera (azim)", 0, 360, 45)
color_choice = st.sidebar.color_picker("Warna Heart", "#FF4B4B")

# =============================== HEART FUNCTION ===============================
def heart_3d(t, z):
    x = 16 * np.sin(t)**3
    y = (13 * np.cos(t) 
         - 5 * np.cos(2*t) 
         - 2 * np.cos(3*t) 
         - np.cos(4*t))
    return x, y, z

# Generate data
t = np.linspace(0, 2*np.pi, 300)
z = np.linspace(-1, 1, 50)
T, Z = np.meshgrid(t, z)
X, Y, Z = heart_3d(T, Z)
X *= scale / 15
Y *= scale / 15

# =============================== ANIMASI ===============================
frame = st.slider("Frame Animasi", 0, 360, 0)
current_angle = frame * rotate_speed * 100

fig = plt.figure(figsize=(7, 7))
ax = fig.add_subplot(111, projection="3d")

# Rotasi
ax.view_init(elev=elev, azim=azim + current_angle)

# Plot Heart
ax.plot_surface(
    X, Y, Z,
    rstride=1, cstride=1,
    color=color_choice,
    alpha=0.8,
    linewidth=0
)

# Tambahkan teks AYS
ax.text(0, 0, 0, "AYS",
        color="white",
        fontsize=20,
        horizontalalignment='center',
        verticalalignment='center')

# Tampilan
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-1.5, 1.5)
ax.set_axis_off()

st.pyplot(fig)

st.info("Geser **Frame Animasi** untuk melihat hati berputar. Kamu juga bisa mengubah ukuran, warna, dan sudut kameranya!")

# =============================== AUTO ROTATE ===============================
if st.button("Putar Otomatis"):
    for i in range(360):
        st.experimental_rerun()
