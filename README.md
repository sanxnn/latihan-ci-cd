# Pertemuan 12 — Automasi CI/CD

Nama Muhammad Hasan Al Bukhori · NIM E41251012 · Kelas C

Program Python ini menyediakan penjumlahan dan pengurangan. Empat unit test memeriksa operasi dasar, penjumlahan bilangan negatif, serta hasil pengurangan positif dan negatif.

## Menjalankan pemeriksaan

Gunakan Python 3.11 atau 3.12. Dari root repository, buat virtual environment dengan `python -m venv .venv`. Aktifkan memakai `source .venv/Scripts/activate` di Git Bash Windows atau `source .venv/bin/activate` di Linux/macOS. Aktifkan kembali sebelum membuat commit di terminal baru.

```bash
python -m pip install -r requirements.txt
pre-commit install
pre-commit run --all-files
ruff check .
black --check .
pytest --cov=main --cov-report=term-missing --cov-report=xml --cov-fail-under=80
```

Ruff memeriksa aturan kode dan Black merapikan format. Jika hook memperbaiki berkas, periksa perubahan dengan git diff, stage ulang berkas tersebut, lalu ulangi commit.

## Pipeline dan batas kelulusan

Saat push ke main atau pull request menuju main, job quality di GitHub Actions memasang dependency pada Python 3.11, memeriksa lint dan format, lalu menjalankan pytest. Cakupan baris modul main harus minimal 80%. Laporan coverage.xml disimpan sebagai artifact jika tersedia. Pemeriksaan wajib quality harus diaktifkan dalam pengaturan proteksi main agar kegagalan mencegah merge.

Saat hanya dua tes tambah dijalankan, tiga dari lima pernyataan tercakup (60%). Kedua tes lulus tetapi proses CI gagal. Setelah dua tes kurang ditambahkan, kelima pernyataan tercakup (100%). Persentase ini mengukur eksekusi baris, bukan jaminan seluruh input benar.

## Codecov

Untuk mengaktifkan unggahan, hubungkan repository ke Codecov. Di GitHub Actions, tambahkan secret CODECOV_TOKEN dan variable ENABLE_CODECOV dengan nilai true. Tanpa keduanya, biarkan variabel tidak disetel. Batas pytest 80% tetap aktif.

## Verifikasi

Periksa job quality pada commit terbaru sebelum merge.
