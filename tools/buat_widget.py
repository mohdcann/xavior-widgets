# Membuat berkas widget Xavior (widgets/*.json) dan index.json dari satu daftar di sini.
# Koordinat x, y, w, h adalah pecahan ukuran kartu (0..1); "ukuran" huruf adalah pecahan tinggi kartu.
# Jalankan: python tools/buat_widget.py
import json, os

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def t(isi, x, y, w, h, ukuran=0.14, tebal=False, warna="teks", rata="kiri"):
    return {"jenis": "teks", "isi": isi, "x": x, "y": y, "w": w, "h": h, "ukuran": ukuran, "tebal": tebal, "warna": warna, "rata": rata}

def w_(id, kategori, nama_id, nama_en, ket_id, ket_en, blok, latar="kartu", tujuan=None, bawaan=None, ukuran_sah=None):
    d = {"id": id, "versi": 1, "kategori": kategori, "nama": {"id": nama_id, "en": nama_en}, "ket": {"id": ket_id, "en": ket_en}, "latar": latar, "blok": blok}
    if tujuan: d["tujuan"] = tujuan
    if bawaan: d["bawaan"] = bawaan
    if ukuran_sah: d["ukuranSah"] = ukuran_sah
    return d

def wb(id, wid, kategori, nama_id, nama_en, ket_id, ket_en, bawaan="2x1", ukuran_sah=None, tujuan=None):
    return w_(id, kategori, nama_id, nama_en, ket_id, ket_en, [
        {"jenis": "bawaan", "id": wid, "x": 0.0, "y": 0.0, "w": 1.0, "h": 1.0}
    ], latar="kartu", tujuan=tujuan, bawaan=bawaan, ukuran_sah=ukuran_sah)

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
    # ---------- Widget Non-Default Bawaan (dipindah ke GitHub agar bisa diunduh sesuai kebutuhan) ----------
    wb("sholat-berikutnya", "prayer", "waktu", "Sholat Berikutnya", "Next Prayer", "Hitung mundur waktu sholat berikutnya", "Countdown to the next prayer time", "2x1", ["2x1", "2x2"], "prayer"),
    wb("air-minum", "water", "waktu", "Air Minum", "Water Intake", "Target hidrasi harian & tambah gelas cepat", "Daily hydration goal & quick glass logger", "1x1", ["1x1", "2x1"], "water"),
    wb("fokus-timer", "focus", "waktu", "Timer Fokus", "Focus Timer", "Sisa waktu sesi fokus & tombol mulai cepat", "Active focus session countdown & quick start", "2x1", ["1x1", "2x1"], "timer"),
    wb("jam-dunia", "worldclock", "waktu", "Jam Dunia", "World Clock", "Waktu lintas kota dunia secara langsung", "Live times across world cities", "2x1", ["2x1", "2x2"], "timer"),
    wb("fase-bulan", "moon", "waktu", "Fase Bulan", "Moon Phase", "Iluminasi dan fase bulan hari ini", "Current moon phase and illumination", "1x1", ["1x1", "2x1"], "weather"),
    wb("hitung-mundur", "countdown", "waktu", "Hitung Mundur", "Countdown", "Hari tersisa menuju acara penting", "Days remaining until your target event", "2x1", ["1x1", "2x1"], "calendar"),
    wb("jam-flip", "flipclock", "waktu", "Jam Flip", "Flip Clock", "Jam kartu flip klasik dua panel", "Classic split-flap flip clock", "2x1", ["2x1", "2x2"]),
    wb("jam-matriks", "dotclock", "waktu", "Jam Matriks", "Dot-Matrix Clock", "Jam titik LED bergaya matriks modern", "Modern LED dot-matrix digital clock", "2x1", ["2x1"]),
    wb("jam-tipografi", "typoclock", "waktu", "Jam Tipografi", "Typographic Clock", "Jam besar bertipografi editorial kontras tinggi", "High-contrast editorial typographic clock", "1x1", ["1x1", "2x1"]),
    wb("jam-minimalis", "minclock", "waktu", "Jam Minimalis", "Minimal Clock", "Jam analog minimalis berwajah bersih", "Clean minimalist analog clock face", "1x1", ["1x1", "2x2"]),
    wb("progres-bulan", "monthprog", "waktu", "Progres Bulan", "Month Progress", "Persentase hari berjalan pada bulan ini", "Percentage of days elapsed this month", "2x1", ["1x1", "2x1"]),
    wb("progres-tahun", "yearprog", "waktu", "Progres Tahun", "Year Progress", "Persentase perjalanan tahun ini", "Percentage of the current year completed", "2x1", ["1x1", "2x1"]),
    wb("studio-pomodoro", "pomodoro", "waktu", "Studio Pomodoro", "Pomodoro Studio", "Kontrol sesi fokus & istirahat lengkap", "Full focus and break Pomodoro controls", "2x2", ["2x1", "2x2"], "timer"),
    wb("kalender-jadwal", "calstrip", "kalender", "Kalender Jadwal", "Calendar Split", "Tanggal hari ini berdampingan dengan jadwal", "Today's date paired with upcoming schedule", "2x1", ["2x1", "2x2"], "calendar"),
    wb("garis-minggu-klasik", "calgaris-klasik", "kalender", "Garis Minggu · Klasik", "Week Line · Classic", "Bulan besar, deret minggu, dan acara berikut", "Big month, week strip, and next event", "2x1", ["2x1", "2x2"], "calendar"),
    wb("garis-minggu-agenda", "calgaris-agenda", "kalender", "Garis Minggu · Agenda", "Week Line · Agenda", "Deret minggu dengan daftar acara hari terpilih", "Week strip with the selected day's events", "2x1", ["2x1", "2x2"], "calendar"),
    wb("garis-minggu-kompak", "calgaris-kompak", "kalender", "Garis Minggu · Kompak", "Week Line · Compact", "Deret minggu ringkas dan kartu acara berikut", "Compact week strip with next-event card", "2x1", ["2x1"], "calendar"),
    wb("cuaca-horizon", "wxhorizon", "cuaca", "Cuaca Horizon", "Horizon Weather", "Prakiraan cuaca dengan lintasan matahari", "Weather forecast with sun horizon arc", "2x1", ["2x1", "2x2"], "weather"),
    wb("angin", "wind", "cuaca", "Angin", "Wind", "Arah kompas dan kecepatan angin saat ini", "Live wind compass direction and speed", "1x1", ["1x1", "2x1"], "weather"),
    wb("musik-piringan", "vinyl", "musik", "Musik Piringan", "Vinyl Music", "Piringan hitam berputar dengan sampul album", "Spinning vinyl record with album artwork", "2x1", ["1x1", "2x1", "2x2"], "music"),
    wb("suara-ambien", "ambient", "musik", "Suara Ambien", "Ambient Sound", "Putar suara hujan, kafe, dan fokus cepat", "Quick ambient rain, cafe, and focus audio", "2x1", ["1x1", "2x1"], "timer"),
    wb("kamera-cermin", "camera", "sistem", "Cermin Kamera", "Camera Mirror", "Pratinjau cepat webcam sebelum rapat", "Quick live webcam mirror before meetings", "2x2", ["1x1", "2x1", "2x2"]),
    wb("monitor-cpu", "cpu", "sistem", "Monitor CPU", "CPU Monitor", "Beban prosesor real-time dengan grafik", "Real-time processor load with sparkline", "2x1", ["1x1", "2x1"]),
    wb("monitor-ram", "ram", "sistem", "Monitor RAM", "RAM Monitor", "Pemakaian memori sistem saat ini", "Live system memory usage meter", "2x1", ["1x1", "2x1"]),
    wb("penyimpanan-disk", "disk", "sistem", "Penyimpanan Disk", "Disk Storage", "Kapasitas ruang tersisa pada drive utama", "Available free space on your primary drive", "2x1", ["1x1", "2x1"]),
    wb("kecepatan-jaringan", "net", "sistem", "Kecepatan Jaringan", "Network Speed", "Lalu lintas unduh dan unggah langsung", "Live download and upload throughput", "2x1", ["1x1", "2x1"]),
    wb("aplikasi-teratas", "topapps", "sistem", "Aplikasi Teratas", "Top Apps", "Aplikasi dengan pemakaian memori tertinggi", "Top applications by memory usage", "2x2", ["2x1", "2x2"]),
]

