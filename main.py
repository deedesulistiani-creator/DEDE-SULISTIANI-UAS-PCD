import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

import cv2
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# MEMBUAT WINDOW
# ==========================
foto_asli = None
foto_hasil = None
path_gambar = ""

root = tk.Tk()
root.title("🌸 BloomVision")
root.geometry("1100x780")
root.configure(bg="#EAF6FF")

# ==========================
# LOAD GAMBAR
# ==========================

def load_gambar():

    global foto_asli
    global path_gambar

    path = filedialog.askopenfilename(
        title="Pilih Gambar Bunga",
        filetypes=[("Image Files","*.jpg *.jpeg *.png *.bmp")]
    )

    if path:

        path_gambar = path

        img = Image.open(path)

        img = img.resize((330,270))

        foto_asli = ImageTk.PhotoImage(img)

        label_asli.config(image=foto_asli)

        label_asli.image = foto_asli


# ==========================
# FUNGSI GAUSSIAN BLUR
# ==========================

def gaussian_blur():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    blur = cv2.GaussianBlur(img,(11,11),0)

    blur = cv2.cvtColor(blur,cv2.COLOR_BGR2RGB)

    blur = Image.fromarray(blur)

    blur = blur.resize((330,270))

    foto_hasil = ImageTk.PhotoImage(blur)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil
# ==========================
# GAUSSIAN BLUR
# ==========================

def gaussian_blur():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    blur = cv2.GaussianBlur(img, (11,11), 0)

    blur = cv2.cvtColor(blur, cv2.COLOR_BGR2RGB)

    blur = Image.fromarray(blur)
    blur = blur.resize((300,250))

    foto_hasil = ImageTk.PhotoImage(blur)

    label_hasil.config(image=foto_hasil)
    label_hasil.image = foto_hasil
# ==========================
# SHARPEN
# ==========================

def sharpen():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    kernel = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0]
    ])

    hasil = cv2.filter2D(img,-1,kernel)

    hasil = cv2.cvtColor(hasil,cv2.COLOR_BGR2RGB)

    hasil = Image.fromarray(hasil)
    hasil = hasil.resize((300,250))

    foto_hasil = ImageTk.PhotoImage(hasil)

    label_hasil.config(image=foto_hasil)
    label_hasil.image = foto_hasil

# ==========================
# FUNGSI SHARPEN
# ==========================

def sharpen():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    kernel = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0]
    ])

    hasil = cv2.filter2D(img,-1,kernel)

    hasil = cv2.cvtColor(hasil,cv2.COLOR_BGR2RGB)

    hasil = Image.fromarray(hasil)

    hasil = hasil.resize((330,270))

    foto_hasil = ImageTk.PhotoImage(hasil)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# HISTOGRAM
# ==========================

def histogram():

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    plt.figure("Histogram")

    plt.hist(gray.ravel(),256,[0,256])

    plt.title("Histogram Intensitas")

    plt.xlabel("Pixel")

    plt.ylabel("Jumlah")

    plt.show()

# ==========================
# FUNGSI HISTOGRAM
# ==========================

def histogram():

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    plt.figure("Histogram Bunga")

    plt.hist(gray.ravel(),256,[0,256])

    plt.title("Histogram Citra Bunga")

    plt.xlabel("Intensitas")

    plt.ylabel("Jumlah Pixel")

    plt.show()

# ==========================
# THRESHOLD
# ==========================

def threshold():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)

    thresh = Image.fromarray(thresh)

    thresh = thresh.resize((300,250))

    foto_hasil = ImageTk.PhotoImage(thresh)

    label_hasil.config(image=foto_hasil)
    label_hasil.image = foto_hasil

# ==========================
# FUNGSI THRESHOLD
# ==========================

def threshold():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY
    )

    thresh = Image.fromarray(thresh)

    thresh = thresh.resize((330,270))

    foto_hasil = ImageTk.PhotoImage(thresh)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# MORPHOLOGY
# ==========================

def morphology():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)

    kernel = np.ones((5,5),np.uint8)

    morph = cv2.morphologyEx(
        thresh,
        cv2.MORPH_OPEN,
        kernel
    )

    morph = Image.fromarray(morph)

    morph = morph.resize((300,250))

    foto_hasil = ImageTk.PhotoImage(morph)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# FUNGSI MORPHOLOGY
