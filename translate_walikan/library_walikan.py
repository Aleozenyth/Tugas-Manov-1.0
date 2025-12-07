# Definisikan "kamus" untuk Basa Walikan (Asli -> Walik)
KAMUS_ASLI_KE_WALIK = {
    "kipah": "apik",
    "ngalam": "malang",
    "orip": "piro",
    "oyi": "iyo",
    "sam": "mas",
    "adapes" : "sepeda",
    "adapes rotom" : "sepeda motor",
    "ambek" : "dengan, dan",
    "amrin" : "pacar, kekasih",
    "aranjep" : "penjara",
    "rema" : "Arek Malang",
    "arodam" : "Madura",
    "arudam" : "Madura",
    "asaib" : "biasa",
    "asrob" : "minum",
    "atrakaj" : "Jakarta",
    "atret" : "mundur",
    "aud" : "dua",
    "ayurabus" : "Surabaya",
    "ayas" : "saya",
    "ayem" : "melempem",
    "cikno" : "Biarkan",
    "ayahab" : "bahaya"
    # ... tambahkan kata lainnya di sini
}

# BUAT KAMUS KEBALIKANNYA SECARA OTOMATIS
# Kamus ini akan berisi (Walik -> Asli)
# {"kipah": "apik", "ngalam": "malang", dst.}
KAMUS_WALIK_KE_ASLI = {value: key for key, value in KAMUS_ASLI_KE_WALIK.items()}


def terjemahkan(teks, bahasa_sumber, bahasa_tujuan):
    """
    Fungsi utama untuk menerjemahkan teks.
    Kini mendukung Asli -> Walik dan Walik -> Asli.
    Juga mendukung terjemahan per kata.
    """
    
    # Tentukan kamus mana yang akan dipakai
    if bahasa_sumber == "walik" and bahasa_tujuan == "asli":
        kamus_yang_dipakai = KAMUS_ASLI_KE_WALIK
    elif bahasa_sumber == "asli" and bahasa_tujuan == "walik":
        kamus_yang_dipakai = KAMUS_WALIK_KE_ASLI
    else:
        return "[Arah terjemahan tidak valid]"

    # Ubah teks input menjadi huruf kecil dan pecah jadi kata-kata
    # 1. Pecah kalimat ASLI (dengan huruf kapitalnya)
    kata_kata_input_asli = teks.split()
    kata_kata_hasil = []

    # 2. Loop setiap kata asli
    for kata_asli in kata_kata_input_asli:
        # 3. Ubah jadi huruf kecil HANYA untuk pencarian
        kata_lowercase = kata_asli.lower()
        
        # 4. Cari versi lowercase di kamus.
        #    Jika tidak ditemukan, kembalikan KATA ASLI (kata_asli)
        #    bukan kata yang sudah di-lowercase (kata_lowercase)
        hasil_terjemahan_kata = kamus_yang_dipakai.get(kata_lowercase, kata_asli)
        
        kata_kata_hasil.append(hasil_terjemahan_kata)

    # 5. Gabungkan kembali kata-kata yang sudah diterjemahkan
    return " ".join(kata_kata_hasil)