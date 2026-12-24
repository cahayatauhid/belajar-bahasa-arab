# Video Animasi per Pelajaran

Video pendek bernarasi. Tiap folder `video/KODE-nama/` adalah satu video; kode dan daftar lengkapnya ada di `docs/rencana-video.md`. Gambar dibuat dengan kode Python (cairo), suara dibuat dengan mesin suara, lalu keduanya digabung dengan ffmpeg.

## Status

| Video | Status |
|-------|--------|
| `01a-peta-level-1` | Tegak, 57 detik. Draf, menunggu tinjauan pengajar. |
| `01b-mengapa-belajar` | Tegak, 54 detik. Draf, menunggu tinjauan pengajar. |
| `02a-kisah-nahwu` | Tegak, 50 detik. Kisah putri Abu al-Aswad berasal dari luar textbook; susunan katanya perlu diperiksa. Draf, menunggu tinjauan pengajar. |
| `02b-garis-waktu` | Tegak, 45 detik. Draf, menunggu tinjauan pengajar. |
| `03a-gravitasi` | Tegak, 46 detik. Draf, menunggu tinjauan pengajar. |
| `04a-bentuk-huruf` | Tegak, 36 detik. Draf, menunggu tinjauan pengajar. |
| `04b-kalam-kalimah` | Tegak, 37 detik. Draf, menunggu tinjauan pengajar. |
| `05a-tiga-jenis-kata` | Tegak, 45 detik. Draf, menunggu tinjauan pengajar. |
| `05b-tanda-isim-fiil` | Tegak, 35 detik. Draf, menunggu tinjauan pengajar. |
| `06a-irab-tegak` | Tegak, 41 detik. Versi ringkas dari `06a-irab`. Draf, menunggu tinjauan pengajar. |
| `06a-irab` | Mendatar, 1 menit 58 detik. Diterima pengajar (24 Desember 2026). Belum diterbitkan. |
| `06b-murab-mabni` | Tegak, 35 detik. Draf, menunggu tinjauan pengajar. |
| `07a-empat-keadaan` | Tegak, 46 detik. Draf, menunggu tinjauan pengajar. |
| `08a-mubtada-khabar` | Tegak, 41 detik. Draf, menunggu tinjauan pengajar. |
| `08b-jenis-khabar` | Tegak, 28 detik. Draf, menunggu tinjauan pengajar. |
| `09a-fail` | Tegak, 42 detik. Draf, menunggu tinjauan pengajar. |
| `10a-aktif-pasif` | Tegak, 39 detik. Draf, menunggu tinjauan pengajar. |
| `11a-kana-inna` | Tegak, 47 detik. Draf, menunggu tinjauan pengajar. |
| `12a-tabi` | Tegak, 36 detik. Draf, menunggu tinjauan pengajar. |
| `12b-empat-tabi` | Tegak, 31 detik. Draf, menunggu tinjauan pengajar. |
| `13a-maful-bih` | Tegak, 39 detik. Draf, menunggu tinjauan pengajar. |
| `15a-hal` | Tegak, 42 detik. Draf, menunggu tinjauan pengajar. |
| `16a-tamyiz` | Tegak, 35 detik. Draf, menunggu tinjauan pengajar. |
| `19a-harf-jarr` | Tegak, 36 detik. Draf, menunggu tinjauan pengajar. |
| `20a-idhafah` | Tegak, 48 detik. Draf, menunggu tinjauan pengajar. |
| `22a-bilangan` | Tegak, 43 detik. Draf, menunggu tinjauan pengajar. |
| `23a-keadaan-mudhari` | Tegak, 39 detik. Draf, menunggu tinjauan pengajar. |
| `25a-syarat-jawab` | Tegak, 35 detik. Draf, menunggu tinjauan pengajar. |
| `26a-empat-belas-dhamir` | Tegak, 38 detik. Draf, menunggu tinjauan pengajar. |
| `27a-dhamir-menempel` | Tegak, 41 detik. Draf, menunggu tinjauan pengajar. |
| `28a-dhamir-tersembunyi` | Tegak, 36 detik. Draf, menunggu tinjauan pengajar. |
| `29a-fiil-madhi` | Tegak, 47 detik. Draf, menunggu tinjauan pengajar. |
| `29b-fiil-mudhari` | Tegak, 41 detik. Draf, menunggu tinjauan pengajar. |
| `29c-fiil-amr` | Tegak, 40 detik. Draf, menunggu tinjauan pengajar. |
| `30a-akar-wazan` | Tegak, 43 detik. Draf, menunggu tinjauan pengajar. |
| `31a-satu-huruf-tambahan` | Tegak, 36 detik. Draf, menunggu tinjauan pengajar. |
| `32a-dua-huruf-tambahan` | Tegak, 37 detik. Draf, menunggu tinjauan pengajar. |
| `33a-istafala` | Tegak, 34 detik. Draf, menunggu tinjauan pengajar. |
| `34a-satu-akar` | Tegak, 37 detik. Draf, menunggu tinjauan pengajar. |

