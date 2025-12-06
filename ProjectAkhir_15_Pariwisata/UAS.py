admin_user = "admin"
admin_pass = "12345"

wisata = {
    1: {
        "nama": "pantai indah",
        "lokasi": "lumajang",
        "tiket_dewasa": 20000,
        "tiket_anak": 10000,
        "parkir": 5000
    },
    2: {
        "nama": "air terjun tumpak sewu",
        "lokasi": "lumajang",
        "tiket_dewasa": 25000,
        "tiket_anak": 15000,
        "parkir": 10000
    },
    3: {
        "nama": "air terjun pelangi",
        "lokasi": "malang",
        "tiket_dewasa": 25000,
        "tiket_anak": 12000,
        "parkir": 7000
    },
    4: {
        "nama": "gunung bromo",
        "lokasi": "malang",
        "tiket_dewasa": 60000,
        "tiket_anak": 40000,
        "parkir": 20000
    },
    5: {
        "nama": "parangtritis",
        "lokasi": "bantul",
        "tiket_dewasa": 30000,
        "tiket_anak": 15000,
        "parkir": 10000
    },
    6: {
        "nama": "becici peak",
        "lokasi": "bantul",
        "tiket_dewasa": 10000,
        "tiket_anak": 5000,
        "parkir": 2000
    }
}

transportasi = {
    "motor": 5000,
    "mobil": 10000,
    "bus": 30000
}

laporan_pendapatan = []  

def login():
    print("=== LOGIN ADMIN SISTEM PARIWISATA ===")
    for percobaan in range(3):  
        user = input("Masukkan username: ")
        pwd = input("Masukkan password: ")

        if user == admin_user and pwd == admin_pass:
            print(">> Login berhasil!\n")
            return True
        
        print("!! Username atau password salah!\n")

    print("!! Terlalu banyak percobaan gagal. Program keluar.")
    return False


def tampilkan_wisata():
    print("\n=== DAFTAR TEMPAT WISATA ===")
    if not wisata:
        print("Belum ada data wisata.")
        return

    for wid, data in wisata.items():
        print(f"ID: {wid} | {data['nama']} | lokasi: {data['lokasi']} | Tiket Dewasa: {data['tiket_dewasa']} | "
              f"Tiket Anak: {data['tiket_anak']} | Parkir: {data['parkir']}")

def tambah_wisata():
    print("\n=== TAMBAH WISATA ===")

    wid = max(wisata.keys()) + 1

    nama = input("Nama tempat wisata: ")
    lokasi = input("lokasi wisata: ")
    t_dewasa_input = input("Harga tiket dewasa (default 0): ")
    t_dewasa = int(t_dewasa_input) if t_dewasa_input else 0

    t_anak_input = input("Harga tiket anak-anak (default 0): ")
    t_anak = int(t_anak_input) if t_anak_input else 0

    parkir_input = input("Biaya parkir (default 0): ")
    parkir = int(parkir_input) if parkir_input else 0

    wisata[wid] = {
        "nama": nama,
        "lokasi": lokasi,
        "tiket_dewasa": t_dewasa,
        "tiket_anak": t_anak,
        "parkir": parkir
    }
    print(">> Wisata berhasil ditambahkan dengan ID{wid}!")


def ubah_wisata():
    tampilkan_wisata()
    print("\n=== UBAH DATA WISATA ===")
    wid = input("masukkan ID wisata: ")

    if not wid.isdigit() or int(wid) not in wisata:
        print("!! ID wisata tidak ditemukan.")
        return
    
    wid = int(wid)

    nama = input("Masukkan nama wisata baru: ")
    lokasi = input("Lokasi baru: ")
    t_dewasa = int(input("Tiket dewasa baru: "))
    t_anak = int(input("Tiket anak-anak baru: "))
    parkir = int(input("Biaya parkir baru: "))

    wisata[wid] = {
        "nama": nama,
        "lokasi": lokasi,
        "tiket_dewasa": t_dewasa,
        "tiket_anak": t_anak,
        "parkir": parkir
    }

    print(">> Data berhasil diperbarui!")

def hapus_wisata():
    tampilkan_wisata()
    print("\n=== HAPUS WISATA BERDASARKAN ID ===")
    wid = input("Masukkan ID wisata yang akan dihapus: ")

    if not wid.isdigit() or int(wid) not in wisata:
        print("!! ID wisata tidak ditemukan.")
        return

    wid = int(wid)
    nama_wisata = wisata[wid]["nama"]

    del wisata[wid]

    print(f">> Wisata '{nama_wisata}' dengan ID {wid} berhasil dihapus!")