GAYA = [
    {"id": "gikon-duotone", "saring": "rumah", "grup": "gikon", "nama": {"id": "Duotone Modern", "en": "Modern Duotone"}, "ket": {"id": "Dua lapisan warna kontras dengan bayangan pastel lembut", "en": "Dual depth layers with soft pastel backdrop tint"}, "versi": 1},
    {"id": "gikon-3d", "saring": "rumah", "grup": "gikon", "nama": {"id": "3D Penuh", "en": "Full 3D"}, "ket": {"id": "Setiap halaman memakai ikon 3D berubin berwarna", "en": "Every page uses a coloured 3D tile icon"}, "versi": 1, "pro": True},
    {"id": "msk-warna", "saring": "musik", "grup": "musik", "nama": {"id": "Warna Sampul", "en": "Cover Colour"}, "ket": {"id": "Gradasi tenang dari warna sampul album", "en": "A calm gradient from the album cover colours"}, "versi": 1},
    {"id": "msk-latarfs", "saring": "musik", "grup": "musik-latar", "nama": {"id": "Album Art", "en": "Album Art"}, "ket": {"id": "Sampul album buram yang digelapkan di latar musik & lirik", "en": "Darkened blurred album cover background for music & lyrics"}, "versi": 1},
    {"id": "lrk-baris", "saring": "musik", "grup": "lirik", "nama": {"id": "Baris Penuh", "en": "Full Line"}, "ket": {"id": "Satu baris lirik menyala sekaligus", "en": "A whole line of lyrics lights up at once"}, "versi": 1},
    {"id": "wx-polos", "saring": "cuaca", "grup": "cuaca", "nama": {"id": "Warna Statis", "en": "Static Colour"}, "ket": {"id": "Warna latar sesuai cuaca tanpa animasi", "en": "Weather-matched background colour without animation"}, "versi": 1},
    {"id": "cal-week", "saring": "cuaca", "grup": "kalender", "nama": {"id": "Minggu", "en": "Week"}, "ket": {"id": "Satu baris berisi tujuh hari minggu ini", "en": "One row with the seven days of this week"}, "versi": 1},
    {"id": "cal-list", "saring": "cuaca", "grup": "kalender", "nama": {"id": "Daftar", "en": "List"}, "ket": {"id": "Daftar kronologis agenda dan jadwal mendatang", "en": "Chronological list of upcoming events and schedules"}, "versi": 1},
    {"id": "cal-line-klasik", "saring": "cuaca", "grup": "kalender", "nama": {"id": "Garis Minggu · Klasik", "en": "Week Line · Classic"}, "ket": {"id": "Bulan besar, deret minggu, acara berikut", "en": "Big month, week row, next event"}, "versi": 1},
    {"id": "cal-line-agenda", "saring": "cuaca", "grup": "kalender", "nama": {"id": "Garis Minggu · Agenda", "en": "Week Line · Agenda"}, "ket": {"id": "Deret minggu dan acara hari terpilih", "en": "Week row with the selected day's events"}, "versi": 1},
    {"id": "cal-line-kompak", "saring": "cuaca", "grup": "kalender", "nama": {"id": "Garis Minggu · Kompak", "en": "Week Line · Compact"}, "ket": {"id": "Deret minggu dan kartu acara berikut", "en": "Week row with a next-event card"}, "versi": 1},
    {"id": "sholat-B", "saring": "tugas", "grup": "sholat", "nama": {"id": "Lima Kotak", "en": "Five Tiles"}, "ket": {"id": "Lima kotak waktu sholat sejajar dengan ikonnya", "en": "Five prayer tiles side by side, each with its own icon"}, "versi": 1},
    {"id": "tugas-B", "saring": "tugas", "grup": "tugas", "nama": {"id": "Dua Kolom", "en": "Two Columns"}, "ket": {"id": "Tugas yang belum di kiri, yang selesai di kanan", "en": "Open tasks on the left, finished ones on the right"}, "versi": 1},
    {"id": "tugas-C", "saring": "tugas", "grup": "tugas", "nama": {"id": "Satu Tugas di Depan", "en": "One Task Up Front"}, "ket": {"id": "Tugas sekarang menonjol, antrean berikutnya di sampingnya", "en": "The current task stands out, the queue sits beside it"}, "versi": 1},
    {"id": "tugas-D", "saring": "tugas", "grup": "tugas", "nama": {"id": "Daftar dan Progres", "en": "List and Progress"}, "ket": {"id": "Daftar centang biasa dengan bilah kemajuan di atas", "en": "A plain checklist with a progress bar on top"}, "versi": 1},
    {"id": "note-B", "saring": "tugas", "grup": "catatan", "nama": {"id": "Kartu Kisi", "en": "Card Grid"}, "ket": {"id": "Kisi dua kolom kartu catatan gelap dengan pita emas", "en": "Two-column grid of dark note cards with a warm amber strip"}, "versi": 1},
    {"id": "note-C", "saring": "tugas", "grup": "catatan", "nama": {"id": "Panel Terpisah", "en": "Split Reader"}, "ket": {"id": "Daftar ringkas di kiri dengan kanvas baca utuh di kanan", "en": "Compact note list on the left with a full reading canvas"}, "versi": 1},
    {"id": "klip-A", "saring": "rak", "grup": "rak", "nama": {"id": "Tiga Kartu", "en": "Three Cards"}, "ket": {"id": "Tiga kartu sejajar untuk berkas & klip", "en": "Three side-by-side cards for files and clips"}, "versi": 1},
    {"id": "klip-B", "saring": "rak", "grup": "rak", "nama": {"id": "Baris Rapi", "en": "Tidy Rows"}, "ket": {"id": "Baris rapi dengan berkas berbentuk kapsul", "en": "Tidy rows with files as capsules"}, "versi": 1},
    {"id": "notif-B", "saring": "rak", "grup": "notif", "nama": {"id": "Tumpukan Kartu", "en": "Stacked Cards"}, "ket": {"id": "Kartu bertumpuk dengan saring Semua atau Belum dibaca", "en": "Stacked cards with an All or Unread filter"}, "versi": 1},
]

