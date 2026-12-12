import json
import os
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk

# ==================================
# 1. KELAS INDUK DAN SUBKELAS
# ==================================

class Buku(object):
    def __init__(self, judul, penulis, halaman, bahasa, tahunTerbit, urlCover, statusBaca="Akan"):
        self._judul = judul
        self._penulis = penulis
        self._halaman = halaman
        self._bahasa = bahasa
        self._tahunTerbit = tahunTerbit
        self._urlCover = urlCover
        self._statusBaca = statusBaca

    @property
    def judul(self):
        return self._judul

    @judul.setter
    def judul(self, value):
        if not value or not str(value).strip():
            raise ValueError("Judul tidak boleh kosong ^^")
        self._judul = str(value).strip()

#---
    @property
    def penulis(self):
        return self._penulis

    @penulis.setter
    def penulis(self, value):
        if not value or not str(value).strip():
            raise ValueError("Penulis tidak boleh kosong ^^")
        self._penulis = str(value).strip()

#---
    @property
    def halaman(self):
        return self._halaman

    @halaman.setter
    def halaman(self, value):
        halaman_int = int(value)
        if halaman_int > 0:
            self._halaman = halaman_int
        else:
            raise ValueError("Jumlah halaman harus lebih dari 0 ya!")

#---
    @property
    def bahasa(self):
        return self._bahasa

    @bahasa.setter
    def bahasa(self, value):
        self._bahasa = str(value).strip()
        
    @property
    def tahunTerbit(self):
        return self._tahunTerbit
    
    @tahunTerbit.setter
    def tahunTerbit(self, value):
        try:
            tahun = int(value)
        except (ValueError, TypeError):
            raise ValueError("Tahun terbit harus berupa angka bulat(contoh: 2022).")
        
        if tahun<= 0 or tahun > 2100:
            raise ValueError("Tahun terbit tidak valid.")
        self._tahunTerbit = tahun

#--
    @property
    def urlCover(self):
        return self._urlCover

    @urlCover.setter
    def urlCover(self, value):
        self._urlCover = str(value).strip()

#--
    @property
    def statusBaca(self):
        return self._statusBaca

    @statusBaca.setter
    def statusBaca(self, value):
        status_valid = ["Akan", "Sedang", "Selesai"]
        if value in status_valid:
            self._statusBaca = value
        else:
            raise ValueError(f"Status harus di antara {status_valid}")
        
    def jenis_buku(self):
        return "Umum"
    
    def detail_khusus(self):
        return "-"
    
    def to_dict(self):
        return {
            "jenis": self.jenis_buku(),
            "judul": self._judul,
            "penulis": self._penulis,
            "halaman": self._halaman,
            "bahasa": self._bahasa,
            "tahunTerbit": self._tahunTerbit,
            "urlCover": self._urlCover,
            "statusBaca": self._statusBaca,
        }
    
# --- Subkelas Buku Fisik ---
    
class BukuFisik(Buku):
    def __init__(self, judul, penulis, halaman, bahasa, tahunTerbit, urlCover, kondisiBuku, statusBaca="Akan"):
        super().__init__(judul, penulis, halaman, bahasa, tahunTerbit, urlCover, statusBaca)
        self.kondisiBuku = kondisiBuku

    @property
    def kondisiBuku(self):
        return self._kondisiBuku

    @kondisiBuku.setter
    def kondisiBuku(self, value):
        kondisi_valid = ["Baru", "Layak", "Menguning"]
        if value in kondisi_valid:
            self._kondisiBuku = value
        else:
            raise ValueError(f"Kondisi harus di antara {kondisi_valid}")
    
    def jenis_buku(self):
        return "Fisik"
    
    def detail_khusus(self):
        data = f"Kondisi: {self._kondisiBuku}"
        
    def to_dict(self):
        data = super().to_dict()
        data["kondisiBuku"] = self._kondisiBuku
        return data

# --- Subkelas Buku Digital ---

class BukuDigital(Buku):
    def __init__(self, judul, penulis, halaman, bahasa, tahunTerbit, urlCover, formatFile, statusBaca="Akan"):
        super().__init__(judul, penulis, halaman, bahasa, tahunTerbit, urlCover, statusBaca)
        self.formatFile = formatFile

    @property
    def formatFile(self):
        return self._formatFile

    @formatFile.setter
    def formatFile(self, value):
        format_valid = ["PDF", "EPUB"]
        if value in format_valid:
            self._formatFile = value
        else:
            raise ValueError(f"Format harus di antara {format_valid}")

    def jenis_buku(self):
        return "Digital"
    
    def detail_khusus(self):
        data = f"Format: {self._formatFile}"
        
    def to_dict(self):
        data = super().to_dict()
        data["formatFile"] = self._formatFile
        return data

