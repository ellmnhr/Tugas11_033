def tambah_ulasan(database_ulasan):
    print("\n--- INPUT & VALIDASI ULASAN ---")
    ulasan_mentah = input("Masukkan kalimat ulasan: ")

    # Cleaning teks
    teks_bersih =  ulasan_mentah.strip().lower()
    for tanda_baca in ["!", "?", ".", ","]:
        teks_bersih = teks_bersih.replace(tanda_baca, "")
    teks_bersih = teks_bersih.strip()

    # Validasi kalimat tidak boleh kosong
    if teks_bersih == "":
        print("[ERROR] Ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    database_ulasan.append(teks_bersih)
    print("[Sukses] Ulasan berhasil dibersihkan dan disimpan:")
    print(f"Hasil: '{teks_bersih}'")

def analisis_sentimen(database_ulasan):
    print("\n--- ANALISIS SENTIMEN SEDERHANA ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan. Silakan pilih menu 1 terlebih dahulu.")
        return
    
    skor_positif = 0
    skor_negatif = 0

    for ulasan in database_ulasan:
        daftar_kata = ulasan.split()
        for kata in daftar_kata:
            if kata in kata_positif:
                skor_positif += 1
            elif kata in kata_negatif:
                skor_negatif += 1

    print(f"Total skor positif: {skor_positif}")
    print(f"Total skor negatif: {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Kesimpulan: Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Kesimpulan: Ulasan cenderung NEGATIF")
    else:
        print("Kesimpulan: Ulasan cenderung NETRAL (skor seimbang)")

def kata_paling_sering(database_ulasan):
    print("\n--- KATA PALING SERING MUNCUL (TOP 3) ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan. Silakan pilih menu 1 terlebih dahulu.")
        return

    teks_gabungan = " ".join(database_ulasan)
    daftar_kata = teks_gabungan.split()

    frekuensi = {}
    for kata in daftar_kata:
        if kata in frekuensi:
            frekuensi[kata] += 1
        else:
            frekuensi[kata] = 1

    urutan_kata = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)
    top_3 = urutan_kata[:3]

    print("Top 3 Kata Terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(top_3, start=1):
        print(f"{peringkat}. '{kata}' -> muncul {jumlah} kali")

def cek_keunikan_kata(database_ulasan):
    print("\n--- CEK KEUNIKAN KATA ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan. Silakan pilih menu 1 terlebih dahulu.")
        return

    semua_kata = []
    for ulasan in database_ulasan:
        semua_kata.extend(ulasan.split())

    kata_unik = set(semua_kata)

    print(f"Total jumlah kata dari semua ulasan: {len(semua_kata)}")
    print(f"Total jumlah kata unik (tanpa duplikat): {len(kata_unik)}")


# Variabel global
daftar_ulasan = []
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

def tambah_ulasan(database_ulasan):
    print("\n" + "=" * 44)
    print("FITUR 1: INPUT & VALIDASI ULASAN")
    print("=" * 44)
    ulasan_mentah = input("Masukkan kalimat ulasan: ")

    teks_bersih = ulasan_mentah.strip().lower()
    for tanda_baca in ["!", "?", ".", ","]:
        teks_bersih = teks_bersih.replace(tanda_baca, "")
    teks_bersih = teks_bersih.strip()

    if teks_bersih == "":
        print("[Error] Kalimat ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    database_ulasan.append(teks_bersih)
    print("[Berhasil] Ulasan disimpan ke database sementara.")
    print(f"Teks bersih: \"{teks_bersih}\"")


def analisis_sentimen(database_ulasan):
    print("\n" + "=" * 44)
    print("FITUR 2: ANALISIS SENTIMEN SEDERHANA")
    print("=" * 44)
    if not database_ulasan:
        print("[Info] Belum ada ulasan tersimpan. Silakan input ulasan di menu 1.")
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in database_ulasan:
        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            elif kata in kata_negatif:
                skor_negatif += 1

    print(f"Skor Kata Positif : {skor_positif}")
    print(f"Skor Kata Negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Hasil Analisis    : Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Hasil Analisis    : Ulasan cenderung NEGATIF")
    else:
        print("Hasil Analisis    : Ulasan cenderung NETRAL")


def kata_paling_sering(database_ulasan):
    print("\n" + "=" * 44)
    print("FITUR 3: KATA PALING SERING MUNCUL (TOP 3)")
    print("=" * 44)
    if not database_ulasan:
        print("[Info] Belum ada ulasan tersimpan. Silakan input ulasan di menu 1.")
        return

    teks_gabungan = " ".join(database_ulasan)
    daftar_kata = teks_gabungan.split()

    frekuensi_kata = {}
    for kata in daftar_kata:
        frekuensi_kata[kata] = frekuensi_kata.get(kata, 0) + 1

    terurut = sorted(frekuensi_kata.items(), key=lambda x: x[1], reverse=True)
    top_3 = terurut[:3]

    print("Top 3 Kata Terpopuler:")
    for idx, (kata, jumlah) in enumerate(top_3, start=1):
        print(f"  {idx}. {kata} ({jumlah}x)")


def cek_keunikan_kata(database_ulasan):
    print("\n" + "=" * 44)
    print("FITUR 4: CEK KEUNIKAN KATA")
    print("=" * 44)
    if not database_ulasan:
        print("[Info] Belum ada ulasan tersimpan. Silakan input ulasan di menu 1.")
        return

    semua_kata = []
    for ulasan in database_ulasan:
        semua_kata.extend(ulasan.split())

    kata_unik = set(semua_kata)

    print(f"Total seluruh kata : {len(semua_kata)}")
    print(f"Total kata unik    : {len(kata_unik)}")


def tampilkan_menu():
    print("\n" + "=" * 44)
    print("SISTEM ANALISIS ULASAN APLIKASI (NLP CLI)")
    print("=" * 44)
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("=" * 44)


def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("[Error] Input menu harus berupa angka (1 sampai 5).")
            continue

        if pilihan == 1:
            tambah_ulasan(daftar_ulasan)
        elif pilihan == 2:
            analisis_sentimen(daftar_ulasan)
        elif pilihan == 3:
            kata_paling_sering(daftar_ulasan)
        elif pilihan == 4:
            cek_keunikan_kata(daftar_ulasan)
        elif pilihan == 5:
            print("\nTerima kasih telah menggunakan program analisis ulasan. Sampai jumpa!")
            break
        else:
            print("[Error] Pilihan tidak tersedia. Silakan pilih angka 1-5.")


if __name__ == "__main__":
    main()