SUARA_BASE = "https://github.com/mohdcann/xavior-widgets/releases/download/suara-paket/"
SUARA = [
    {"id": "jarvis", "nama": "Jarvis", "bahasa": "en", "sumber": "Xavior", "bawaan": True, "onnx": "en_GB-jarvis_stealth-medium.onnx", "warna": "#38BDF8", "tag": {"id": "Tegas & Cerdas", "en": "Sharp & Intelligent"}, "ket": {"id": "Suara asisten Inggris bergaya Jarvis yang ikonik, tegas, dan berkarakter.", "en": "Iconic British assistant voice with crisp, confident delivery."}, "url": SUARA_BASE + "suara-jarvis-1.0.0.zip", "contoh": SUARA_BASE + "contoh-jarvis.wav", "ukuran": 58572271, "sha256": "5a84b8c74ea2d722aba9b8141778ebeab2121f57aa4e801f837db8d456545470"},
    {"id": "aura", "nama": "Aura", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-xavior_aura-medium.onnx", "warna": "#60A5FA", "tag": {"id": "Natural & Hangat", "en": "Natural & Warm"}, "ket": {"id": "Suara standar VALSUR yang jernih, lembut, dan enak didengar setiap hari.", "en": "Signature VALSUR voice: clear, warm, and comfortable for daily use."}, "url": SUARA_BASE + "suara-aura-1.0.0.zip", "contoh": SUARA_BASE + "contoh-aura.mp3", "ukuran": 58494714, "sha256": "2415e046721173744c652cdc00d6363212f66ce9eb15ac3450bc6b98c7b7efbd"},
    {"id": "nova", "nama": "Nova", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_nova-medium.onnx", "warna": "#A78BFA", "tag": {"id": "Modern & Jernih", "en": "Modern & Crisp"}, "ket": {"id": "Artikulasi tajam dan modern, pas untuk informasi singkat dan cepat.", "en": "Sharp modern articulation suited for concise briefings."}, "url": SUARA_BASE + "suara-nova-1.0.0.zip", "contoh": SUARA_BASE + "contoh-nova.mp3", "ukuran": 58480151, "sha256": "32074fdad368e066553cad75a4fc01ba65a051b8e305435bd65d2b1211d5c8ce"},
    {"id": "piksel", "nama": "Piksel", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_piksel-medium.onnx", "warna": "#34D399", "tag": {"id": "Presisi & Cepat", "en": "Precise & Fast"}, "ket": {"id": "Tempo lincah dengan pengucapan teknis yang presisi.", "en": "Brisk pacing with crisp, technical pronunciation."}, "url": SUARA_BASE + "suara-piksel-1.0.0.zip", "contoh": SUARA_BASE + "contoh-piksel.mp3", "ukuran": 58489523, "sha256": "54f3ff4216a63b94eaee8df1e8022f45fa2b6be3d4d1177f8bc96f539e1e2620"},
    {"id": "lyra", "nama": "Lyra", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_lyra-medium.onnx", "warna": "#F472B6", "tag": {"id": "Ceria & Ramah", "en": "Cheerful & Friendly"}, "ket": {"id": "Intonasi ceria dan bersahabat untuk obrolan asisten sehari-hari.", "en": "Upbeat, approachable tone for everyday assistant chats."}, "url": SUARA_BASE + "suara-lyra-1.0.0.zip", "contoh": SUARA_BASE + "contoh-lyra.mp3", "ukuran": 58490199, "sha256": "7b335e0e38ed9336e749cb21aeb07c35210cfc8b069b2908915536bb11370d63"},
    {"id": "sora", "nama": "Sora", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_sora-medium.onnx", "warna": "#22D3EE", "tag": {"id": "Melodis & Santai", "en": "Melodic & Relaxed"}, "ket": {"id": "Alunan suara santai dan tenang untuk menemani fokus.", "en": "Calm, melodic delivery tailored for focus sessions."}, "url": SUARA_BASE + "suara-sora-1.0.0.zip", "contoh": SUARA_BASE + "contoh-sora.mp3", "ukuran": 58485515, "sha256": "65a7bca7705bda0be8683515f2bf839004fc005a0f93914da3e3be7b0a6bfa4b"},
    {"id": "mentari", "nama": "Mentari", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_mentari-medium.onnx", "warna": "#FBBF24", "tag": {"id": "Terang & Semangat", "en": "Bright & Energetic"}, "ket": {"id": "Karakter vokal cerah dan penuh semangat untuk pagi hari.", "en": "Bright, energetic vocal character to kick-start your day."}, "url": SUARA_BASE + "suara-mentari-1.0.0.zip", "contoh": SUARA_BASE + "contoh-mentari.mp3", "ukuran": 58565665, "sha256": "2243ac502d22d44fa8223cf021ffedc34fff6321fd1c0e6da01911149ae98b45"},
    {"id": "lintang", "nama": "Lintang", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_lintang-medium.onnx", "warna": "#818CF8", "tag": {"id": "Berwibawa & Jelas", "en": "Authoritative & Clear"}, "ket": {"id": "Vokal tegas dan berwibawa untuk laporan dan ringkasan penting.", "en": "Confident, authoritative voice for reports and summaries."}, "url": SUARA_BASE + "suara-lintang-1.0.0.zip", "contoh": SUARA_BASE + "contoh-lintang.mp3", "ukuran": 58639950, "sha256": "cfac25a2ba2ed77d047f54ccb9df3f143a3ff149728938ca6a367b1748b6773b"},
    {"id": "embun", "nama": "Embun", "bahasa": "id", "sumber": "VALSUR", "bawaan": False, "onnx": "id_ID-vela_embun-medium.onnx", "warna": "#2DD4BF", "tag": {"id": "Lembut & Tenang", "en": "Soft & Soothing"}, "ket": {"id": "Vokal lembut menenangkan untuk bacaan malam dan pengingat.", "en": "Gentle, soothing delivery ideal for evening reminders."}, "url": SUARA_BASE + "suara-embun-1.0.0.zip", "contoh": SUARA_BASE + "contoh-embun.mp3", "ukuran": 58825238, "sha256": "ed2976c0be000abd041dd90464e0f021cf2b3c860dd82937dfe7cd4ac90b40da"},
]

os.makedirs(os.path.join(AKAR, "widgets"), exist_ok=True)
os.makedirs(os.path.join(AKAR, "styles"), exist_ok=True)
for d in W:
    with open(os.path.join(AKAR, "widgets", d["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
with open(os.path.join(AKAR, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"versi": 2, "widget": W}, f, ensure_ascii=False, indent=1)
for s in GAYA:
    with open(os.path.join(AKAR, "styles", s["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(s, f, ensure_ascii=False, indent=1)
with open(os.path.join(AKAR, "styles.json"), "w", encoding="utf-8") as f:
    json.dump({"versi": 1, "gaya": GAYA}, f, ensure_ascii=False, indent=1)
with open(os.path.join(AKAR, "voices.json"), "w", encoding="utf-8") as f:
    json.dump({"versi": 1, "suara": SUARA}, f, ensure_ascii=False, indent=1)
print(len(W), "widget,", len(GAYA), "gaya,", len(SUARA), "suara")