# ==========================

def morphology():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)

    kernel = np.ones((5,5),np.uint8)

    morph = cv2.morphologyEx(
        thresh,
        cv2.MORPH_OPEN,
        kernel
    )

    morph = Image.fromarray(morph)

    morph = morph.resize((330,270))

    foto_hasil = ImageTk.PhotoImage(morph)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# SEGMENTASI
# ==========================

def segmentasi():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower = np.array([0,40,40])

    upper = np.array([179,255,255])

    mask = cv2.inRange(hsv,lower,upper)

    hasil = cv2.bitwise_and(img,img,mask=mask)

    hasil = cv2.cvtColor(hasil,cv2.COLOR_BGR2RGB)

    hasil = Image.fromarray(hasil)

    hasil = hasil.resize((300,250))

    foto_hasil = ImageTk.PhotoImage(hasil)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# EKSTRAKSI FITUR
# ==========================

def ekstraksi_fitur():

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if len(contours) == 0:
        hasil.config(text="Tidak ada objek ditemukan")
        return

    c = max(contours, key=cv2.contourArea)

    area = cv2.contourArea(c)

    x, y, w, h = cv2.boundingRect(c)
    aspect_ratio = w / h

    hasil.config(
       
    text=f"""🌸 Informasi Bunga

Luas Area : {int(area)} pixel
Lebar     : {w} pixel
Tinggi    : {h} pixel
Rasio     : {aspect_ratio:.2f}
"""
)

# ==========================
# PREDIKSI BUNGA
# ==========================

def prediksi():

    if path_gambar == "":
        return

    nama = path_gambar.lower()

    if "mawar" in nama:
        bunga = "🌹 Mawar"

    elif "melati" in nama:
        bunga = "🤍 Melati"

    elif "matahari" in nama:
        bunga = "🌻 Matahari"

    elif "anggrek" in nama:
        bunga = "🪷 Anggrek"

    else:
        bunga = "❓ Tidak Dikenal"

    hasil.config(
        text=f"🌸 Hasil Prediksi : {bunga}"
    )

# ==========================
# FUNGSI SEGMENTASI
# ==========================

def segmentasi():

    global foto_hasil

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

    lower = np.array([0,40,40])
    upper = np.array([179,255,255])

    mask = cv2.inRange(hsv,lower,upper)

    hasil = cv2.bitwise_and(img,img,mask=mask)

    hasil = cv2.cvtColor(hasil,cv2.COLOR_BGR2RGB)

    hasil = Image.fromarray(hasil)

    hasil = hasil.resize((330,270))

    foto_hasil = ImageTk.PhotoImage(hasil)

    label_hasil.config(image=foto_hasil)

    label_hasil.image = foto_hasil

# ==========================
# EKSTRAKSI FITUR
# ==========================

def ekstraksi_fitur():

    if path_gambar == "":
        return

    img = cv2.imread(path_gambar)

    rata = cv2.mean(img)

    pesan = f"""
Rata-rata Warna

B = {rata[0]:.1f}

G = {rata[1]:.1f}

R = {rata[2]:.1f}
"""

    hasil.config(
        text=pesan
    )

# ==========================
# PREDIKSI BUNGA
# ==========================

def prediksi():

    if path_gambar == "":
        return

    nama = path_gambar.lower()

    if "mawar" in nama:
        bunga = "🌹 Mawar"

    elif "melati" in nama:
        bunga = "🤍 Melati"

    elif "matahari" in nama:
        bunga = "🌻 Bunga Matahari"

    elif "anggrek" in nama:
        bunga = "🪷 Anggrek"

    else:
        bunga = "❓ Tidak Dikenal"

    hasil.config(
        text=f"🌸 Jenis Bunga : {bunga}"
    )



# ==========================
# HEADER
# ==========================
header = tk.Frame(
    root,
    bg="#87CEFA",
    height=90
)

header.pack(fill="x")

judul = tk.Label(
    header,
    text="🌸 BLOOMVISION 🌸",
    font=("Segoe UI", 24, "bold"),
    bg="#87CEFA",
    fg="white"
)

