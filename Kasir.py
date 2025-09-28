# # # import datetime

# # # # List untuk menyimpan item belanja
# # # items = []

# # # # Fungsi untuk menambahkan item
# # # def tambah_item():
# # #     nama = input("Nama barang: ")
# # #     harga = float(input("Harga satuan (Rp): "))
# # #     jumlah = int(input("Jumlah: "))
# # #     total = harga * jumlah
# # #     items.append({"nama": nama, "harga": harga, "jumlah": jumlah, "total": total})

# # # # Fungsi untuk menampilkan struk
# # # def tampilkan_struk():
# # #     print("\n=== STRUK PEMBELIAN ===")
# # #     print("Tanggal:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
# # #     print("----------------------------")
# # #     total_bayar = 0
# # #     for item in items:
# # #         print(f"{item['nama']} x{item['jumlah']} = Rp{item['total']:.2f}")
# # #         total_bayar += item['total']
# # #     print("----------------------------")
# # #     print(f"Total Bayar: Rp{total_bayar:.2f}")
# # #     print("============================\n")

# # # # Main program
# # # while True:
# # #     print("=== MENU KASIR ===")
# # #     print("1. Tambah Barang")
# # #     print("2. Tampilkan Struk & Keluar")
# # #     pilihan = input("Pilih menu (1/2): ")

# # #     if pilihan == "1":
# # #         tambah_item()
# # #     elif pilihan == "2":
# # #         tampilkan_struk()
# # #         break
# # #     else:
# # #         # print("Pilihan tidak valid. Coba lagi.")

# # # proyek kasir)

# # import tkinter as tk
# # from tkinter import messagebox

# # items = []

# # def tambah_item():
# #     nama = entry_nama.get()
# #     try:
# #         harga = float(entry_harga.get())
# #         jumlah = int(entry_jumlah.get())
# #     except ValueError:
# #         messagebox.showerror("Input Error", "Harga dan jumlah harus angka.")
# #         return

# #     total = harga * jumlah
# #     items.append((nama, harga, jumlah, total))
    
# #     listbox.insert(tk.END, f"{nama} x{jumlah} = Rp{total:,.2f}")
# #     entry_nama.delete(0, tk.END)
# #     entry_harga.delete(0, tk.END)
# #     entry_jumlah.delete(0, tk.END)

# # def tampilkan_struk():
# #     total_bayar = sum([item[3] for item in items])
# #     struk_text.delete("1.0", tk.END)
# #     struk_text.insert(tk.END, "======= STRUK PEMBELIAN =======\n")
# #     for item in items:
# #         struk_text.insert(tk.END, f"{item[0]} x{item[2]} = Rp{item[3]:,.2f}\n")
# #     struk_text.insert(tk.END, "------------------------------\n")
# #     struk_text.insert(tk.END, f"Total Bayar: Rp{total_bayar:,.2f}\n")
# #     struk_text.insert(tk.END, "==============================\n")

# # # Setup GUI
# # root = tk.Tk()
# # root.title("Program Kasir Sederhana")

# # # Input Form
# # tk.Label(root, text="Nama Barang").grid(row=0, column=0)
# # tk.Label(root, text="Harga").grid(row=1, column=0)
# # tk.Label(root, text="Jumlah").grid(row=2, column=0)

# # entry_nama = tk.Entry(root)
# # entry_nama.grid(row=0, column=1)

# # entry_harga = tk.Entry(root)
# # entry_harga.grid(row=1, column=1)

# # entry_jumlah = tk.Entry(root)
# # entry_jumlah.grid(row=2, column=1)

# # tk.Button(root, text="Tambah", command=tambah_item).grid(row=3, column=0, columnspan=2, pady=5)

# # # Listbox dan tombol struk
# # listbox = tk.Listbox(root, width=40)
# # listbox.grid(row=4, column=0, columnspan=2)

# # tk.Button(root, text="Tampilkan Struk", command=tampilkan_struk).grid(row=5, column=0, columnspan=2, pady=5)

# # # Area Struk
# # struk_text = tk.Text(root, height=10, width=40)
# # struk_text.grid(row=6, column=0, columnspan=2, pady=5)

# # root.mainloop()



# import pygame
# import random
# import sys

# # Inisialisasi pygame
# pygame.init()

# # Warna
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# GREEN = (0, 255, 0)
# RED = (255, 0, 0)

# # Ukuran layar dan grid
# WIDTH = 600
# HEIGHT = 400
# CELL_SIZE = 20

# # Set layar
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Game Cacing (Snake)")

# clock = pygame.time.Clock()

# # Fungsi menggambar grid (opsional)
# def draw_grid():
#     for x in range(0, WIDTH, CELL_SIZE):
#         pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))
#     for y in range(0, HEIGHT, CELL_SIZE):
#         pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))

