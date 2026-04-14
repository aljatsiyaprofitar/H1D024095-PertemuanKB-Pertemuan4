import tkinter as tk
from tkinter import messagebox

penyakit_list = [
    "RAM Rusak",
    "Power Supply Lemah",
    "Overheat Prosesor",
    "VGA Bermasalah",
    "Hardisk Corrupt"
]

gejala = {
    "RAM Rusak": ["beep", "tidak_tampil"],
    "Power Supply Lemah": ["mati_mendadak", "restart"],
    "Overheat Prosesor": ["panas", "kipas_berisik"],
    "VGA Bermasalah": ["layar_bergaris", "tidak_tampil"],
    "Hardisk Corrupt": ["boot_lama", "blue_screen"]
}

pertanyaan = {
    "beep": "Apakah komputer berbunyi beep?",
    "tidak_tampil": "Apakah layar tidak tampil?",
    "mati_mendadak": "Apakah komputer sering mati mendadak?",
    "restart": "Apakah komputer sering restart sendiri?",
    "panas": "Apakah komputer terasa sangat panas?",
    "kipas_berisik": "Apakah kipas sangat berisik?",
    "layar_bergaris": "Apakah layar bergaris?",
    "boot_lama": "Apakah booting sangat lama?",
    "blue_screen": "Apakah sering muncul blue screen?"
}


index_penyakit = 0
index_gejala = -1
current_penyakit = ""
current_gejala = ""

gejala_pos = set()
gejala_neg = set()

def mulai_diagnosa():
    global index_penyakit, index_gejala, gejala_pos, gejala_neg
    
    gejala_pos.clear()
    gejala_neg.clear()
    
    index_penyakit = 0
    index_gejala = -1
    
    btn_yes.config(state=tk.NORMAL)
    btn_no.config(state=tk.NORMAL)
    btn_start.config(state=tk.DISABLED)
    
    pertanyaan_selanjutnya()

def pertanyaan_selanjutnya(ganti_penyakit=False):
    global index_penyakit, index_gejala
    global current_penyakit, current_gejala

    if ganti_penyakit:
        index_penyakit += 1
        index_gejala = -1

    if index_penyakit >= len(penyakit_list):
        hasil_diagnosa()
        return

    current_penyakit = penyakit_list[index_penyakit]
    index_gejala += 1

    if index_gejala >= len(gejala[current_penyakit]):
        hasil_diagnosa(current_penyakit)
        return

    current_gejala = gejala[current_penyakit][index_gejala]

    # Jika sudah dijawab sebelumnya
    if current_gejala in gejala_pos:
        pertanyaan_selanjutnya()
        return
    elif current_gejala in gejala_neg:
        pertanyaan_selanjutnya(True)
        return

    tampilkan_pertanyaan(pertanyaan[current_gejala])

def tampilkan_pertanyaan(text):
    text_box.config(state=tk.NORMAL)
    text_box.delete(1.0, tk.END)
    text_box.insert(tk.END, text)
    text_box.config(state=tk.DISABLED)

def jawaban(jwb):
    global current_gejala

    if jwb:
        gejala_pos.add(current_gejala)
        pertanyaan_selanjutnya()
    else:
        gejala_neg.add(current_gejala)
        pertanyaan_selanjutnya(True)

def hasil_diagnosa(hasil=None):
    if hasil:
        solusi = get_solusi(hasil)
        messagebox.showinfo("Hasil Diagnosa", f"{hasil}\nSolusi: {solusi}")
    else:
        messagebox.showinfo("Hasil Diagnosa", "Tidak terdeteksi kerusakan")

    btn_yes.config(state=tk.DISABLED)
    btn_no.config(state=tk.DISABLED)
    btn_start.config(state=tk.NORMAL)

def get_solusi(p):
    solusi = {
        "RAM Rusak": "Bersihkan pin RAM atau ganti RAM.",
        "Power Supply Lemah": "Ganti power supply.",
        "Overheat Prosesor": "Bersihkan kipas dan ganti thermal paste.",
        "VGA Bermasalah": "Cek atau ganti VGA.",
        "Hardisk Corrupt": "Scan disk atau ganti hardisk."
    }
    return solusi.get(p, "-")

root = tk.Tk()
root.title("Sistem Pakar Diagnosa Komputer")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

label = tk.Label(frame, text="Diagnosa Kerusakan Komputer", font=("Arial", 14))
label.pack()

text_box = tk.Text(frame, height=3, width=40, state=tk.DISABLED)
text_box.pack(pady=10)

btn_yes = tk.Button(frame, text="Ya", width=10, state=tk.DISABLED, command=lambda: jawaban(True))
btn_yes.pack(side=tk.LEFT, padx=5)

btn_no = tk.Button(frame, text="Tidak", width=10, state=tk.DISABLED, command=lambda: jawaban(False))
btn_no.pack(side=tk.LEFT, padx=5)

btn_start = tk.Button(frame, text="Mulai Diagnosa", command=mulai_diagnosa)
btn_start.pack(pady=10)

root.mainloop()