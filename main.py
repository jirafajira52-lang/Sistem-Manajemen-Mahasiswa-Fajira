from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox


# =========================================================
# MODEL: KELAS-KELAS OOP
# [1] CLASS: Mahasiswa, MahasiswaBeasiswa, dan ManajemenMahasiswa adalah class.
# [2] ATTRIBUTE: data seperti nim, nama, prodi, angkatan, dan _status.
# [3] METHOD: fungsi di dalam class seperti catat_nilai(), ubah_status(), dll.
# =========================================================

# [1] CLASS: cetak biru untuk objek mahasiswa.
class Mahasiswa:
    """Mewakili satu mahasiswa di kampus."""

    STATUS_VALID = ("Aktif", "Cuti", "Lulus", "Non-Aktif")

    # Skala konversi nilai angka (0-100) -> (huruf, bobot)
    SKALA_NILAI = (
        (85, "A", 4.0), (80, "B+", 3.5), (70, "B", 3.0),
        (65, "C+", 2.5), (55, "C", 2.0), (40, "D", 1.0), (0, "E", 0.0),
    )

    # [2] ATTRIBUTE dibuat dan diberi nilai di constructor (__init__).
    def __init__(self, nim, nama, prodi, angkatan, status="Aktif"):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.angkatan = angkatan
        # [3] ENCAPSULATION: _status dan _nilai dibuat sebagai atribut internal.
        self._status = status
        self._nilai = {}  # {mata_kuliah: (sks, angka)}

    # [3] ENCAPSULATION: property memberi akses baca terkontrol ke _status.
    @property
    def status(self):
        return self._status

    # [2] METHOD: perilaku/aksi yang dimiliki objek Mahasiswa.
    def aktif(self):
        return self._status == "Aktif"

    # [3] ENCAPSULATION: status hanya boleh diubah lewat method yang memvalidasi.
    def ubah_status(self, status_baru):
        if status_baru not in self.STATUS_VALID:
            return False
        self._status = status_baru
        return True

    # [3] ENCAPSULATION: nilai hanya bisa dicatat lewat method (dengan validasi).
    def catat_nilai(self, mata_kuliah, sks, angka):
        if not self.aktif():
            return False
        if not (0 <= angka <= 100) or sks <= 0:
            return False
        self._nilai[mata_kuliah] = (sks, angka)
        return True

    @classmethod
    def konversi_nilai(cls, angka):
        for batas, huruf, bobot in cls.SKALA_NILAI:
            if angka >= batas:
                return huruf, bobot
        return "E", 0.0

    def daftar_nilai(self):
        hasil = []
        for matkul, (sks, angka) in self._nilai.items():
            huruf, bobot = self.konversi_nilai(angka)
            hasil.append((matkul, sks, angka, huruf, bobot))
        return hasil

    @property
    def total_sks(self):
        return sum(sks for sks, _ in self._nilai.values())

    @property
    def ipk(self):
        if not self._nilai:
            return 0.0
        mutu = sum(sks * self.konversi_nilai(angka)[1]
                   for sks, angka in self._nilai.values())
        return mutu / self.total_sks

    def tampilkan_info(self):
        return (f"{self.nim} | {self.nama} | {self.prodi} | {self.angkatan} | "
                f"IPK {self.ipk:.2f} | {self.status}")


# [4] INHERITANCE: MahasiswaBeasiswa mewarisi class induk Mahasiswa.
class MahasiswaBeasiswa(Mahasiswa):
    """Inheritance: mewarisi atribut dan method dari Mahasiswa."""

    def __init__(self, nim, nama, prodi, angkatan, jenis_beasiswa,
                 ipk_minimum=3.0, status="Aktif"):
        super().__init__(nim, nama, prodi, angkatan, status)
        self.jenis_beasiswa = jenis_beasiswa
        self.ipk_minimum = ipk_minimum

    def memenuhi_syarat(self):
        return self.ipk >= self.ipk_minimum

    # [5] POLYMORPHISM: method tampilkan_info() menimpa (override) method induk.
    def tampilkan_info(self):
        return super().tampilkan_info() + f" | Beasiswa: {self.jenis_beasiswa}"