Untuk membuat suara, video, dan lembar contoh frame sekaligus: `_build/video/buat.sh 03a-gravitasi <folder lembar contoh>`.

## Isi Folder

```
video/_template/gambar.py      font, teks Latin dan Arab, bentuk dasar, gerak
video/_template/waktu.py       pembaca narasi.md dan jam adegan
video/_template/suara.py       mesin suara, pemilihan hasil, penggabungan suara
video/_template/render.py      gambar uji dan video
video/_template/tegak.py       tata letak video tegak: teks layar, kartu penutup
video/_template/fonts/         Amiri Quran dan Crimson Pro (lisensi: fonts/LISENSI.md)
video/_template/logo.png       potongan dari assets/logo/cahaya-tauhid-warna-transparan.png
video/KODE-nama/index.py    adegan: apa yang bergerak, dan kapan
video/KODE-nama/narasi.md   teks narasi dan waktu mulai tiap ucapan
video/KODE-nama/suara/      narr.flac, maps.json, takes/*.flac
_build/video/                  Dockerfile, requirements.txt, models/ (tidak masuk git)
```

Video hasil terkumpul di `video/hasil/`, satu file per video, bernama sesuai kodenya (`01a-peta-level-1.mp4`). Folder itu dan model suara tidak masuk git. File di `suara/` masuk git, karena hasil mesin suara berbeda di setiap pembuatan.

## Perintah

Prasyarat: Docker.

```bash
make video-image                       # sekali saja
make video/hasil/06a-irab.mp4      # video dari suara yang tersimpan
make suara-06a-irab                # buat ulang suara; perlu model
```

Gambar uji, tiap argumen berbentuk adegan:detik:

```bash
docker run --rm -v "$PWD:/data" cahaya-tauhid-video \
  python video/_template/render.py video/06a-irab gambar 3:17 4:6.5
```

Hasilnya `video/06a-irab/gambar-3-17.png`, tidak masuk git.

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

Ada dua cara mengatur waktu. Cara yang berlaku ditentukan oleh bentuk baris ucapan di `narasi.md`.

**Mengalir** (`- [nama] teks`), untuk video pendek tegak. Ucapan disambung tanpa henti dan gambar mengikuti suara. Tiap ucapan punya nama; fungsi adegan di `index.py` menanyakan kapan ucapan itu mulai (`K.s('nama')`) dan selesai (`K.e('nama')`). Teks layar dipecah menjadi potongan dua sampai empat kata dan tampil seiring dengan suara; `*kata*` berwarna emas; `{34|tiga puluh empat}` menampilkan "34" dan membacakan "tiga puluh empat". `maps.json` menyimpan waktu tiap ucapan dan tiap potongan teks.

Adegan video tegak dapat ditulis sebagai fungsi biasa (lihat `01a-peta-level-1/index.py`) atau disusun dari daftar unsur dengan `board(...)` dari `tegak.py`: `A` kalimat Arab, `L` teks Latin, `N` catatan, `Row` baris kata, `Chg` perubahan kata, `Box` kartu, `Q` tebakan, `End` kartu penutup (lihat `08a-mubtada-khabar/index.py`). Tiap unsur menyebut kapan muncul dengan nama ucapan dari `narasi.md`.

