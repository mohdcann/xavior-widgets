# Membuat berkas widget Xavior (widgets/*.json) dan index.json dari satu daftar di sini.
# Koordinat x, y, w, h adalah pecahan ukuran kartu (0..1); "ukuran" huruf adalah pecahan tinggi kartu.
# Jalankan: python tools/buat_widget.py
import json, os

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def t(isi, x, y, w, h, ukuran=0.14, tebal=False, warna="teks", rata="kiri"):
    return {"jenis": "teks", "isi": isi, "x": x, "y": y, "w": w, "h": h, "ukuran": ukuran, "tebal": tebal, "warna": warna, "rata": rata}

def w_(id, kategori, nama_id, nama_en, ket_id, ket_en, blok, latar="kartu", tujuan=None):
    d = {"id": id, "versi": 1, "kategori": kategori, "nama": {"id": nama_id, "en": nama_en}, "ket": {"id": ket_id, "en": ket_en}, "latar": latar, "blok": blok}
    if tujuan: d["tujuan"] = tujuan
    return d

W = [
    # ---------- Musik ----------
    w_("musik-ringkas", "musik", "Musik Ringkas", "Compact Music", "Sampul, judul, progres, dan kontrol", "Artwork, title, progress, and controls", [
        {"jenis": "sampul", "x": 0.04, "y": 0.12, "w": 0.26, "h": 0.76},
        t("{musik.judul}", 0.33, 0.12, 0.63, 0.2, 0.16, True),
        t("{musik.artis}", 0.33, 0.32, 0.63, 0.17, 0.12, False, "redup"),
        {"jenis": "bilah", "nilai": "musik", "x": 0.33, "y": 0.56, "w": 0.6, "h": 0.04, "warna": "teks"},
        {"jenis": "kontrol", "x": 0.4, "y": 0.64, "w": 0.46, "h": 0.28}], latar="musik"),
    w_("musik-waktu", "musik", "Musik dan Waktu", "Music and Time", "Judul lagu dengan posisi dan durasi", "Track title with position and length", [
        {"jenis": "sampul", "x": 0.04, "y": 0.12, "w": 0.26, "h": 0.76},
        t("{musik.judul}", 0.33, 0.14, 0.63, 0.22, 0.17, True),
        t("{musik.artis}", 0.33, 0.36, 0.63, 0.18, 0.13, False, "redup"),
        t("{musik.posisi}", 0.33, 0.62, 0.3, 0.16, 0.11, False, "redup"),
        t("{musik.durasi}", 0.63, 0.62, 0.3, 0.16, 0.11, False, "redup", "kanan"),
        {"jenis": "bilah", "nilai": "musik", "x": 0.33, "y": 0.8, "w": 0.6, "h": 0.04, "warna": "musik"}], tujuan="music"),
    w_("musik-kendali", "musik", "Kendali Musik", "Music Controls", "Judul di tengah dan tombol besar", "Centered title with large buttons", [
        t("{musik.judul}", 0.06, 0.12, 0.88, 0.22, 0.16, True, "teks", "tengah"),
        t("{musik.artis}", 0.06, 0.33, 0.88, 0.17, 0.12, False, "redup", "tengah"),
        {"jenis": "kontrol", "x": 0.22, "y": 0.55, "w": 0.56, "h": 0.34}], latar="musik"),
    # ---------- Sistem ----------
    w_("cpu-cincin", "sistem", "CPU Cincin", "CPU Ring", "Beban prosesor dalam cincin", "Processor load as a ring", [
        {"jenis": "cincin", "nilai": "cpu", "teks": "{cpu.persen}", "x": 0.04, "y": 0.1, "w": 0.3, "h": 0.8, "ukuran": 0.15, "warna": "cyan"},
        t("CPU", 0.38, 0.24, 0.58, 0.2, 0.15, True),
        t("{proses.1.nama}", 0.38, 0.48, 0.58, 0.17, 0.11, False, "redup")]),
    w_("ram-cincin", "sistem", "RAM Cincin", "RAM Ring", "Memori terpakai dalam cincin", "Memory in use as a ring", [
        {"jenis": "cincin", "nilai": "ram", "teks": "{ram.persen}", "x": 0.04, "y": 0.1, "w": 0.3, "h": 0.8, "ukuran": 0.15, "warna": "jingga"},
        t("RAM", 0.38, 0.24, 0.58, 0.2, 0.15, True),
        t("{ram.terpakai}", 0.38, 0.48, 0.58, 0.17, 0.11, False, "redup")]),
    w_("cpu-grafik", "sistem", "CPU Grafik", "CPU Graph", "Riwayat beban prosesor 60 detik", "Processor load over 60 seconds", [
        t("CPU", 0.06, 0.1, 0.4, 0.2, 0.14, True, "cyan"),
        t("{cpu.persen}", 0.5, 0.1, 0.44, 0.2, 0.14, True, "teks", "kanan"),
        {"jenis": "grafik", "seri": "cpu", "x": 0.04, "y": 0.38, "w": 0.92, "h": 0.52, "warna": "cyan"}]),
    w_("ram-bilah", "sistem", "RAM Bilah", "RAM Bar", "Memori terpakai dengan bilah", "Memory in use with a bar", [
        t("RAM", 0.06, 0.12, 0.4, 0.2, 0.14, True, "jingga"),
        t("{ram.persen}", 0.5, 0.12, 0.44, 0.2, 0.14, True, "teks", "kanan"),
        {"jenis": "bilah", "nilai": "ram", "x": 0.06, "y": 0.48, "w": 0.88, "h": 0.07, "warna": "jingga"},
        t("{ram.terpakai} / {ram.total}", 0.06, 0.66, 0.88, 0.18, 0.11, False, "redup")]),
    w_("jaringan", "sistem", "Jaringan", "Network", "Kecepatan unduh dan unggah", "Download and upload speed", [
        t("↓ {net.turun}", 0.06, 0.08, 0.88, 0.2, 0.13, True, "biru"),
        t("↑ {net.naik}", 0.06, 0.28, 0.88, 0.2, 0.13, True, "cyan"),
        {"jenis": "grafik", "seri": "net", "x": 0.04, "y": 0.55, "w": 0.92, "h": 0.38, "warna": "biru"}]),
    w_("disk", "sistem", "Disk", "Disk", "Ruang bebas drive sistem", "Free space on the system drive", [
        t("Disk", 0.06, 0.12, 0.4, 0.2, 0.14, True, "jingga"),
        t("{disk.bebas}", 0.06, 0.34, 0.88, 0.24, 0.2, True),
        {"jenis": "bilah", "nilai": "disk", "x": 0.06, "y": 0.66, "w": 0.88, "h": 0.06, "warna": "jingga"},
        t("{disk.total}", 0.06, 0.76, 0.88, 0.16, 0.1, False, "redup")]),
    w_("proses-teratas", "sistem", "Proses Teratas", "Top Processes", "Tiga aplikasi yang paling banyak memakai memori", "The three apps using the most memory", [
        {"jenis": "daftar", "x": 0.06, "y": 0.1, "w": 0.88, "h": 0.8, "ukuran": 0.13, "baris": [
            {"label": "{proses.1.nama}", "nilai": "{proses.1.ukuran}"},
            {"label": "{proses.2.nama}", "nilai": "{proses.2.ukuran}"},
            {"label": "{proses.3.nama}", "nilai": "{proses.3.ukuran}"}]}]),
    # ---------- Waktu ----------
    w_("jam-besar", "waktu", "Jam Besar", "Big Clock", "Jam dan menit dalam dua panel", "Hours and minutes in two panels", [
        {"jenis": "kotak", "x": 0.05, "y": 0.1, "w": 0.43, "h": 0.8, "alfa": 0.1, "radius": 0.2},
        {"jenis": "kotak", "x": 0.52, "y": 0.1, "w": 0.43, "h": 0.8, "alfa": 0.1, "radius": 0.2},
        t("{jam.jam}", 0.05, 0.1, 0.43, 0.8, 0.5, True, "teks", "tengah"),
        t("{jam.menit}", 0.52, 0.1, 0.43, 0.8, 0.5, True, "teks", "tengah")]),
    w_("jam-analog", "waktu", "Jam Analog", "Analog Clock", "Jam berjarum dengan tanggal", "Clock hands with the date", [
        {"jenis": "jam", "x": 0.04, "y": 0.08, "w": 0.3, "h": 0.84, "gaya": "terang"},
        t("{tanggal.harip}", 0.38, 0.22, 0.58, 0.2, 0.13, True, "merah"),
        t("{tanggal.tgl} {tanggal.bulan}", 0.38, 0.44, 0.58, 0.3, 0.24, False)], tujuan="calendar"),
    w_("tahun-titik", "waktu", "Tahun dalam Titik", "Year in Dots", "Setiap titik satu bagian tahun yang sudah lewat", "Each dot is part of the year gone by", [
        {"jenis": "titik", "nilai": "tahun", "kolom": 26, "baris": 5, "x": 0.04, "y": 0.08, "w": 0.92, "h": 0.6, "warna": "aksen"},
        t("{tanggal.tahun}", 0.06, 0.72, 0.4, 0.2, 0.12, False, "redup"),
        t("{tahun.sisa} hari lagi", 0.46, 0.72, 0.48, 0.2, 0.12, False, "redup", "kanan")]),
    w_("bulan-titik", "waktu", "Bulan dalam Titik", "Month in Dots", "Hari-hari bulan ini dalam titik", "This month's days as dots", [
        {"jenis": "titik", "nilai": "bulan", "kolom": 16, "baris": 2, "x": 0.04, "y": 0.12, "w": 0.92, "h": 0.5, "warna": "aksen"},
        t("{tanggal.bulan}", 0.06, 0.7, 0.4, 0.2, 0.12, False, "redup"),
        t("{bulan.sisa} hari lagi", 0.46, 0.7, 0.48, 0.2, 0.12, False, "redup", "kanan")]),
    w_("pomodoro", "waktu", "Pomodoro", "Pomodoro", "Sisa waktu fokus dengan cincin", "Focus time left with a ring", [
        {"jenis": "cincin", "nilai": "fokus", "x": 0.04, "y": 0.12, "w": 0.28, "h": 0.76, "warna": "jingga", "tebal": 0.09},
        t("{fokus.status}", 0.36, 0.14, 0.6, 0.2, 0.13, True, "jingga"),
        t("{fokus.sisa}", 0.36, 0.36, 0.6, 0.44, 0.36, False)], tujuan="timer"),
    # ---------- Kalender ----------
    w_("agenda-hari-ini", "kalender", "Agenda Hari Ini", "Today's Agenda", "Tanggal dan tiga agenda berikutnya", "Date and the next three events", [
        t("{tanggal.hari}", 0.03, 0.12, 0.22, 0.18, 0.12, True, "merah", "tengah"),
        t("{tanggal.tgl}", 0.03, 0.3, 0.22, 0.42, 0.32, False, "teks", "tengah"),
        {"jenis": "daftar", "x": 0.28, "y": 0.1, "w": 0.68, "h": 0.8, "ukuran": 0.115, "warna": "jingga", "baris": [
            {"label": "{agenda.1.judul}", "nilai": "{agenda.1.waktu}", "garis": True},
            {"label": "{agenda.2.judul}", "nilai": "{agenda.2.waktu}", "garis": True},
            {"label": "{agenda.3.judul}", "nilai": "{agenda.3.waktu}", "garis": True}]}], tujuan="calendar"),
    # ---------- Cuaca ----------
    w_("cuaca-ringkas", "cuaca", "Cuaca Ringkas", "Compact Weather", "Suhu, kondisi, dan suhu tertinggi/terendah", "Temperature, conditions, and high/low", [
        t("{cuaca.kota}", 0.06, 0.1, 0.6, 0.18, 0.12, True),
        {"jenis": "ikon", "ikon": "cuaca", "x": 0.72, "y": 0.1, "w": 0.22, "h": 0.36},
        t("{cuaca.suhu}", 0.05, 0.3, 0.6, 0.4, 0.34, False),
        t("{cuaca.kondisi}", 0.06, 0.74, 0.88, 0.17, 0.1, False, "redup")], latar="aksen", tujuan="weather"),
    w_("cuaca-rinci", "cuaca", "Cuaca Rinci", "Weather Details", "Terasa, kelembapan, dan angin", "Feels like, humidity, and wind", [
        t("{cuaca.suhu}", 0.03, 0.2, 0.32, 0.6, 0.3, True, "teks", "tengah"),
        {"jenis": "daftar", "x": 0.38, "y": 0.12, "w": 0.56, "h": 0.76, "ukuran": 0.12, "baris": [
            {"label": "Terasa", "nilai": "{cuaca.terasa}"},
            {"label": "Lembap", "nilai": "{cuaca.lembap}"},
            {"label": "Angin", "nilai": "{cuaca.angin}"}]}], tujuan="weather"),
]

os.makedirs(os.path.join(AKAR, "widgets"), exist_ok=True)
for d in W:
    with open(os.path.join(AKAR, "widgets", d["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
with open(os.path.join(AKAR, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"versi": 1, "widget": W}, f, ensure_ascii=False, indent=1)
print(len(W), "widget")
