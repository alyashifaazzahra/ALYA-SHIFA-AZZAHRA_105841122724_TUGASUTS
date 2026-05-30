"""
demo_enkripsi.py
Script demonstrasi otomatis:
  1. Membuat file TXT contoh
  2. Mengenkripsinya
  3. Mendekripsinya kembali
  4. Memverifikasi hasilnya identik dengan file asli
"""

import os
import hashlib
from aes_enkripsi import enkripsi_file, dekripsi_file

PASSWORD   = "RahasiaKampus2025"
FILE_ASLI  = "dokumen_asli.txt"
FILE_ENC   = "dokumen_enkripsi.enc"
FILE_DEC   = "dokumen_hasil_dekripsi.txt"

# ------------------------------------------------------------------
# Langkah 0 – buat file TXT contoh
# ------------------------------------------------------------------
isi_dokumen = """\
Nama   : ALYA
NIM    : 105841122724
Kelas  : Informatika G

Catatan penting:
Password sistem:  Alexaxena25
Data keuangan Q1: Rp 500.000.000
Rencana ekspansi ke Sulawesi Tengah pada 2025.
"""

with open(FILE_ASLI, "w", encoding="utf-8") as f:
    f.write(isi_dokumen)

print("=" * 55)
print("  DEMO ENKRIPSI / DEKRIPSI FILE  –  AES-256-CBC")
print("=" * 55)

# ------------------------------------------------------------------
# Langkah 1 – tampilkan isi file asli
# ------------------------------------------------------------------
print("\n[1] ISI FILE ASLI  →", FILE_ASLI)
print("-" * 40)
with open(FILE_ASLI, "r", encoding="utf-8") as f:
    print(f.read())

# ------------------------------------------------------------------
# Langkah 2 – enkripsi
# ------------------------------------------------------------------
print("[2] PROSES ENKRIPSI")
print("-" * 40)
enkripsi_file(FILE_ASLI, FILE_ENC, PASSWORD)

# ------------------------------------------------------------------
# Langkah 3 – tampilkan isi file terenkripsi (hex, 64 byte pertama)
# ------------------------------------------------------------------
print("\n[3] CUPLIKAN FILE TERENKRIPSI (hex, 64 byte pertama)")
print("-" * 40)
with open(FILE_ENC, "rb") as f:
    raw = f.read(64)
print(raw.hex())

# ------------------------------------------------------------------
# Langkah 4 – dekripsi
# ------------------------------------------------------------------
print("\n[4] PROSES DEKRIPSI")
print("-" * 40)
dekripsi_file(FILE_ENC, FILE_DEC, PASSWORD)

# ------------------------------------------------------------------
# Langkah 5 – tampilkan isi file hasil dekripsi
# ------------------------------------------------------------------
print("\n[5] ISI FILE HASIL DEKRIPSI  →", FILE_DEC)
print("-" * 40)
with open(FILE_DEC, "r", encoding="utf-8") as f:
    print(f.read())

# ------------------------------------------------------------------
# Langkah 6 – verifikasi integritas
# ------------------------------------------------------------------
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

hash_asli  = sha256_file(FILE_ASLI)
hash_dekripsi = sha256_file(FILE_DEC)

print("[6] VERIFIKASI INTEGRITAS")
print("-" * 40)
print(f"SHA-256 file asli          : {hash_asli}")
print(f"SHA-256 file hasil dekripsi: {hash_dekripsi}")
if hash_asli == hash_dekripsi:
    print("[✓] File identik – enkripsi/dekripsi berhasil sempurna!")
else:
    print("[✗] File BERBEDA – ada kesalahan.")

# ------------------------------------------------------------------
# Langkah 7 – uji password salah
# ------------------------------------------------------------------
print("\n[7] UJI DEKRIPSI DENGAN PASSWORD SALAH")
print("-" * 40)
dekripsi_file(FILE_ENC, "salah.txt", "passwordSalah999")