# --- Subkelas Buku Terjemahan ---

class BukuTerjemahan(Buku):
    def __init__(self, judul, penulis, halaman, bahasa, tahunTerbit, urlCover, penerjemah, bahasaAsli, statusBaca="self._statusBaca"):
        super().__init__(judul, penulis, halaman, bahasa, tahunTerbit, urlCover, statusBaca)
        self.penerjemah = penerjemah
        self.bahasaAsli = bahasaAsli

    @property
    def penerjemah(self):
        return self._penerjemah

    @penerjemah.setter
    def penerjemah(self, value):
        if not value or not str(value).strip():
            raise ValueError("Penerjemah tidak boleh kosong ^^")
        self._penerjemah = str(value).strip()

    @property
    def bahasaAsli(self):
        return self._bahasaAsli

    @bahasaAsli.setter
    def bahasaAsli(self, value):
        if not value or not str(value).strip():
            raise ValueError("Bahasa asli tidak boleh kosong ^^")
        self._bahasaAsli = str(value).strip()
        
    def jenis_buku(self):
        return "Terjemahan"
    
    def detail_khusus(self):
        data = f"Penerjemah: {self._penerjemah} | Bahasa Asli: {self._bahasaAsli}"
        
    def to_dict(self):
        data = super().to_dict()
        data["penerjemah"] = self._penerjemah
        data["bahasaAsli"] = self._bahasaAsli
        return data
    
# ================================
# 2. KELAS KOLEKSI
# ================================

class Koleksi:
    def __init__(self, pemilik=""):
        self._pemilik = pemilik
        self._daftarBuku = []

    @property
    def pemilik(self):
        return self._pemilik

    @pemilik.setter
    def pemilik(self, value):
        self._pemilik = value

    @property
    def daftarBuku(self):
        return self._daftarBuku

    def tambah_buku(self, buku):
        if isinstance(buku, Buku):
            self._daftarBuku.append(buku)
        else:
            raise TypeError("Hanya objek Buku atau subkelasnya yang dapat ditambahkan.")

    def tampilkan_koleksi(self):
        return [buku.judul for buku in self._daftarBuku]

    def cari_buku(self, kata_kunci):
        kunci = kata_kunci.strip().lower()
        return [b for b in self._daftarBuku if kunci in b.judul.lower()]

    def hapus_buku(self, judul):
        for i, buku in enumerate(self._daftarBuku):
            if buku.judul.lower() == judul.lower():
                return self._daftarBuku.pop(i)
        return None

    def simpan_data(self, nama_file="koleksi_buku.json"):
        payload = {
            "pemilik": self._pemilik,
            "koleksi": [b.to_dict() for b in self._daftarBuku],
        }
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4, ensure_ascii=False)
        return nama_file

# =====================================
# 3. APLIKASI GUI TKINTER
# =====================================

