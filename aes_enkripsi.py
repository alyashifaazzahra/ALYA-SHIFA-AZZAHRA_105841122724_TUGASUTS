import os
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes


# -------------------------------------------------------
# Fungsi untuk membuat key 32-byte dari password pengguna
# -------------------------------------------------------
def buat_key_dari_password(password: str) -> bytes:
    """
    Mengubah password teks menjadi key AES 256-bit (32 byte)
    menggunakan fungsi hash SHA-256.
    """
    return hashlib.sha256(password.encode()).digest()


# -------------------------------------------------------
# Fungsi Enkripsi File
# -------------------------------------------------------
def enkripsi_file(path_input: str, path_output: str, password: str) -> None:
    """
    Mengenkripsi file menggunakan AES mode CBC.
    IV (Initialization Vector) dibangkitkan secara acak dan
    disimpan di awal file hasil enkripsi (16 byte pertama).
    """
    key = buat_key_dari_password(password)
    iv  = get_random_bytes(16)          # IV acak 128-bit
    cipher = AES.new(key, AES.MODE_CBC, iv)

    with open(path_input, "rb") as f:
        data_asli = f.read()

    data_terpadding = pad(data_asli, AES.block_size)
    data_enkripsi   = cipher.encrypt(data_terpadding)

    # Simpan: IV (16 byte) + ciphertext
    with open(path_output, "wb") as f:
        f.write(iv + data_enkripsi)

    print(f"[✓] File berhasil dienkripsi  → {path_output}")
    print(f"    Ukuran asli   : {len(data_asli)} byte")
    print(f"    Ukuran terenkripsi : {len(iv + data_enkripsi)} byte")


# -------------------------------------------------------
# Fungsi Dekripsi File
# -------------------------------------------------------
def dekripsi_file(path_input: str, path_output: str, password: str) -> None:
    """
    Mendekripsi file hasil enkripsi AES-CBC.
    IV diambil dari 16 byte pertama file terenkripsi.
    """
    key = buat_key_dari_password(password)

    with open(path_input, "rb") as f:
        isi = f.read()

    iv             = isi[:16]           # Ambil IV dari header file
    data_enkripsi  = isi[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)

    try:
        data_terdekripsi = unpad(cipher.decrypt(data_enkripsi), AES.block_size)
    except ValueError:
        print("[✗] Dekripsi gagal. Password salah atau file rusak.")
        return

    with open(path_output, "wb") as f:
        f.write(data_terdekripsi)

    print(f"[✓] File berhasil didekripsi  → {path_output}")
    print(f"    Ukuran file hasil dekripsi : {len(data_terdekripsi)} byte")


# -------------------------------------------------------
# Menu Utama
# -------------------------------------------------------
def tampilkan_menu():
    print("\n" + "="*50)
    print("   APLIKASI ENKRIPSI FILE  -  AES-256-CBC")
    print("="*50)
    print(" 1. Enkripsi file")
    print(" 2. Dekripsi file")
    print(" 3. Keluar")
    print("="*50)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu [1/2/3]: ").strip()

        if pilihan == "1":
            path_input  = input("Masukkan path file yang akan dienkripsi : ").strip()
            path_output = input("Masukkan path file output (hasil enkripsi) : ").strip()
            password    = input("Masukkan password                          : ")

            if not os.path.isfile(path_input):
                print("[✗] File tidak ditemukan.")
                continue

            enkripsi_file(path_input, path_output, password)

        elif pilihan == "2":
            path_input  = input("Masukkan path file terenkripsi  : ").strip()
            path_output = input("Masukkan path file output (hasil dekripsi) : ").strip()
            password    = input("Masukkan password                           : ")

            if not os.path.isfile(path_input):
                print("[✗] File tidak ditemukan.")
                continue

            dekripsi_file(path_input, path_output, password)

        elif pilihan == "3":
            print("Program selesai.")
            break

        else:
            print("[!] Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()