Pada video tegak, kecepatan suara dan jeda diatur di `suara.py` (`FLOW_SPEED`, `GAP`). Mesin suara tidak menjeda dengan tetap, sehingga tiap ucapan dipecah di titik, tanda tanya, tanda seru, dan titik dua; tiap kalimat dibuat sendiri, lalu disambung dengan hening sepanjang `GAP`. Jeda koma hanya dipanjangkan bila mesin suara sudah membuat jeda di situ. Jeda yang tertulis di `narasi.md`, misalnya `(0.3)`, dihitung ke dalam hening minimal itu.

Tebakan (`Q` atau `quiz`) memberi waktu berpikir `THINK` detik, ditandai garis emas yang menyusut. Jeda sesudah ucapan `[soal]` di `narasi.md` harus sama dengan `THINK`.

Tulisan Arab yang digambar di atas kotak (`panel`, `frame_box`) dikecilkan dan digeser sampai harakatnya berada di dalam kotak. Pada adegan `board(...)`, catatan (`N`, `L`) yang menyentuh harakat kalimat Arab (`A`) digeser menjauh paling banyak `NUDGE` piksel.

Pemeriksaan suara menolak ucapan yang terdengar berbeda dari teksnya. Tiga hal yang sering membuatnya berhenti: ucapan yang terlalu pendek (dua kata), bilangan yang ditulis dengan huruf (tulis `{14|empat belas}`), dan istilah Arab (tulis `{tulisan|ejaan untuk mesin suara}`).

**Berjam** (`- [4.1] teks`), untuk video panjang bertempo tenang seperti `06a-irab`. Tiap adegan punya waktu sendiri, mulai dari 0. Tiap ucapan di `narasi.md` punya waktu mulai. Kalau ucapan sebelumnya belum selesai ketika waktu mulai berikutnya tiba, jam adegan berhenti sampai suara selesai. `maps.json` menyimpan waktu adegan untuk setiap _frame_ video.

**Akibatnya, pada cara berjam:**

- `narr.flac` dan `maps.json` adalah satu pasangan. Keduanya selalu berganti bersamaan.
- Waktu mulai ucapan sebaiknya jatuh pada saat tidak ada yang sedang bergerak atau memudar, sebab gambar bisa berhenti di titik itu.
- Angka detik di `index.py` dan waktu mulai di `narasi.md` dicocokkan dengan tangan. Durasi adegan hanya ditulis di `SCENES` pada `index.py`.

**Pemilihan suara.** Tiap ucapan dibuat beberapa kali, lalu didengarkan kembali oleh mesin pengenal suara. Hasil yang paling mirip dengan teksnya diambil. Kalau tidak ada hasil yang mencapai nilai minimal (`MIN_SCORE` di `suara.py`), pembuatan berhenti dengan pesan kesalahan. Pengenal suara hanya penyaring: pelafalan tetap harus diperiksa dengan telinga.

Ucapan yang lolos disimpan di `_build/video/cache/` (tidak masuk git). Karena itu, perubahan satu baris narasi hanya membuat ulang baris tersebut. Untuk membuat ulang semua suara, hapus folder itu.

## Catatan Pelafalan dan Tampilan

- Harakat Amiri Quran terletak pada satu garis tinggi yang rata. Itu rancangan fontnya, sudah dibandingkan dengan tampilan Chromium.
- Mesin suara membaca عَمْرٌو sebagai "Amrunu". Ejaan untuk mesin suara ditulis tanpa wawu; tulisan di layar tetap benar.
- Narasi menulis "Zaid", layar menulis "Zayd".
- Istilah (fa'il, maf'ul bih, rafa', jazm) tidak jelas bila diucapkan dalam mode bahasa Indonesia. Istilah itu diucapkan dalam mode bahasa Arab oleh suara yang sama, lalu disambungkan.

## Suara dan Lisensi Model

Suara: Supertonic 3 melalui sherpa-onnx, suara nomor 7. Pengenal suara: Whisper turbo melalui sherpa-onnx.

Arsip model memuat file lisensi MIT (Supertone Inc.). Beberapa salinan model di Hugging Face mencantumkan BigScience Open RAIL-M untuk bobotnya; halaman resmi Supertone belum diperiksa langsung. Kedua lisensi mengizinkan penggunaan suara hasil model. Open RAIL-M menambahkan larangan penggunaan tertentu, antara lain menyebarkan hasil mesin tanpa menyebutkan bahwa itu buatan mesin. Karena itu setiap video mencantumkan keterangan bahwa suaranya dibuat dengan mesin suara.