class AplikasiKoleksiBuku:
    def __init__(self, root):
        self.root = root
        self.root.title("Your Mini Library")
        self.root.geometry("1020x650")
        self.root.config(bg="#475569")
        
        self.nama_pengguna = None
        self.koleksi = Koleksi()
        self._cover_photo = None
        self._isi_data_awal()
        
        self.halaman_login()
    
    def _isi_data_awal(self):
        data_contoh = [
            BukuFisik("Dua Dini Hari", "Chandra Bientang", 203, "Indonesia", 2019, "duadinihari.jpg", "Layak", "Selesai"),
            BukuDigital("A Feminist Reading of Debt", "Luci Cavallero", 113, "Inggris", 2021,"afeministreadingofdebt.png", "PDF", "Sedang"),
            BukuTerjemahan("I Want to Die But I Want To Eat Tteokpokki", "Baek Se Hee", 232, "Indonesia", 2018, "9786237351030.jpg", "Hyacinta Louisa", "Korea", "Selesai")
        ]
        for buku in data_contoh:
            self.koleksi.tambah_buku(buku)
            
    def _bersihkan_layar(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
    # --- Halaman Login ---
    def halaman_login(self):
        self._bersihkan_layar()
        
        frame = tk.Frame(self.root, bg="#879AB3")
        frame.pack(expand=True)
        
        tk.Label(
            frame,
            text="Login",
            font=("Melons", 20),
            bg="#879AB3",
            fg="white",
        ).pack(pady=(0, 8))
        
        tk.Label(
            frame,
            text="Masukkan nama Anda untuk masuk ke aplikasi",
            font=("Vogue", 10),
            bg="#879AB3",
            fg="white",
        ).pack(pady=(0, 18))
        
        tk.Label(frame, text="Nama: ", font=("Vogue", 12), fg="white", bg="#879AB3").pack(anchor="w")
        nama_entry = tk.Entry(frame, font=("Vogue", 12), width=32)
        nama_entry.pack(pady=(4,14), ipady=4)
        nama_entry.focus()
        
        def proses_login(event=None):
            nama = nama_entry.get().strip()
            if not nama:
                messagebox.showwarning("Peringatan", "Nama tidak boleh kosong!")
                return
            self.nama_pengguna = nama
            self.tampilkan_halaman_utama()
        
        nama_entry.bind("<Return>", proses_login)
        
        
        tk.Button(
            frame,
            text="Masuk",
            command=proses_login,
            bg="#879AB3",
            fg="white",
            font=("Vogue", 12),
            width=22,
            pady=6,
        ).pack()
        
    # --- Halaman Utama ---
    def tampilkan_halaman_utama(self):
        self._bersihkan_layar()
        
        frame = tk.Frame(self.root, bg="#879AB3")
        frame.pack(expand=True)
        
        tk.Label(
            frame,
            text=f"Halo, {self.nama_pengguna}!",
            font=("Melons", 18),
            bg="#879AB3",
            fg="white",
        ).pack(pady=(0, 4))
        
        tk.Label(
            frame,
            text="Koleksi Buku Pribadi",
            font=("Vogue", 20),
            bg="#879AB3",
            fg="white",
        ).pack(pady=(0, 20))
        
        tombol_menu = [
            ("Lihat & Kelola Koleksi", self.halaman_kelola_koleksi, "#475569"),
            ("Tambah Buku Baru", self.halaman_tambah_buku, "#475569"),
            ("Simpan Data ke JSON", self.aksi_simpan_data, "#475569"),
            ("Ganti Pengguna", self.halaman_login, "#AD2B2B"),
            ("Keluar", self.root.quit, "#AD2B2B"),
        ]
        
        for teks, perintah, warna in tombol_menu:
            tk.Button(
                frame,
                text=teks,
                command=perintah,
                width=28,
                bg=warna,
                fg="white",
                font=("Vogue", 12, "bold"),
                pady=8,
            ).pack(pady=5)
            
    # --- HALAMAN TAMBAH BUKU (MENDUKUNG SEMUA SUBKELAS) ---
    def halaman_tambah_buku(self):
        self._bersihkan_layar()

        frame = tk.Frame(self.root, bg="#475569")
        frame.pack(pady=15, padx=30)

        tk.Label(frame, text="Tambah Buku Baru", font=("Vogue", 16, "bold"), fg="white", bg="#475569").grid(
            row=0, column=0, columnspan=2, pady=(0, 12)
        )

        # Pilihan Jenis Buku (Subkelas)
        tk.Label(frame, text="Jenis Buku", font=("Vogue", 10), fg="white", bg="#475569").grid(
            row=1, column=0, sticky="w", pady=5, padx=(0, 12)
        )
        jenis_cb = ttk.Combobox(
            frame,
            values=["Umum", "Buku Fisik", "Buku Digital", "Buku Terjemahan"],
            state="readonly",
            width=35,
        )
        jenis_cb.set("Buku Fisik")
        jenis_cb.grid(row=1, column=1, pady=5)

        fields = [
            ("Judul", "judul"),
            ("Penulis", "penulis"),
            ("Jumlah Halaman", "halaman"),
            ("Bahasa", "bahasa"),
            ("Tahun Terbit", "tahunTerbit"),
            ("Path / URL Cover", "urlCover"),
        ]

        entries = {}
        for idx, (label_teks, kunci) in enumerate(fields, start=2):
            tk.Label(frame, text=label_teks, font=("Vogue", 10), fg="white", bg="#475569").grid(
                row=idx, column=0, sticky="w", pady=4, padx=(0, 12)
            )
            entry = tk.Entry(frame, font=("Vogue", 10), width=38)
            entry.grid(row=idx, column=1, pady=4)
            entries[kunci] = entry

        tk.Label(frame, text="Status Baca", font=("Vogue", 10), fg="white", bg="#475569").grid(
            row=8, column=0, sticky="w", pady=4, padx=(0, 12)
        )
        status_cb = ttk.Combobox(frame, values=["Akan", "Sedang", "Selesai"], state="readonly", width=35)
        status_cb.set("Akan")
        status_cb.grid(row=8, column=1, pady=4)

        # Frame dinamis untuk atribut khusus subkelas
        khusus_frame = tk.Frame(frame, bg="#475569")
        khusus_frame.grid(row=9, column=0, columnspan=2, sticky="ew", pady=(6, 0))

        widget_khusus = {}

        def perbarui_field_khusus(event=None):
            for w in khusus_frame.winfo_children():
                w.destroy()
            widget_khusus.clear()

            jenis = jenis_cb.get()
            if jenis == "Buku Fisik":
                tk.Label(khusus_frame, text="Kondisi Buku", font=("Vogue", 10), fg="white", bg="#475569", width=15, anchor="w").grid(
                    row=0, column=0, sticky="w", pady=4, padx=(0, 12)
                )
                cb = ttk.Combobox(khusus_frame, values=["Baru", "Layak", "Menguning"], state="readonly", width=35)
                cb.set("Baru")
                cb.grid(row=0, column=1, pady=4)
                widget_khusus["kondisiBuku"] = cb

            elif jenis == "Buku Digital":
                tk.Label(khusus_frame, text="Format File", font=("Vogue", 10), fg="white", bg="#475569", width=15, anchor="w").grid(
                    row=0, column=0, sticky="w", pady=4, padx=(0, 12)
                )
                cb = ttk.Combobox(khusus_frame, values=["PDF", "EPUB"], state="readonly", width=35)
                cb.set("PDF")
                cb.grid(row=0, column=1, pady=4)
                widget_khusus["formatFile"] = cb

            elif jenis == "Buku Terjemahan":
                tk.Label(khusus_frame, text="Penerjemah", font=("Vogue", 10), fg="white", bg="#475569", width=15, anchor="w").grid(
                    row=0, column=0, sticky="w", pady=4, padx=(0, 12)
                )
                e_penerjemah = tk.Entry(khusus_frame, font=("Vogue", 10), width=38)
                e_penerjemah.grid(row=0, column=1, pady=4)
                widget_khusus["penerjemah"] = e_penerjemah

                tk.Label(khusus_frame, text="Bahasa Asli", font=("Vogue", 10), fg="white", bg="#475569", width=15, anchor="w").grid(
                    row=1, column=0, sticky="w", pady=4, padx=(0, 12)
                )
                e_bahasa_asli = tk.Entry(khusus_frame, font=("Vogue", 10), width=38)
                e_bahasa_asli.grid(row=1, column=1, pady=4)
                widget_khusus["bahasaAsli"] = e_bahasa_asli

        jenis_cb.bind("<<ComboboxSelected>>", perbarui_field_khusus)
        perbarui_field_khusus()

        def simpan_buku():
            try:
                jenis = jenis_cb.get()
                args_umum = (
                    entries["judul"].get(),
                    entries["penulis"].get(),
                    entries["halaman"].get(),
                    entries["bahasa"].get(),
                    entries["tahunTerbit"].get(),
                    entries["urlCover"].get(),
                )
                status = status_cb.get()

                if jenis == "Buku Fisik":
                    buku_baru = BukuFisik(*args_umum, widget_khusus["kondisiBuku"].get(), statusBaca=status)
                elif jenis == "Buku Digital":
                    buku_baru = BukuDigital(*args_umum, widget_khusus["formatFile"].get(), statusBaca=status)
                elif jenis == "Buku Terjemahan":
                    buku_baru = BukuTerjemahan(
                        *args_umum,
                        widget_khusus["penerjemah"].get(),
                        widget_khusus["bahasaAsli"].get(),
                        statusBaca=status,
                    )
                else:
                    buku_baru = Buku(*args_umum, statusBaca=status)

                self.koleksi.tambah_buku(buku_baru)
                messagebox.showinfo("Sukses", f"{jenis} '{buku_baru.judul}' berhasil ditambahkan.")
                self.halaman_kelola_koleksi()
            except Exception as err:
                messagebox.showerror("Error", f"Gagal menambah buku: {err}")

        btn_frame = tk.Frame(frame, bg="#475569")
        btn_frame.grid(row=10, column=0, columnspan=2, pady=18)

        tk.Button(btn_frame, text="Simpan Buku", command=simpan_buku, bg="#475569", fg="white", font=("Vogue", 10), width=15).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Kembali", command=self.tampilkan_halaman_utama, bg="#475569", fg="white", font=("Vogue", 10), width=15).pack(side="left", padx=5)
    
    # --- HALAMAN KELOLA KOLEKSI + PREVIEW COVER PIL ---
    def halaman_kelola_koleksi(self):
        self._bersihkan_layar()

        main_frame = tk.Frame(self.root, bg="#475569")
        main_frame.pack(pady=10, padx=16, fill="both", expand=True)

        tk.Label(main_frame, text="Daftar Koleksi Buku", font=("Vogue", 16, "bold"), fg="white", bg="#475569").pack(pady=(0, 8))

        # Pencarian kata kunci judul
        cari_frame = tk.Frame(main_frame, bg="#475569")
        cari_frame.pack(fill="x", pady=(0, 8))

        tk.Label(cari_frame, text="Cari Judul:", font=("Vogue", 10), fg="white", bg="#475569").pack(side="left")
        cari_entry = tk.Entry(cari_frame, font=("Vogue", 10), width=28)
        cari_entry.pack(side="left", padx=6)

        konten_frame = tk.Frame(main_frame, bg="#475569")
        konten_frame.pack(fill="both", expand=True)

        kiri_frame = tk.Frame(konten_frame, bg="#475569")
        kiri_frame.pack(side="left", fill="both", expand=True, padx=(0, 12))

        kanan_frame = tk.LabelFrame(konten_frame, text="Preview Cover", font=("Vogue", 10), fg="white", bg="#475569", width=215, padx=10, pady=10)
        kanan_frame.pack(side="right", fill="y")
        kanan_frame.pack_propagate(False)

        image_label = tk.Label(kanan_frame, text="Pilih buku untuk\nmelihat cover", font=("Vogue", 9), fg="#879AB3", bg="#475569", wraplength=185)
        image_label.pack(expand=True)

        info_cover_label = tk.Label(kanan_frame, text="", font=("Vogue", 8), fg="#879AB3", bg="#475569", wraplength=185, justify="center")
        info_cover_label.pack(side="bottom")

        kolom = ("Judul", "Jenis", "Penulis", "Halaman", "Tahun", "Status", "Info Khusus")
        tree = ttk.Treeview(kiri_frame, columns=kolom, show="headings", height=11)
        lebar_kolom = {
            "Judul": 130,
            "Jenis": 80,
            "Penulis": 115,
            "Halaman": 65,
            "Tahun": 55,
            "Status": 70,
            "Info Khusus": 180,
        }
        for col in kolom:
            tree.heading(col, text=col)
            tree.column(col, width=lebar_kolom[col])
        tree.pack(fill="both", expand=True)

        def tampilkan_preview_cover(buku):
            if not buku:
                image_label.config(image="", text="Pilih buku untuk\nmelihat cover")
                info_cover_label.config(text="")
                return

            lokasi = (buku.urlCover or "").strip()
            info_cover_label.config(text=f"Jenis: {buku.jenis_buku()}\nFile: {lokasi or '-'}")

            if lokasi and os.path.exists(lokasi):
                try:
                    img = Image.open(lokasi)
                    img = img.resize((160, 210))
                    photo = ImageTk.PhotoImage(img)
                    self._cover_photo = photo
                    image_label.config(image=photo, text="")
                except Exception:
                    image_label.config(image="", text="Gagal memuat gambar.")
            else:
                image_label.config(image="", text="Gambar lokal tidak\nditemukan.")

        def muat_tabel(daftar_objek):
            tree.delete(*tree.get_children())
            for b in daftar_objek:
                tree.insert(
                    "",
                    "end",
                    values=(b.judul, b.jenis_buku(), b.penulis, b.halaman, b.tahunTerbit, b.statusBaca, b.detail_khusus()),
                )

        def proses_cari():
            hasil = self.koleksi.cari_buku(cari_entry.get())
            muat_tabel(hasil)
            tampilkan_preview_cover(None)

        def reset_cari():
            cari_entry.delete(0, tk.END)
            muat_tabel(self.koleksi.daftarBuku)
            tampilkan_preview_cover(None)

        tk.Button(cari_frame, text="Cari", command=proses_cari, bg="#475569", fg="white", font=("Verdana", 9, "bold")).pack(side="left", padx=3)
        tk.Button(cari_frame, text="Reset", command=reset_cari, bg="#475569", fg="white", font=("Verdana", 9, "bold")).pack(side="left", padx=3)

        # Panel edit cepat
        edit_frame = tk.LabelFrame(kiri_frame, text="Edit Buku Terpilih", font=("Vogue", 10, "bold"), fg="white", bg="#475569", padx=8, pady=8)
        edit_frame.pack(fill="x", pady=8)

        tk.Label(edit_frame, text="Halaman:", font=("Vogue", 9), fg="white", bg="#475569").pack(side="left")
        edit_halaman = tk.Entry(edit_frame, width=7, font=("Vogue", 9))
        edit_halaman.pack(side="left", padx=(4, 10))

        tk.Label(edit_frame, text="Status Baca:", font=("Vogue", 9), fg="white", bg="#475569").pack(side="left")
        edit_status = ttk.Combobox(edit_frame, values=["Akan", "Sedang", "Selesai"], state="readonly", width=11)
        edit_status.pack(side="left", padx=(4, 10))

        def ambil_buku_terpilih():
            terpilih = tree.selection()
            if not terpilih:
                return None
            nilai = tree.item(terpilih[0], "values")
            judul_pilih = nilai[0]
            return next((b for b in self.koleksi.daftarBuku if b.judul == judul_pilih), None)

        def on_pilih_baris(event):
            buku = ambil_buku_terpilih()
            tampilkan_preview_cover(buku)
            if buku:
                edit_halaman.delete(0, tk.END)
                edit_halaman.insert(0, str(buku.halaman))
                edit_status.set(buku.statusBaca)

        tree.bind("<<TreeviewSelect>>", on_pilih_baris)

        def simpan_edit():
            buku = ambil_buku_terpilih()
            if not buku:
                messagebox.showwarning("Peringatan", "Pilih salah satu buku pada tabel terlebih dahulu.")
                return
            try:
                if edit_halaman.get().strip():
                    buku.halaman = edit_halaman.get().strip()
                if edit_status.get():
                    buku.statusBaca = edit_status.get()
                muat_tabel(self.koleksi.daftarBuku)
                messagebox.showinfo("Sukses", f"Data '{buku.judul}' berhasil diperbarui.")
            except Exception as err:
                messagebox.showerror("Error", f"Gagal mengedit buku: {err}")

        def hapus_terpilih():
            buku = ambil_buku_terpilih()
            if not buku:
                messagebox.showwarning("Peringatan", "Pilih salah satu buku pada tabel terlebih dahulu.")
                return
            yakin = messagebox.askyesno("Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus buku '{buku.judul}'?")
            if yakin:
                self.koleksi.hapus_buku(buku.judul)
                muat_tabel(self.koleksi.daftarBuku)
                tampilkan_preview_cover(None)
                messagebox.showinfo("Terhapus", f"Buku '{buku.judul}' telah dihapus dari koleksi.")

        def tampilkan_list_judul():
            daftar_judul = self.koleksi.tampilkan_koleksi()
            teks_judul = "\n".join(f"- {j}" for j in daftar_judul) if daftar_judul else "(Koleksi kosong)"
            messagebox.showinfo("Daftar Judul Koleksi", teks_judul)

        tk.Button(edit_frame, text="Simpan Edit", command=simpan_edit, bg="#475569", fg="white", font=("Vogue", 9)).pack(side="left", padx=3)
        tk.Button(edit_frame, text="Hapus Buku", command=hapus_terpilih, bg="#475569", fg="white", font=("Vogue", 9)).pack(side="left", padx=3)

        bawah_frame = tk.Frame(main_frame, bg="#475569")
        bawah_frame.pack(fill="x", pady=(4, 0))

        tk.Button(bawah_frame, text="Lihat List Judul", command=tampilkan_list_judul, bg="#475569", fg="white", font=("Verdana", 9, "bold")).pack(side="left", padx=4)
        tk.Button(bawah_frame, text="Simpan JSON", command=self.aksi_simpan_data, bg="#475569", fg="white", font=("Verdana", 9, "bold")).pack(side="left", padx=4)
        tk.Button(bawah_frame, text="Menu Utama", command=self.tampilkan_halaman_utama, bg="#475569", fg="white", font=("Verdana", 9, "bold")).pack(side="right", padx=4)

        muat_tabel(self.koleksi.daftarBuku)

    def aksi_simpan_data(self):
        try:
            nama_file = self.koleksi.simpan_data()
            messagebox.showinfo("Tersimpan", f"Seluruh data koleksi berhasil disimpan ke '{nama_file}'.")
        except Exception as err:
            messagebox.showerror("Error", f"Gagal menyimpan data: {err}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKoleksiBuku(root)
    root.mainloop()
        