judul.pack(pady=(12,0))

subjudul = tk.Label(
    header,
    text="Flower Recognition with Digital Image Processing",
    font=("Segoe UI",12),
    bg="#87CEFA",
    fg="white"
)

subjudul.pack()

# ==========================
# AREA GAMBAR
# ==========================
frame_gambar = tk.Frame(
    root,
    bg="#EAF6FF"
)

frame_gambar.pack(pady=25)

gambar_asli = tk.LabelFrame(
    frame_gambar,
    text="🌼 Gambar Asli",
    width=380,
    height=320,
    bg="white",
    font=("Segoe UI",11,"bold")
)
 
gambar_asli.grid(row=0,column=0,padx=25)

gambar_hasil = tk.LabelFrame(
    frame_gambar,
    text="✨ Hasil Pengolahan",
    width=380,
    height=320,
    bg="white",
    font=("Segoe UI",11,"bold")
)

gambar_hasil.grid(row=0,column=1,padx=25)

gambar_asli.grid_propagate(False)
gambar_hasil.grid_propagate(False)

label_asli = tk.Label(gambar_asli,bg="white")
label_asli.place(relx=0.5,rely=0.5,anchor="center")

label_hasil = tk.Label(gambar_hasil,bg="white")
label_hasil.place(relx=0.5,rely=0.5,anchor="center")

# ==========================
# TOMBOL
# ==========================
frame_tombol = tk.Frame(
    root,
    bg="#EAF6FF"
)

frame_tombol.pack(pady=20)

warna="#A7D8FF"

# Baris 1
tk.Button(
    frame_tombol,
    text="📂 Load Gambar",
    bg=warna,
    width=18,
    command=load_gambar
).grid(row=0,column=0,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="🌫 Gaussian Blur",
    width=18,
    bg=warna,
    command=gaussian_blur
).grid(row=0,column=1,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Gaussian Blur",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=gaussian_blur
).grid(row=0,column=1,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="Sharpen",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=sharpen
).grid(row=0,column=2,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="✨ Sharpen",
    width=18,
    bg=warna,
    command=sharpen
).grid(row=0,column=2,padx=8,pady=8)

# Baris 2
tk.Button(
    frame_tombol,
    text="📊 Histogram",
    width=18,
    bg=warna,
    command=histogram
).grid(row=1,column=0,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Histogram",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=histogram
).grid(row=1,column=0,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="⚫ Threshold",
    width=18,
    bg=warna,
    command=threshold
).grid(row=1,column=1,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Threshold",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=threshold
).grid(row=1,column=1,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="🟢 Morphology",
    width=18,
    bg=warna,
    command=morphology
).grid(row=1,column=2,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Morphology",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=morphology
).grid(row=1,column=2,padx=8,pady=8)

# Baris 3
tk.Button(
    frame_tombol,
    text="🌸 Segmentasi",
    width=18,
    bg=warna,
    command=segmentasi
).grid(row=2,column=0,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Segmentasi",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=segmentasi
).grid(row=2,column=0,padx=8,pady=8)


tk.Button(
    frame_tombol,
    text="📐 Ekstraksi Fitur",
    width=18,
    bg=warna,
    command=ekstraksi_fitur
).grid(row=2,column=1,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Ekstraksi Fitur",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=ekstraksi_fitur
).grid(row=2,column=1,padx=8,pady=8)

tk.Button(
    frame_tombol,
    text="🤖 Prediksi",
    width=18,
    bg=warna,
    command=prediksi
).grid(row=2,column=2,padx=8,pady=8)
tk.Button(
    frame_tombol,
    text="Prediksi",
    bg="#7EC8E3",
    fg="white",
    font=("Segoe UI",10,"bold"),
    width=18,
    command=prediksi
).grid(row=2,column=2,padx=8,pady=8)

hasil = tk.Label(
    root,
    text="🌸 Informasi Bunga",
    font=("Arial",13,"bold"),
    bg="#EAF7FF",
    fg="#1565C0",
    width=120,
    anchor="w",
    justify="left"
)

hasil.pack(fill="x", padx=20, pady=20)

root.mainloop()