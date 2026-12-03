# Xavior Widgets

Widget tambahan untuk [Xavior](https://github.com/mohdcann/xavior). Widget ini tidak ikut terpasang di aplikasi: pasang dan hapus dari **Xavior › Setelan › Toko**, lalu taruh di slot Kiri atau Kanan halaman Widget.

Setiap widget adalah satu berkas JSON. Xavior menggambarnya dengan mesinnya sendiri, jadi **tidak ada kode yang dijalankan** dari repo ini.

## Daftar widget

| Kategori | Widget |
|---|---|
| Musik | Musik Ringkas, Musik dan Waktu, Kendali Musik |
| Sistem | CPU Cincin, RAM Cincin, CPU Grafik, RAM Bilah, Jaringan, Disk, Proses Teratas |
| Waktu | Jam Besar, Jam Analog, Tahun dalam Titik, Bulan dalam Titik, Pomodoro |
| Kalender | Agenda Hari Ini |
| Cuaca | Cuaca Ringkas, Cuaca Rinci |

## Format

```json
{
  "id": "cpu-cincin",
  "versi": 1,
  "kategori": "sistem",
  "nama": { "id": "CPU Cincin", "en": "CPU Ring" },
  "ket": { "id": "Beban prosesor dalam cincin", "en": "Processor load as a ring" },
  "latar": "kartu",
  "tujuan": "timer",
  "blok": [
    { "jenis": "cincin", "nilai": "cpu", "teks": "{cpu.persen}", "x": 0.04, "y": 0.1, "w": 0.3, "h": 0.8, "ukuran": 0.15, "warna": "cyan" },
    { "jenis": "teks", "isi": "CPU", "x": 0.38, "y": 0.24, "w": 0.58, "h": 0.2, "ukuran": 0.15, "tebal": true }
  ]
}
```

- `id`: huruf kecil, angka, dan tanda hubung (2–40 karakter); harus sama dengan nama berkas.
- `kategori`: `musik`, `sistem`, `waktu`, `kalender`, atau `cuaca`.
- `latar`: `kartu` (sama dengan kartu Xavior), `aksen` (gradasi warna aksen pilihan pengguna), `musik` (gradasi warna sampul lagu), atau `polos`.
- `tujuan` (opsional): halaman notch yang dibuka saat widget diklik.
- `x`, `y`, `w`, `h`: posisi dan ukuran sebagai pecahan kartu (0–1), jadi widget pas di slot berukuran apa pun.
- `ukuran`: tinggi huruf sebagai pecahan tinggi kartu.
- `warna`: `teks`, `redup`, `aksen`, `musik`, `hijau`, `jingga`, `merah`, `biru`, `cyan`, atau `#RRGGBB`.

### Jenis blok

| Jenis | Isi |
|---|---|
| `teks` | `isi` (boleh memuat `{data}`), `ukuran`, `tebal`, `warna`, `rata` (`kiri`/`tengah`/`kanan`) |
| `cincin` | `nilai` (data 0–1), `teks`, `tebal`, `warna` |
| `bilah` | `nilai`, `warna` |
| `grafik` | `seri` (`cpu`, `ram`, `net`), `warna`, `isi` |
| `titik` | `nilai`, `kolom`, `baris`, `warna` |
| `jam` | jam analog, `gaya` (`terang`/`gelap`) |
| `sampul` | sampul lagu yang diputar |
| `kontrol` | tombol sebelumnya, putar/jeda, berikutnya |
| `ikon` | `ikon` (nama ikon Xavior, atau `cuaca`) |
| `kotak` | kotak latar, `alfa`, `radius` |
| `daftar` | `baris`: daftar `{ "label", "nilai", "garis" }` |

### Data

- **Teks** `{...}`: `cpu.persen`, `ram.persen`, `ram.terpakai`, `ram.total`, `disk.bebas`, `disk.total`, `disk.persen`, `net.turun`, `net.naik`, `baterai.persen`, `proses.1-3.nama`, `proses.1-3.ukuran`, `jam.jam`, `jam.menit`, `jam.hm`, `jam.detik`, `tanggal.hari`, `tanggal.harip`, `tanggal.tgl`, `tanggal.bulan`, `tanggal.tahun`, `tahun.sisa`, `bulan.sisa`, `cuaca.suhu`, `cuaca.kondisi`, `cuaca.kota`, `cuaca.tinggi`, `cuaca.rendah`, `cuaca.terasa`, `cuaca.lembap`, `cuaca.angin`, `musik.judul`, `musik.artis`, `musik.posisi`, `musik.durasi`, `fokus.sisa`, `fokus.status`, `tugas.jumlah`, `agenda.1-3.judul`, `agenda.1-3.waktu`.
- **Nilai 0–1** (`nilai`): `cpu`, `ram`, `disk`, `baterai`, `tahun`, `bulan`, `hari`, `musik`, `fokus`, `cuaca.lembap`.

## Menambah widget

Ubah `tools/buat_widget.py`, lalu jalankan `python tools/buat_widget.py`. Skrip ini menulis `widgets/*.json` dan `index.json`, yaitu katalog yang dibaca Toko Xavior.

## Lisensi

MIT

## Widget tambahan (`index-tambahan.json`)

Widget berikut butuh Xavior build 3 Des 2026 atau lebih baru (kunci data baru dan teks per bahasa `{"id","en","min"}`), jadi dimuat dari `index-tambahan.json` terpisah. Rilis lama yang hanya membaca `index.json` tidak terpengaruh.

Semuanya ditulis ulang sebagai JSON dari gagasan repo berlisensi MIT; tidak ada skrip, kode, gambar, atau teks dari repo sumber yang disalin. Atribusi ada di field `sumber` tiap berkas.

| Widget | Gagasan dari | Lisensi |
|---|---|---|
| Progres Waktu Modular, Cuaca Terasa | rushhiii/Scriptable-IOSWidgets | MIT © 2025 Tirth Patel |
| Tanggal Biner, Musim Kecil | doersino/scriptable-widgets | MIT © 2021 Noah Doersing |
| Jadwal Sholat Ringkas, Hari Menuju | elliott-liu/scriptable (+ ThisIsBenny/iOS-Widgets Countdown) | MIT |
| Rapat Berikutnya | ThisIsBenny/iOS-Widgets | MIT © 2020 Benny |
| Sembilan Blok | philer/polycore | MIT © 2022 Philipp Miller |
| Meter Gadget | raiguard/ModernGadgets (kode sumber; aset skin CC BY-NC-SA tidak dipakai) | MIT © 2016-2018 raiguard |
| Jam Musik Dek | gyng/widgetsack | MIT OR Apache-2.0 |
