# Video Animasi per Pelajaran

Video pendek bernarasi untuk satu pelajaran. Gambar dibuat dengan kode Python (cairo), suara dibuat dengan mesin suara, lalu keduanya digabung dengan ffmpeg.

## Status

| Pelajaran | Status |
|-----------|--------|
| 6 (I'rab) | Draf 1 menit 58 detik. Menunggu tinjauan pengajar. Belum disetujui untuk terbit. |

## Isi Folder

```
video/_template/gambar.py      font, teks Latin dan Arab, bentuk dasar, gerak
video/_template/waktu.py       pembaca narasi.md dan jam adegan
video/_template/suara.py       mesin suara, pemilihan hasil, penggabungan suara
video/_template/render.py      gambar uji dan video
video/_template/fonts/         Amiri Quran dan Crimson Pro (lisensi: fonts/LISENSI.md)
video/_template/logo.png       potongan dari assets/logo/cahaya-tauhid-warna-transparan.png
video/pelajaran-NN/index.py    adegan: apa yang bergerak, dan kapan
video/pelajaran-NN/narasi.md   teks narasi dan waktu mulai tiap ucapan
video/pelajaran-NN/suara/      narr.flac, maps.json, takes/*.flac
_build/video/                  Dockerfile, requirements.txt, models/ (tidak masuk git)
```

File `index.mp4` dan model suara tidak masuk git. File di `suara/` masuk git, karena hasil mesin suara berbeda di setiap pembuatan.

## Perintah

Prasyarat: Docker.

```bash
make video-image                       # sekali saja
make video/pelajaran-06/index.mp4      # video dari suara yang tersimpan
make suara-pelajaran-06                # buat ulang suara; perlu model
```

Gambar uji, tiap argumen berbentuk adegan:detik:

```bash
docker run --rm -v "$PWD:/data" cahaya-tauhid-video \
  python video/_template/render.py video/pelajaran-06 gambar 3:17 4:6.5
```

Hasilnya `video/pelajaran-06/gambar-3-17.png`, tidak masuk git.

Model suara (sekitar 1,2 GB) hanya diperlukan oleh `make suara-...`:

```bash
mkdir -p _build/video/models && cd _build/video/models
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for u in tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-whisper-turbo; do
  curl -fSL "$B/$u.tar.bz2" | tar xj
done
```

## Cara Kerja

**Teks Arab.** HarfBuzz menyusun tiap kata dan mengembalikan _glyph_ satu per satu. Dengan begitu harakat akhir bisa diberi warna emas dan digerakkan sendiri. Fungsi `word()` membagi kata menjadi huruf dasar, penanda (tanwin beserta alifnya), dan wawu.

**Jam adegan.** Tiap adegan punya waktu sendiri, mulai dari 0. Tiap ucapan di `narasi.md` punya waktu mulai. Kalau ucapan sebelumnya belum selesai ketika waktu mulai berikutnya tiba, jam adegan berhenti sampai suara selesai. `maps.json` menyimpan waktu adegan untuk setiap _frame_ video.

**Akibatnya:**

- `narr.flac` dan `maps.json` adalah satu pasangan. Keduanya selalu berganti bersamaan.
- Waktu mulai ucapan sebaiknya jatuh pada saat tidak ada yang sedang bergerak atau memudar, sebab gambar bisa berhenti di titik itu.
- Angka detik di `index.py` dan waktu mulai di `narasi.md` dicocokkan dengan tangan. Durasi adegan hanya ditulis di `SCENES` pada `index.py`.

**Pemilihan suara.** Tiap ucapan dibuat beberapa kali, lalu didengarkan kembali oleh mesin pengenal suara. Hasil yang paling mirip dengan teksnya diambil. Kalau tidak ada hasil yang mencapai nilai minimal (`MIN_SCORE` di `suara.py`), pembuatan berhenti dengan pesan kesalahan. Pengenal suara hanya penyaring: pelafalan tetap harus diperiksa dengan telinga.

## Catatan Pelafalan dan Tampilan

- Harakat Amiri Quran terletak pada satu garis tinggi yang rata. Itu rancangan fontnya, sudah dibandingkan dengan tampilan Chromium.
- Mesin suara membaca عَمْرٌو sebagai "Amrunu". Ejaan untuk mesin suara ditulis tanpa wawu; tulisan di layar tetap benar.
- Narasi menulis "Zaid", layar menulis "Zayd".
- Istilah (fa'il, maf'ul bih, rafa', jazm) tidak jelas bila diucapkan dalam mode bahasa Indonesia. Istilah itu diucapkan dalam mode bahasa Arab oleh suara yang sama, lalu disambungkan.

## Suara dan Lisensi Model

Suara: Supertonic 3 melalui sherpa-onnx, suara nomor 7. Pengenal suara: Whisper turbo melalui sherpa-onnx.

Lisensi bobot model Supertonic 3 perlu dipastikan sebelum video diterbitkan. Arsip model memuat file lisensi MIT, tetapi sumber lain mencantumkan BigScience Open RAIL-M.