# [1] CLASS: class ManajemenMahasiswa mengelola data mahasiswa dan aktivitasnya.
class ManajemenMahasiswa:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_mahasiswa = {}
        self.riwayat = []

    def _catat(self, nim, nama, aksi, detail=""):
        self.riwayat.append({
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "nim": nim,
            "nama": nama,
            "aksi": aksi,
            "detail": detail,
        })

    def tambah_mahasiswa(self, mhs):
        if mhs.nim in self.daftar_mahasiswa:
            return False, "NIM sudah terdaftar."
        self.daftar_mahasiswa[mhs.nim] = mhs
        self._catat(mhs.nim, mhs.nama, "Tambah Data", mhs.prodi)
        return True, f"Mahasiswa '{mhs.nama}' berhasil ditambahkan."

    def ubah_mahasiswa(self, nim, nama, prodi, angkatan, jenis_beasiswa=None):
        mhs = self.daftar_mahasiswa.get(nim)
        if mhs is None:
            return False, "Mahasiswa tidak ditemukan."
        mhs.nama, mhs.prodi, mhs.angkatan = nama, prodi, angkatan
        if isinstance(mhs, MahasiswaBeasiswa) and jenis_beasiswa:
            mhs.jenis_beasiswa = jenis_beasiswa
        self._catat(nim, nama, "Ubah Data", prodi)
        return True, "Data mahasiswa berhasil diperbarui."

    def hapus_mahasiswa(self, nim):
        mhs = self.daftar_mahasiswa.pop(nim, None)
        if mhs is None:
            return False, "Mahasiswa tidak ditemukan."
        self._catat(nim, mhs.nama, "Hapus Data")
        return True, f"Mahasiswa '{mhs.nama}' berhasil dihapus."

    def cari(self, kata):
        kata = kata.strip().lower()
        if not kata:
            return list(self.daftar_mahasiswa.values())
        return [m for m in self.daftar_mahasiswa.values()
                if kata in m.nim.lower() or kata in m.nama.lower()
                or kata in m.prodi.lower()]

    def input_nilai(self, nim, mata_kuliah, sks, angka):
        mhs = self.daftar_mahasiswa.get(nim)
        if mhs is None:
            return False, "Mahasiswa tidak ditemukan."
        if not mhs.aktif():
            return False, f"Mahasiswa berstatus {mhs.status}, nilai tidak dapat dicatat."
        if not mhs.catat_nilai(mata_kuliah, sks, angka):
            return False, "Nilai harus 0-100 dan SKS harus lebih dari 0."
        huruf, _ = Mahasiswa.konversi_nilai(angka)
        self._catat(nim, mhs.nama, "Input Nilai", f"{mata_kuliah}: {angka} ({huruf})")
        return True, f"Nilai {mata_kuliah} untuk {mhs.nama} tersimpan ({huruf})."

    def ubah_status(self, nim, status_baru):
        mhs = self.daftar_mahasiswa.get(nim)
        if mhs is None:
            return False, "Mahasiswa tidak ditemukan."
        lama = mhs.status
        if not mhs.ubah_status(status_baru):
            return False, "Status tidak valid."
        self._catat(nim, mhs.nama, "Ubah Status", f"{lama} → {status_baru}")
        return True, f"Status {mhs.nama} diubah menjadi {status_baru}."

    def rata_rata_ipk(self):
        berpenilaian = [m.ipk for m in self.daftar_mahasiswa.values() if m.total_sks]
        return sum(berpenilaian) / len(berpenilaian) if berpenilaian else 0.0


# =========================================================
# GUI: Aplikasi desktop menggunakan Tkinter
# [1] CLASS: AplikasiMahasiswa adalah class untuk tampilan dan interaksi GUI.
# =========================================================

