import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class mainWindow:
    def __init__(self,produk_repo, kasir):
        self.produk_repo = produk_repo
        self.kasir = kasir
        self.root = tk.Tk()
        #create window
        self.root.title("Kasir.APP")
        self.root.geometry("800x600")
        self.root.configure(bg="white")

        # up widget for list items
        self.table_frame = tk.Frame(self.root, bg="gray")
        self.table_frame.pack(fill="x", padx=5, pady=5)

        tk.Label(
            self.table_frame,
            text="Daftar Barang",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(anchor="w", padx=5)

        #table produk/barang
        self.table = ttk.Treeview(
            self.table_frame,
            columns=("id", "nama", "harga", "stok"),
            show="headings"
        )
        self.table.heading("id", text="id")
        self.table.heading("nama", text="nama")
        self.table.heading("harga", text="harga")
        self.table.heading("stok", text="stok")
        self.table.pack(fill="x", padx=5, pady=5)

        #middle widget for struk and input items
        self.middle_widget = tk.Frame(self.root)
        self.middle_widget.pack(fill="both", expand=True)

        #input transaksi left widget
        self.input_frame = tk.Frame(self.middle_widget, bg="#ddd", width=300)
        self.input_frame.pack(side="left", padx=5, pady=5, fill="y")

        tk.Label(
            self.input_frame,
            text="Input Transaksi",
            font=("Arial", 14, "bold"),
            bg="#ddd"
        ).pack(pady=5)

        tk.Label(self.input_frame, text="ID barang", bg="#ddd").pack(anchor="w", padx=5)
        self.entry_id = tk.Entry(self.input_frame)
        self.entry_id.pack(fill="x", padx=5, pady=5)

        tk.Label(self.input_frame, text="Jumlah", bg="#ddd").pack(anchor="w", padx=5)
        self.entry_jumlah = tk.Entry(self.input_frame)
        self.entry_jumlah.pack(fill="x", padx=5, pady=5)

        self.btn_tambah = tk.Button(
            self.input_frame,   
            text="Buy",
            command = self.tambah_ke_struk
        )
        self.btn_tambah.pack(pady=10)

        #struk items in right
        # FRAME STRUK
        self.struk_frame = tk.Frame(self.middle_widget)
        self.struk_frame.pack(side="right", fill="both", expand=True, padx=5, pady=5)

        tk.Label(
            self.struk_frame,
            text="Struk Belanja",
            font=("Arial", 12, "bold")
        ).pack(anchor="w")

        # TEXT STRUK (TINGGI TERKONTROL)
        self.text_struk = tk.Text(self.struk_frame, height=15)
        self.text_struk.pack(fill="both", expand=True)

        # FRAME BAWAH STRUK
        self.struk_bottom = tk.Frame(self.struk_frame)
        self.struk_bottom.pack(fill="x", pady=5)

        self.label_total = tk.Label(
            self.struk_bottom,
            text="Total: Rp 0",
            font=("Arial", 11, "bold")
        )
        self.label_total.pack(side="left")

        self.btn_reset = tk.Button(
            self.struk_bottom,
            text="Reset",
            command=self.reset_struk
        )
        self.btn_reset.pack(side="right")
        self.load_produk()
    def load_produk(self):
        produk_list = self.produk_repo.get_all_produk()

        for p in produk_list:
            self.table.insert(
                "",
                "end",
                values=(p.id, p.nama, p.harga, p.stok)
            )
    def tambah_ke_struk(self):
        input_idBarang = self.entry_id.get()
        input_jumlah = self.entry_jumlah.get()

        if not input_idBarang or not input_jumlah:
            return

        try:
            id_barang = int(input_idBarang)
            jumlah_barang = int(input_jumlah)
        except:
            return
        
        result = self.kasir.tambah_produk(id_barang, jumlah_barang)

        if result != "ok":
            messagebox.showwarning("warning", result)
            return
        
        self.update_struk()
    def update_struk(self):
        self.text_struk.delete("1.0", "end")

        for item in self.kasir.keranjang:
            produk = item["produk"]
            jumlah = item["jumlah"]
            subtotal = item["subtotal"]

            self.text_struk.insert(
                "end",
                f"{produk.nama} x{jumlah} :{subtotal}\n"
            )
        self.label_total.config(text=f"Total Rp: {self.kasir.total}")
    def reset_struk(self):
        self.kasir.keranjang.clear()
        self.kasir.total = 0
        self.text_struk.delete("1.0", tk.END)
        self.label_total.config(text="Total: Rp 0")


    def run(self):
        self.root.mainloop()