# # Fungsi utama game
# def game():
#     # Posisi awal snake
#     snake = [(100, 100), (80, 100), (60, 100)]
#     direction = (20, 0)  # Bergerak ke kanan

#     # Posisi makanan
#     food = (random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE,
#             random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE)

#     running = True
#     while running:
#         clock.tick(10)  # Kecepatan game (frame per detik)

#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 sys.exit()

#             # Kontrol arah
#             elif event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
#                     direction = (0, -CELL_SIZE)
#                 elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
#                     direction = (0, CELL_SIZE)
#                 elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
#                     direction = (-CELL_SIZE, 0)
#                 elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
#                     direction = (CELL_SIZE, 0)

#         # Gerakkan snake
#         head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
#         snake.insert(0, head)

#         # Cek apakah makan
#         if head == food:
#             food = (random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE,
#                     random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE)
#         else:
#             snake.pop()  # Hapus ekor jika tidak makan

#         # Cek tabrak dinding
#         if (head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT):
#             running = False

#         # Cek tabrak diri sendiri
#         if head in snake[1:]:
#             running = False

#         # Gambar ulang layar
#         screen.fill(BLACK)
#         draw_grid()

#         # Gambar snake
#         for segment in snake:
#             pygame.draw.rect(screen, GREEN, pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE))

#         # Gambar makanan
#         pygame.draw.rect(screen, RED, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

#         pygame.display.flip()

#     # Game Over
#     font = pygame.font.SysFont(None, 50)
#     text = font.render("Game Over", True, RED)
#     screen.blit(text, (WIDTH // 2 - 100, HEIGHT // 2 - 25))
#     pygame.display.flip()
#     pygame.time.wait(2000)

# if __name__ == "__main__":
#     while True:
#         game()

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import openpyxl
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# === SETUP WINDOW ===
root = tk.Tk()
root.title("Pendaftaran Pasien")
root.geometry("800x550")

# === FORM ENTRY ===
fields = ['Nama', 'Umur', 'Jenis Kelamin', 'Alamat', 'Keluhan']
entries = {}

for i, field in enumerate(fields):
    lbl = tk.Label(root, text=field)
    lbl.grid(row=i, column=0, padx=10, pady=5, sticky='w')
    
    if field == 'Jenis Kelamin':
        cb = ttk.Combobox(root, values=['Laki-laki', 'Perempuan'], width=37)
        cb.grid(row=i, column=1, padx=10, pady=5)
        entries[field] = cb
    else:
        ent = tk.Entry(root, width=40)
        ent.grid(row=i, column=1, padx=10, pady=5)
        entries[field] = ent

# === TABEL PASIEN ===
tree = ttk.Treeview(root, columns=fields, show='headings')
for col in fields:
    tree.heading(col, text=col)
    tree.column(col, width=130)
tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

# === PENYIMPANAN DATA ===
data_pasien = []

# === FUNGSI ===
def tambah_data():
    data = [entries[f].get() for f in fields]
    if '' in data:
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return
    tree.insert('', 'end', values=data)
    data_pasien.append(data)
    for f in fields:
        entries[f].delete(0, tk.END)

def export_excel():
    file_path = filedialog.asksaveasfilename(defaultextension='.xlsx', filetypes=[("Excel files", "*.xlsx")])
    if not file_path:
        return
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(fields)
    for row in data_pasien:
        ws.append(row)
    wb.save(file_path)
    messagebox.showinfo("Sukses", f"Data berhasil disimpan ke Excel:\n{file_path}")

def export_pdf():
    file_path = filedialog.asksaveasfilename(defaultextension='.pdf', filetypes=[("PDF files", "*.pdf")])
    if not file_path:
        return
    pdf = SimpleDocTemplate(file_path, pagesize=A4)
    style = getSampleStyleSheet()
    elements = [Paragraph("Data Pendaftaran Pasien", style['Title']), Paragraph(" ")]
    
    table_data = [fields] + data_pasien
    t = Table(table_data, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    elements.append(t)
    pdf.build(elements)
    messagebox.showinfo("Sukses", f"Data berhasil disimpan ke PDF:\n{file_path}")

# === BUTTONS ===
btn_tambah = tk.Button(root, text="Tambah", command=tambah_data, width=20)
btn_tambah.grid(row=5, column=0, padx=10, pady=10)

btn_excel = tk.Button(root, text="Export ke Excel", command=export_excel, width=20)
btn_excel.grid(row=5, column=1, padx=10, pady=10)

btn_pdf = tk.Button(root, text="Export ke PDF", command=export_pdf, width=20)
btn_pdf.grid(row=5, column=2, padx=10, pady=10)

root.mainloop()