class AplikasiMahasiswa:
    BG = "#F4F7FB"
    SIDEBAR = "#14243A"
    PRIMARY = "#2563EB"
    TEXT = "#172B4D"
    MUTED = "#718096"
    WHITE = "#FFFFFF"

    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("1180x740")
        self.root.minsize(980, 640)
        self.root.configure(bg=self.BG)

        # [1] OBJECT: membuat objek dari class ManajemenMahasiswa.
        self.kampus = ManajemenMahasiswa("Kampus Pintar")
        self._nim_terpilih = None
        self._isi_data_awal()
        self._atur_style()
        self._buat_layout()
        self.tampilkan_halaman("dashboard")

    def _isi_data_awal(self):
        # [1] OBJECT: membuat objek Mahasiswa dan MahasiswaBeasiswa.
        a = Mahasiswa("24001", "Andi Pratama", "Informatika", 2024)
        b = MahasiswaBeasiswa("24002", "Budi Santoso", "Sistem Informasi", 2024,
                              "KIP Kuliah", 3.25)
        c = Mahasiswa("23001", "Citra Lestari", "Informatika", 2023)
        d = Mahasiswa("23002", "Dewi Anggraini", "Teknik Elektro", 2023, "Cuti")
        e = MahasiswaBeasiswa("22001", "Eko Wijaya", "Sistem Informasi", 2022,
                              "Prestasi Akademik", 3.5)
        a.catat_nilai("Pemrograman Dasar", 3, 88)
        a.catat_nilai("Matematika Diskrit", 3, 76)
        b.catat_nilai("Basis Data", 3, 92)
        b.catat_nilai("Algoritma", 4, 84)
        c.catat_nilai("Pemrograman Dasar", 3, 67)
        c.catat_nilai("Struktur Data", 3, 72)
        e.catat_nilai("Rekayasa Perangkat Lunak", 3, 90)
        e.catat_nilai("Jaringan Komputer", 3, 78)
        for m in (a, b, c, d, e):
            self.kampus.tambah_mahasiswa(m)
        self.kampus.riwayat.clear()  # data awal tidak dihitung sebagai aktivitas

    def _atur_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=self.WHITE, foreground=self.TEXT,
            fieldbackground=self.WHITE, rowheight=38, borderwidth=0,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading", background="#EAF0F8", foreground=self.TEXT,
            font=("Segoe UI", 9, "bold"), relief="flat", padding=(10, 12)
        )
        style.map("Treeview", background=[("selected", "#DBEAFE")],
                  foreground=[("selected", self.TEXT)])
        style.configure("TEntry", padding=8, font=("Segoe UI", 10))
        style.configure("TCombobox", padding=8, font=("Segoe UI", 10))

    def _buat_layout(self):
        self.sidebar = tk.Frame(self.root, bg=self.SIDEBAR, width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=self.SIDEBAR)
        brand.pack(fill="x", padx=22, pady=(28, 35))
        tk.Label(brand, text="🎓  KAMPUS", bg=self.SIDEBAR,
                 fg="#FFFFFF", font=("Segoe UI", 14, "bold")).pack(anchor="w")
        tk.Label(brand, text="MANAJEMEN MAHASISWA", bg=self.SIDEBAR,
                 fg="#9FB1C9", font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=29, pady=(4, 0))

        tk.Label(self.sidebar, text="MENU UTAMA", bg=self.SIDEBAR,
                 fg="#8295AE", font=("Segoe UI", 8, "bold")).pack(
                     anchor="w", padx=22, pady=(0, 10))

        self.nav_buttons = {}
        menu = [
            ("dashboard", "▦   Dashboard"),
            ("mahasiswa", "▤   Data Mahasiswa"),
            ("nilai", "✎   Nilai & IPK"),
            ("status", "⇄   Status Akademik"),
            ("riwayat", "◷   Riwayat Aktivitas"),
        ]
        for key, label in menu:
            btn = tk.Button(
                self.sidebar, text=label, anchor="w", relief="flat",
                bd=0, padx=22, pady=13, cursor="hand2",
                bg=self.SIDEBAR, fg="#D7E1EF",
                activebackground="#243B59", activeforeground="#FFFFFF",
                font=("Segoe UI", 10, "bold"),
                command=lambda k=key: self.tampilkan_halaman(k)
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[key] = btn

        tk.Frame(self.sidebar, bg="#30445E", height=1).pack(
            fill="x", padx=20, pady=(25, 15))
        tk.Label(self.sidebar, text="PRAKTIKUM OOP", bg=self.SIDEBAR,
                 fg="#9FB1C9", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=22)
        tk.Label(self.sidebar, text="Python • Tkinter", bg=self.SIDEBAR,
                 fg="#8295AE", font=("Segoe UI", 9)).pack(anchor="w", padx=22, pady=5)

        self.main = tk.Frame(self.root, bg=self.BG)
        self.main.pack(side="left", fill="both", expand=True)

        header = tk.Frame(self.main, bg=self.WHITE, height=72)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="Sistem Informasi Mahasiswa",
                 bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=30)
        tk.Label(header, text="ADMINISTRATOR  ●", bg=self.WHITE,
                 fg="#64748B", font=("Segoe UI", 9, "bold")).pack(
                     side="right", padx=30)

        self.content = tk.Frame(self.main, bg=self.BG)
        self.content.pack(fill="both", expand=True, padx=30, pady=25)

    # ---------- Helper UI ----------

    def _bersihkan_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _judul_halaman(self, judul, subjudul):
        tk.Label(self.content, text=judul, bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 21, "bold")).pack(anchor="w")
        tk.Label(self.content, text=subjudul, bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(5, 20))

    def _tombol(self, parent, teks, perintah, warna=None):
        return tk.Button(
            parent, text=teks, command=perintah, cursor="hand2",
            bg=warna or self.PRIMARY, fg="white", activebackground="#1D4ED8",
            activeforeground="white", relief="flat", bd=0,
            padx=16, pady=9, font=("Segoe UI", 9, "bold")
        )

    def _label_field(self, parent, teks):
        return tk.Label(parent, text=teks, bg=self.WHITE, fg=self.TEXT,
                        font=("Segoe UI", 9, "bold"))

    def tampilkan_halaman(self, halaman):
        self.halaman = halaman
        for key, btn in self.nav_buttons.items():
            btn.configure(bg="#243B59" if key == halaman else self.SIDEBAR)
        self._bersihkan_content()

        if halaman == "dashboard":
            self._halaman_dashboard()
        elif halaman == "mahasiswa":
            self._halaman_mahasiswa()
        elif halaman == "nilai":
            self._halaman_nilai()
        elif halaman == "status":
            self._halaman_status()
        elif halaman == "riwayat":
            self._halaman_riwayat()

    def _kartu_statistik(self, parent, judul, nilai, catatan, warna):
        card = tk.Frame(parent, bg=self.WHITE, highlightthickness=1,
                        highlightbackground="#E6ECF3", padx=18, pady=16)
        card.pack(side="left", fill="both", expand=True, padx=(0, 13))
        tk.Label(card, text=judul.upper(), bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(card, text=str(nilai), bg=self.WHITE, fg=warna,
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(8, 1))
        tk.Label(card, text=catatan, bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 8)).pack(anchor="w")

    def _buat_tabel(self, parent, kolom, lebar=None):
        wrap = tk.Frame(parent, bg=self.WHITE, highlightthickness=1,
                        highlightbackground="#E6ECF3")
        wrap.pack(fill="both", expand=True)
        tree = ttk.Treeview(wrap, columns=kolom, show="headings")
        for i, kol in enumerate(kolom):
            tree.heading(kol, text=kol.replace("_", " ").upper())
            tree.column(kol, width=(lebar[i] if lebar else 130),
                        anchor="w", stretch=True)
        scroll = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True, padx=1, pady=1)
        scroll.pack(side="right", fill="y")
        tree.tag_configure("Aktif", foreground="#15803D")
        tree.tag_configure("Cuti", foreground="#D97706")
        tree.tag_configure("Lulus", foreground="#2563EB")
        tree.tag_configure("Non-Aktif", foreground="#DC2626")
        return tree

    def _baris_mahasiswa(self, m):
        beasiswa = m.jenis_beasiswa if isinstance(m, MahasiswaBeasiswa) else "-"
        return (m.nim, m.nama, m.prodi, m.angkatan, f"{m.ipk:.2f}",
                m.status, beasiswa)

    # ---------- Dashboard ----------

    def _halaman_dashboard(self):
        self._judul_halaman("Dashboard", "Ringkasan informasi mahasiswa kampus.")
        data = self.kampus.daftar_mahasiswa.values()
        total = len(self.kampus.daftar_mahasiswa)
        aktif = sum(1 for m in data if m.aktif())
        rata = self.kampus.rata_rata_ipk()
        aktivitas = len(self.kampus.riwayat)

        cards = tk.Frame(self.content, bg=self.BG)
        cards.pack(fill="x", pady=(0, 22))
        self._kartu_statistik(cards, "Total Mahasiswa", total, "Seluruh data terdaftar", "#2563EB")
        self._kartu_statistik(cards, "Mahasiswa Aktif", aktif, "Berstatus aktif kuliah", "#0F9F6E")
        self._kartu_statistik(cards, "Rata-rata IPK", f"{rata:.2f}", "Dari mahasiswa bernilai", "#DC6B35")
        self._kartu_statistik(cards, "Aktivitas", aktivitas, "Perubahan tercatat", "#7C3AED")

        section = tk.Frame(self.content, bg=self.BG)
        section.pack(fill="both", expand=True)
        top = tk.Frame(section, bg=self.BG)
        top.pack(fill="x", pady=(0, 12))
        tk.Label(top, text="Daftar Mahasiswa", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        self._tombol(top, "Kelola Data Mahasiswa",
                     lambda: self.tampilkan_halaman("mahasiswa")).pack(side="right")
        tree = self._buat_tabel(
            section, ("nim", "nama", "prodi", "angkatan", "ipk", "status"),
            (90, 230, 170, 80, 70, 110))
        for m in self.kampus.daftar_mahasiswa.values():
            tree.insert("", "end", values=self._baris_mahasiswa(m)[:6], tags=(m.status,))

    # ---------- Data Mahasiswa (CRUD + cari) ----------

    def _halaman_mahasiswa(self):
        self._judul_halaman("Data Mahasiswa", "Tambah, ubah, hapus, dan cari data mahasiswa.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x", pady=(0, 13))

        self.var_cari = tk.StringVar()
        cari = ttk.Entry(bar, textvariable=self.var_cari, width=34)
        cari.pack(side="left", ipady=2)
        tk.Label(bar, text="  Cari NIM / nama / prodi", bg=self.BG,
                 fg=self.MUTED, font=("Segoe UI", 9)).pack(side="left")
        self.var_cari.trace_add("write", lambda *_: self._refresh_tabel_mahasiswa())

        self._tombol(bar, "Hapus", self._hapus_terpilih, "#DC2626").pack(side="right")
        self._tombol(bar, "Ubah", self._dialog_ubah_terpilih, "#D97706").pack(
            side="right", padx=8)
        self._tombol(bar, "+ Tambah Mahasiswa", lambda: self._dialog_mahasiswa()).pack(side="right")

        self.tree_mhs = self._buat_tabel(
            self.content,
            ("nim", "nama", "prodi", "angkatan", "ipk", "status", "beasiswa"),
            (80, 210, 160, 80, 65, 90, 150))
        self.tree_mhs.bind("<Double-1>", lambda _e: self._dialog_ubah_terpilih())
        self._refresh_tabel_mahasiswa()

    def _refresh_tabel_mahasiswa(self):
        if not hasattr(self, "tree_mhs") or not self.tree_mhs.winfo_exists():
            return
        for item in self.tree_mhs.get_children():
            self.tree_mhs.delete(item)
        for m in self.kampus.cari(self.var_cari.get()):
            self.tree_mhs.insert("", "end", values=self._baris_mahasiswa(m), tags=(m.status,))

    def _nim_dari_tabel(self):
        pilihan = self.tree_mhs.selection()
        if not pilihan:
            messagebox.showinfo("Pilih data", "Pilih satu mahasiswa pada tabel terlebih dahulu.",
                                parent=self.root)
            return None
        return str(self.tree_mhs.item(pilihan[0], "values")[0])

    def _dialog_ubah_terpilih(self):
        nim = self._nim_dari_tabel()
        if nim:
            self._dialog_mahasiswa(self.kampus.daftar_mahasiswa.get(nim))

    def _hapus_terpilih(self):
        nim = self._nim_dari_tabel()
        if not nim:
            return
        mhs = self.kampus.daftar_mahasiswa[nim]
        if not messagebox.askyesno("Konfirmasi hapus",
                                   f"Hapus data {mhs.nama} ({nim})?", parent=self.root):
            return
        sukses, pesan = self.kampus.hapus_mahasiswa(nim)
        (messagebox.showinfo if sukses else messagebox.showerror)(
            "Hapus Data" if sukses else "Gagal", pesan, parent=self.root)
        self.tampilkan_halaman("mahasiswa")

    def _dialog_mahasiswa(self, mhs=None):
        """Dialog tambah (mhs=None) atau ubah (mhs=objek Mahasiswa)."""
        ubah = mhs is not None
        dialog = tk.Toplevel(self.root)
        dialog.title("Ubah Mahasiswa" if ubah else "Tambah Mahasiswa")
        dialog.geometry("430x560")
        dialog.resizable(False, False)
        dialog.configure(bg=self.WHITE)
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Ubah Data Mahasiswa" if ubah else "Tambah Mahasiswa Baru",
                 bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w", padx=25, pady=(22, 5))
        tk.Label(dialog, text="Isi informasi mahasiswa di bawah ini.", bg=self.WHITE,
                 fg=self.MUTED, font=("Segoe UI", 9)).pack(anchor="w", padx=25, pady=(0, 12))

        fields = {}
        for key, label in [("nim", "NIM"), ("nama", "Nama lengkap"),
                           ("prodi", "Program studi"), ("angkatan", "Tahun angkatan")]:
            self._label_field(dialog, label).pack(anchor="w", padx=25, pady=(7, 4))
            entry = ttk.Entry(dialog)
            entry.pack(fill="x", padx=25)
            fields[key] = entry

        penerima = tk.BooleanVar(value=isinstance(mhs, MahasiswaBeasiswa))
        tk.Checkbutton(dialog, text="Penerima beasiswa", variable=penerima,
                       bg=self.WHITE, fg=self.TEXT, activebackground=self.WHITE,
                       state="disabled" if ubah else "normal").pack(anchor="w", padx=22, pady=10)
        self._label_field(dialog, "Jenis beasiswa (jika penerima)").pack(
            anchor="w", padx=25, pady=(0, 4))
        beasiswa_entry = ttk.Entry(dialog)
        beasiswa_entry.pack(fill="x", padx=25)

        if ubah:
            fields["nim"].insert(0, mhs.nim)
            fields["nim"].configure(state="disabled")
            fields["nama"].insert(0, mhs.nama)
            fields["prodi"].insert(0, mhs.prodi)
            fields["angkatan"].insert(0, str(mhs.angkatan))
            if isinstance(mhs, MahasiswaBeasiswa):
                beasiswa_entry.insert(0, mhs.jenis_beasiswa)
            else:
                beasiswa_entry.configure(state="disabled")

        def simpan():
            nim = mhs.nim if ubah else fields["nim"].get().strip().upper()
            nama = fields["nama"].get().strip()
            prodi = fields["prodi"].get().strip()
            if not nim or not nama or not prodi:
                messagebox.showwarning("Data belum lengkap",
                                       "NIM, nama, dan program studi wajib diisi.", parent=dialog)
                return
            try:
                angkatan = int(fields["angkatan"].get())
                if not 1990 <= angkatan <= datetime.now().year + 1:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Input tidak valid",
                                     "Tahun angkatan harus berupa angka tahun yang wajar.",
                                     parent=dialog)
                return
            jenis = beasiswa_entry.get().strip()
            if penerima.get() and not jenis:
                messagebox.showwarning("Data belum lengkap",
                                       "Jenis beasiswa wajib diisi untuk penerima beasiswa.",
                                       parent=dialog)
                return

            if ubah:
                sukses, pesan = self.kampus.ubah_mahasiswa(nim, nama, prodi, angkatan, jenis)
            else:
                if penerima.get():
                    baru = MahasiswaBeasiswa(nim, nama, prodi, angkatan, jenis)
                else:
                    baru = Mahasiswa(nim, nama, prodi, angkatan)
                sukses, pesan = self.kampus.tambah_mahasiswa(baru)
            if not sukses:
                messagebox.showerror("Gagal", pesan, parent=dialog)
                return
            dialog.destroy()
            self.tampilkan_halaman("mahasiswa")
            messagebox.showinfo("Berhasil", pesan, parent=self.root)

        self._tombol(dialog, "Simpan Perubahan" if ubah else "Simpan Mahasiswa",
                     simpan).pack(fill="x", padx=25, pady=(18, 22))

    # ---------- Nilai & IPK ----------

    def _opsi_mahasiswa(self, hanya_aktif=False):
        return [f"{m.nim} - {m.nama}" for m in self.kampus.daftar_mahasiswa.values()
                if not hanya_aktif or m.aktif()]

    def _halaman_nilai(self):
        self._judul_halaman("Nilai & IPK", "Catat nilai mata kuliah; IPK dihitung otomatis.")

        panel = tk.Frame(self.content, bg=self.WHITE, padx=25, pady=23,
                         highlightthickness=1, highlightbackground="#E6ECF3")
        panel.pack(fill="x", anchor="n")
        tk.Label(panel, text="Formulir Input Nilai", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 14))

        form = tk.Frame(panel, bg=self.WHITE)
        form.pack(fill="x")
        for i, teks in enumerate(["Mahasiswa", "Mata kuliah", "SKS", "Nilai (0-100)"]):
            self._label_field(form, teks).grid(row=0, column=i, sticky="w", padx=(0, 14), pady=4)
            form.columnconfigure(i, weight=3 if i < 2 else 1)

        pilih = ttk.Combobox(form, state="readonly", values=self._opsi_mahasiswa())
        pilih.grid(row=1, column=0, sticky="ew", padx=(0, 14), pady=(0, 14))
        matkul = ttk.Entry(form)
        matkul.grid(row=1, column=1, sticky="ew", padx=(0, 14), pady=(0, 14))
        sks = ttk.Entry(form, width=6)
        sks.grid(row=1, column=2, sticky="ew", padx=(0, 14), pady=(0, 14))
        angka = ttk.Entry(form, width=10)
        angka.grid(row=1, column=3, sticky="ew", pady=(0, 14))

        if self._nim_terpilih:
            for opsi in pilih["values"]:
                if opsi.startswith(self._nim_terpilih + " "):
                    pilih.set(opsi)

        def nim_pilihan():
            return pilih.get().split(" - ")[0] if pilih.get() else None

        def proses():
            nim = nim_pilihan()
            nama_mk = matkul.get().strip()
            if not nim or not nama_mk:
                messagebox.showwarning("Data belum lengkap",
                                       "Pilih mahasiswa dan isi nama mata kuliah.", parent=self.root)
                return
            try:
                nilai_sks = int(sks.get())
                nilai_angka = float(angka.get().replace(",", "."))
            except ValueError:
                messagebox.showerror("Input tidak valid",
                                     "SKS harus bilangan bulat dan nilai harus angka.", parent=self.root)
                return
            sukses, pesan = self.kampus.input_nilai(nim, nama_mk, nilai_sks, nilai_angka)
            if sukses:
                self._nim_terpilih = nim
                self.tampilkan_halaman("nilai")
                messagebox.showinfo("Nilai tersimpan", pesan, parent=self.root)
            else:
                messagebox.showerror("Gagal", pesan, parent=self.root)

        self._tombol(panel, "Simpan Nilai", proses, "#0F9F6E").pack(anchor="w")

        # Tabel nilai mahasiswa terpilih
        top = tk.Frame(self.content, bg=self.BG)
        top.pack(fill="x", pady=(20, 10))
        tk.Label(top, text="Transkrip Nilai", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        lbl_ipk = tk.Label(top, text="", bg=self.BG, fg=self.PRIMARY,
                           font=("Segoe UI", 11, "bold"))
        lbl_ipk.pack(side="right")
        tree = self._buat_tabel(self.content, ("mata_kuliah", "sks", "nilai", "huruf", "bobot"),
                                (280, 70, 90, 90, 90))

        def muat(_event=None):
            for item in tree.get_children():
                tree.delete(item)
            nim = nim_pilihan()
            mhs = self.kampus.daftar_mahasiswa.get(nim) if nim else None
            if mhs is None:
                lbl_ipk.config(text="Pilih mahasiswa untuk melihat transkrip")
                return
            self._nim_terpilih = nim
            for matkul_, s, a, huruf, bobot in mhs.daftar_nilai():
                tree.insert("", "end", values=(matkul_, s, f"{a:g}", huruf, f"{bobot:.1f}"))
            lbl_ipk.config(text=f"Total SKS: {mhs.total_sks}   |   IPK: {mhs.ipk:.2f}")
            if isinstance(mhs, MahasiswaBeasiswa):
                ok = "memenuhi" if mhs.memenuhi_syarat() else "belum memenuhi"
                lbl_ipk.config(text=lbl_ipk.cget("text") +
                               f"   |   Syarat beasiswa ({mhs.ipk_minimum}): {ok}")

        pilih.bind("<<ComboboxSelected>>", muat)
        muat()

    # ---------- Status Akademik ----------

    def _halaman_status(self):
        self._judul_halaman("Status Akademik", "Ubah status mahasiswa: Aktif, Cuti, Lulus, atau Non-Aktif.")
        panel = tk.Frame(self.content, bg=self.WHITE, padx=25, pady=23,
                         highlightthickness=1, highlightbackground="#E6ECF3")
        panel.pack(fill="x", anchor="n")
        tk.Label(panel, text="Formulir Perubahan Status", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 14))

        form = tk.Frame(panel, bg=self.WHITE)
        form.pack(fill="x")
        form.columnconfigure(0, weight=2)
        form.columnconfigure(1, weight=1)
        self._label_field(form, "Mahasiswa").grid(row=0, column=0, sticky="w", pady=4)
        self._label_field(form, "Status baru").grid(row=0, column=1, sticky="w", pady=4)
        pilih = ttk.Combobox(form, state="readonly", values=self._opsi_mahasiswa())
        pilih.grid(row=1, column=0, sticky="ew", padx=(0, 18), pady=(0, 14))
        status = ttk.Combobox(form, state="readonly", values=Mahasiswa.STATUS_VALID)
        status.grid(row=1, column=1, sticky="ew", pady=(0, 14))

        def proses():
            if not pilih.get() or not status.get():
                messagebox.showwarning("Data belum lengkap",
                                       "Pilih mahasiswa dan status baru.", parent=self.root)
                return
            nim = pilih.get().split(" - ")[0]
            sukses, pesan = self.kampus.ubah_status(nim, status.get())
            if sukses:
                self.tampilkan_halaman("status")
                messagebox.showinfo("Status diperbarui", pesan, parent=self.root)
            else:
                messagebox.showerror("Gagal", pesan, parent=self.root)

        self._tombol(panel, "Simpan Status", proses, "#D97706").pack(anchor="w")

        hint = tk.Frame(self.content, bg="#EAF2FF", padx=18, pady=14)
        hint.pack(fill="x", pady=18)
        tk.Label(hint, text="Petunjuk", bg="#EAF2FF", fg="#1D4ED8",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(hint, text="Nilai hanya dapat dicatat untuk mahasiswa berstatus Aktif. "
                            "Ubah status menjadi Aktif terlebih dahulu jika mahasiswa kembali dari cuti.",
                 bg="#EAF2FF", fg="#355477", font=("Segoe UI", 9),
                 wraplength=760, justify="left").pack(anchor="w", pady=(4, 0))

        tree = self._buat_tabel(self.content, ("nim", "nama", "prodi", "status"),
                                (90, 260, 200, 110))
        for m in self.kampus.daftar_mahasiswa.values():
            tree.insert("", "end", values=(m.nim, m.nama, m.prodi, m.status), tags=(m.status,))

    # ---------- Riwayat ----------

    def _halaman_riwayat(self):
        self._judul_halaman("Riwayat Aktivitas", "Daftar perubahan data, nilai, dan status mahasiswa.")
        tk.Label(self.content, text="Riwayat aktivitas", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 13))
        tree = self._buat_tabel(self.content, ("waktu", "nim", "nama", "aksi", "detail"),
                                (140, 80, 170, 110, 290))
        for item in reversed(self.kampus.riwayat):  # terbaru di atas
            tree.insert("", "end", values=(item["waktu"], item["nim"], item["nama"],
                                           item["aksi"], item["detail"]))


# [1] OBJECT: root adalah objek Tk; AplikasiMahasiswa(...) juga dibuat sebagai objek.
def jalankan():
    root = tk.Tk()
    AplikasiMahasiswa(root)
    root.mainloop()


if __name__ == "__main__":
    jalankan()
