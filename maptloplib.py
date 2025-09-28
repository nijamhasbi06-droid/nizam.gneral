import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import io

# --- 1. Data ---
data = {
    'Tahun': [2020, 2021, 2022, 2023, 2024, 2025],
    'Jumlah Anggota': [10, 12, 20, 21, 30, 32]
}
df = pd.DataFrame(data)

# --- 2. Fungsi Utama Visualisasi (Matplotlib) ---
def create_figure(chart_type):
    """Membuat dan mengembalikan objek Figure Matplotlib berdasarkan tipe grafik."""
    # Hapus figure yang ada (untuk menghindari tumpang tindih)
    plt.close('all') 
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    if chart_type == 'bar':
        # Bar Chart
        bars = ax.bar(df['Tahun'], df['Jumlah Anggota'], color='#1E8449')
        ax.set_title('Diagram Batang Anggota AVIDA SMK HIJAU MUDA', fontsize=14, fontweight='bold')
        ax.set_ylabel('Jumlah Anggota (Orang)')
        ax.set_xlabel('Tahun')
        ax.set_xticks(df['Tahun'])
        
        # Menambahkan label nilai di atas batang
        for bar in bars:
            yval = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2, yval + 0.5, int(yval), ha='center', va='bottom')
            
    elif chart_type == 'line':
        # Line Chart
        ax.plot(df['Tahun'], df['Jumlah Anggota'], marker='o', linestyle='-', color='#3498DB', linewidth=3)
        ax.set_title('Tren Pertumbuhan Anggota AVIDA SMK HIJAU MUDA', fontsize=14, fontweight='bold')
        ax.set_ylabel('Jumlah Anggota (Orang)')
        ax.set_xlabel('Tahun')
        ax.grid(True, linestyle='--', alpha=0.6)
        ax.set_xticks(df['Tahun'])
        
        # Menambahkan label nilai di titik data
        for i, row in df.iterrows():
            ax.text(row['Tahun'], row['Jumlah Anggota'] + 0.5, row['Jumlah Anggota'], ha='center', va='bottom')

    # Atur batas y untuk tampilan yang lebih baik
    ax.set_ylim(0, max(df['Jumlah Anggota']) * 1.2)
    plt.tight_layout()
    return fig

# --- 3. Kelas Aplikasi Tkinter ---
class App(tk.Tk):
    def __init__(self, df):
        super().__init__()
        self.title("Visualisasi Data Anggota AVIDA (Matplotlib & Tkinter)")
        self.df = df
        self.current_chart_type = 'bar'
        self.current_fig = None
        self.geometry("1000x800")
        
        self.create_widgets()
        self.show_plot()

    def create_widgets(self):
        # Frame Kontrol (Tombol)
        control_frame = tk.Frame(self)
        control_frame.pack(pady=10)

        # Tombol Bar Chart
        tk.Button(control_frame, text="Diagram Batang", command=lambda: self.switch_chart('bar'), bg='#F1C40F', fg='black').pack(side=tk.LEFT, padx=10)
        # Tombol Line Chart
        tk.Button(control_frame, text="Diagram Garis", command=lambda: self.switch_chart('line'), bg='#3498DB', fg='white').pack(side=tk.LEFT, padx=10)
        
        # Tombol Layar Penuh
        tk.Button(control_frame, text="Layar Penuh", command=self.toggle_fullscreen, bg='#7D3C98', fg='white').pack(side=tk.LEFT, padx=10)
        
        # Tombol Ekspor PDF
        tk.Button(control_frame, text="Export Ke PDF Tunggal", command=self.export_to_pdf, bg='#E74C3C', fg='white').pack(side=tk.LEFT, padx=10)
        
        # Tampilkan Data Tabel (Sederhana)
        tk.Label(self, text="Data Anggota:", font=('Arial', 12, 'bold')).pack(pady=(10, 0))
        tk.Label(self, text=self.df.to_string(index=False), justify=tk.LEFT, font=('Courier', 10)).pack(pady=(0, 10))


        # Frame untuk menampung Canvas Matplotlib
        self.plot_frame = tk.Frame(self)
        self.plot_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Variabel untuk status layar penuh
        self.is_fullscreen = False
        self.bind("<Escape>", self.exit_fullscreen)
        
    def switch_chart(self, chart_type):
        """Mengganti tipe grafik yang ditampilkan."""
        self.current_chart_type = chart_type
        self.show_plot()

    def show_plot(self):
        """Menampilkan plot Matplotlib di jendela Tkinter."""
        # Bersihkan plot_frame dari widget sebelumnya
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        self.current_fig = create_figure(self.current_chart_type)
        
        # Sematkan figure Matplotlib ke Tkinter
        canvas = FigureCanvasTkAgg(self.current_fig, master=self.plot_frame)
        canvas_widget = canvas.get_tk_widget()
        canvas_widget.pack(side=tk.TOP, fill=tk.BOTH, expand=1)

        # Tambahkan Matplotlib toolbar (zoom, pan, simpan)
        toolbar = NavigationToolbar2Tk(canvas, self.plot_frame)
        toolbar.update()
        canvas_widget.pack(side=tk.TOP, fill=tk.BOTH, expand=1)

    # --- Implementasi Layar Penuh ---
    def toggle_fullscreen(self):
        """Mengaktifkan/menonaktifkan mode layar penuh."""
        self.is_fullscreen = not self.is_fullscreen
        self.attributes('-fullscreen', self.is_fullscreen)
        
    def exit_fullscreen(self, event=None):
        """Keluar dari mode layar penuh dengan tombol ESC."""
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.attributes('-fullscreen', self.is_fullscreen)

    # --- Implementasi Ekspor PDF Tunggal ---
    def export_to_pdf(self):
        """Menyimpan Bar Chart dan Line Chart ke dalam satu file PDF."""
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", 
                                                 filetypes=[("PDF files", "*.pdf")],
                                                 title="Simpan Visualisasi ke PDF")
        
        if not file_path:
            return # Batalkan jika user tidak memilih nama file

        try:
            pdf = FPDF()
            
            # --- Grafik 1: Bar Chart ---
            fig_bar = create_figure('bar')
            buf_bar = io.BytesIO()
            fig_bar.savefig(buf_bar, format='png')
            pdf.add_page()
            pdf.set_font("Arial", size=16)
            pdf.cell(200, 10, txt="Visualisasi Anggota AVIDA SMK HIJAU MUDA", ln=1, align="C")
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt="1. Diagram Batang (Bar Chart)", ln=1, align="L")
            pdf.image(buf_bar, x=10, y=30, w=180) 
            plt.close(fig_bar)
            
            # --- Grafik 2: Line Chart ---
            fig_line = create_figure('line')
            buf_line = io.BytesIO()
            fig_line.savefig(buf_line, format='png')
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt="2. Tren Pertumbuhan (Line Chart)", ln=1, align="L")
            pdf.image(buf_line, x=10, y=