def pemesanan_wisata():
    print("\n=== PEMESANAN WISATA ===")
    nama_pemesan = input("Masukkan nama pemesan: ")

    tanggal = input("Masukkan tanggal pemesanan (DD-MM-YYYY): ")

    tampilkan_wisata()
    pilihan = input("\nMasukkan ID wisata: ")

    if not pilihan.isdigit() or int(pilihan) not in wisata:
        print("!! Wisata tidak ditemukan.")
        return

    pilihan = int(pilihan)

    
    dewasa = input("Jumlah pengunjung dewasa: ")
    if not dewasa.isdigit():
        print("Harus berupa angka!")
        return
    dewasa = int(dewasa)

    anak = input("Jumlah pengunjung anak-anak: ")
    if not anak.isdigit():
        print("Harus berupa angka!")
        return
    anak = int(anak)

    
    print("\nJenis transportasi tersedia:")
    for t in transportasi:
        print("-", t)

    jenis = input("Pilih transportasi: ")
    if jenis not in transportasi:
        print("!! Jenis transportasi tidak valid.")
        return

  
    data = wisata[pilihan]
    biaya_dewasa = data["tiket_dewasa"] * dewasa
    biaya_anak = data["tiket_anak"] * anak
    biaya_parkir = data["parkir"]
    biaya_transport = transportasi[jenis]
    total = biaya_dewasa + biaya_anak + biaya_parkir + biaya_transport

    
    print("\nMetode Pembayaran:")
    print("1. CASH (Lunas)")
    print("2. DP 50% (Bayar dulu DP)")

    bayar = input("Pilih metode pembayaran (1/2): ")

    dp = 0
    sisa = 0

    if bayar == "2":
        dp = int(total * 0.50)
        sisa = total - dp
        metode = "DP 50%"
    else:
        metode = "CASH"

    
    no_hp_admin = "081234567890"
    no_rek_admin = "BRI - 123456789012345"

   
    laporan_pendapatan.append((nama_pemesan, data["nama"], total))

   
    print("\n=========== STRUK PEMBAYARAN ===========")
    print(f"Nama Pemesan : {nama_pemesan}")
    print(f"Tanggal Pesan : {tanggal}")
    print(f"Tempat Wisata: {data['nama']}")
    print(f"Dewasa       : {dewasa} x {data['tiket_dewasa']} = {biaya_dewasa}")
    print(f"Anak-anak    : {anak} x {data['tiket_anak']} = {biaya_anak}")
    print(f"Parkir       : {biaya_parkir}")
    print(f"Transportasi : {jenis} = {biaya_transport}")
    print("---------------------------------------")
    print(f"TOTAL BAYAR  : {total}")

    if bayar == "1":
        print("Metode Bayar : CASH (LUNAS)")
        print("---------------------------------------")
        print("STATUS       : PEMBAYARAN LUNAS")
    else:
        print("Metode Bayar : DP 50%")
        print(f"DP (50%)     : {dp}")
        print(f"Sisa Bayar   : {sisa}")
        print("---------------------------------------")
        print("STATUS       : BELUM LUNAS (DP 50%)")

    print("---------------------------------------")
    print(f"No HP Admin  : {no_hp_admin}")
    print(f"Rekening Adm : {no_rek_admin}")
    print("=======================================\n")

def rekomendasi_wisata():
    print("\n=== MENU REKOMENDASI WISATA ===")
    print("1. Rekomendasi berdasarkan budget")
    print("2. Rekomendasi berdasarkan lokasi")
    pilihan = input("Pilih menu (1/2): ")


    if pilihan == "1":
        print("\n=== REKOMENDASI BERDASARKAN BUDGET ===")
        budget = input("Masukkan budget Anda: ")
        if not budget.isdigit():
            print("Harus berupa angka!")
            return
        budget = int(budget)

        ditemukan = False
        print("\nWisata yang sesuai budget:")
        for wid, data in wisata.items():
            biaya_minimal = data["tiket_dewasa"] + data["parkir"]

            if biaya_minimal <= budget:
                print(f"- {data['nama']} (Lokasi: {data['lokasi']} | Minimal: {biaya_minimal})")
                ditemukan = True

        if not ditemukan:
            print("!! Tidak ada wisata yang sesuai budget.")


    elif pilihan == "2":
        print("\n=== REKOMENDASI BERDASARKAN LOKASI ===")
        lokasi_cari = input("Masukkan lokasi (kota/kabupaten): ").lower()

        ditemukan = False
        print("\nWisata pada lokasi tersebut:")
        for wid, data in wisata.items():
            if data["lokasi"].lower() == lokasi_cari:
                print(f"- {data['nama']} | Tiket Dewasa: {data['tiket_dewasa']} | Tiket Anak: {data['tiket_anak']}")
                ditemukan = True

        if not ditemukan:
            print("!! Tidak ada wisata pada lokasi tersebut.")

    else:
        print("Pilihan tidak valid!")


def tampilkan_laporan():
    print("\n=========== LAPORAN PEMESANAN WISATA ===========")

    if not laporan_pendapatan:
        print("Belum ada transaksi pemesanan.")
        return

    total_semua = 0
    for idx, (pemesan, wisata_nama, total) in enumerate(laporan_pendapatan, start=1):
        print(f"{idx}. Pemesan: {pemesan} | Wisata: {wisata_nama} | Total Bayar: {total}")
        total_semua += total

    print("-----------------------------------------------")
    print(f"TOTAL SELURUH PENDAPATAN : {total_semua}")
    print("================================================")


def menu():
    while True:
        print("\n====================================")
        print("     SISTEM ADMIN PARIWISATA        ")
        print("====================================")
        print("1. Tampilkan Tempat Wisata")
        print("2. Tambah Wisata")
        print("3. Ubah Wisata")
        print("4. Hapus Wisata")
        print("5. pemesanan wisata")
        print("6. Rekomendasi Wisata")
        print("7. Laporan Pendapatan")
        print("8. Keluar")
        print("====================================")

        pilihan = input("Masukkan pilihan: ")

        if pilihan == "1":
            tampilkan_wisata()
        elif pilihan == "2":
            tambah_wisata()
        elif pilihan == "3":
            ubah_wisata()
        elif pilihan == "4":
            hapus_wisata()
        elif pilihan == "5":
            pemesanan_wisata()
        elif pilihan == "6":
            rekomendasi_wisata()
        elif pilihan == "7":
            tampilkan_laporan()
        elif pilihan == "8":
            print("Terima kasih telah menggunakan sistem ini!")
            break
        else:
            print("Pilihan tidak valid!")

if login():
    print("\n=============================================================")
    print("      SELAMAT DATANG DI REKOMENDASI DESTINASI PARIWISATA")
    print("===============================================================")
    tampilkan_wisata()  
    menu()
