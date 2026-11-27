# ==========================================================
# BARBERSHOP LAVITA - Kelompok 4
# ==========================================================
import pandas as pd
from datetime import date

KOLOM = {
    "users":     ["username", "password", "role", "nama"],
    "layanan":   ["id", "nama", "harga"],
    "stok":      ["id", "nama", "stok"],
    "booking":   ["id", "tanggal", "jam", "antrean", "username", "nama", "layanan", "kapster", "status"],
    "transaksi": ["id", "tanggal", "customer", "layanan", "harga", "kapster", "metode", "bayar", "kembali"],
}


# ==========================================================
# DATA CSV
# ==========================================================
def baca(nama):
    df = pd.read_csv(nama + ".csv", dtype=str, keep_default_na=False)
    return df.to_dict("records")


def simpan(nama, data):
    df = pd.DataFrame(data, columns=KOLOM[nama])
    df.to_csv(nama + ".csv", index=False)


# ==========================================================
# Dat a Tambahan
# ==========================================================
def isi_teks(pesan):
    while True:
        t = input(pesan).strip().replace(",", " ")
        if t == "":
            print("Tidak boleh kosong!")
        else:
            return t


def isi_angka(pesan):
    while True:
        t = input(pesan).strip()
        if t == "":
            print("Tidak boleh kosong!")
        elif not t.isdigit():
            print("Harus angka bulat!")
        else:
            return int(t)


# input tanggal, bulan, tahun
def input_tanggal(pesan):
    hari_ini = str(date.today())
    hari_bulan = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    while True:
        t = input(pesan).strip()
        if t == "":
            return hari_ini
        b = input("Bulan (1-12): ").strip()
        y = input("Tahun (contoh 2026): ").strip()
        if not t.isdigit() or not b.isdigit() or not y.isdigit():
            print("Tanggal, bulan, dan tahun harus angka!")
        elif len(y) != 4:
            print("Tahun harus 4 digit, contoh 2026!")
        elif int(b) < 1 or int(b) > 12:
            print("Bulan harus 1-12!")
        else:
            maks = hari_bulan[int(b) - 1]
            if int(b) == 2 and int(y) % 4 == 0:
                maks = 29
            if int(t) < 1 or int(t) > maks:
                print(f"Tanggal bulan itu 1-{maks}!")
            else:
                bulan = str(int(b))
                tanggal = str(int(t))
                if int(b) < 10:
                    bulan = "0" + bulan
                if int(t) < 10:
                    tanggal = "0" + tanggal
                return y + "-" + bulan + "-" + tanggal


def input_jam(pesan):
    while True:
        t = input(pesan).strip()
        if len(t) != 5 or t[2] != ":":
            print("Format jam HH:MM, contoh 15:30")
        elif not t[:2].isdigit() or not t[3:].isdigit():
            print("Jam dan menit harus angka!")
        elif int(t[:2]) > 23 or int(t[3:]) > 59:
            print("Jam 00-23, menit 00-59!")
        else:
            return t


def id_baru(data):
    terbesar = 0
    for d in data:
        if int(d["id"]) > terbesar:
            terbesar = int(d["id"])
    return terbesar + 1


def pilih_data(data, kunci, pesan=""):
    if pesan == "":
        pesan = f"Masukkan {kunci}: "
    nilai = input(pesan).strip()
    for d in data:
        if d[kunci] == nilai:
            return d
    print(f"{kunci} tidak ditemukan!")
    return None


def tampil(data, kolom):
    if len(data) == 0:
        print("(data kosong)")
        return
    lebar = []                         
    for k in kolom:
        terpanjang = len(k)
        for d in data:
            if len(str(d[k])) > terpanjang:
                terpanjang = len(str(d[k]))
        lebar.append(terpanjang)
    garis = "-"                                  
    for w in lebar:
        garis = garis + "-" * (w + 3)
    judul = "|"
    for i in range(len(kolom)):
        judul = judul + " " + kolom[i].upper().ljust(lebar[i]) + " |"
    print(garis)
    print(judul)
    print(garis)
    for d in data:
        baris = "|"
        for i in range(len(kolom)):
            baris = baris + " " + str(d[kolom[i]]).ljust(lebar[i]) + " |"
        print(baris)
    print(garis)


def konfirmasi():
    while True:
        j = input("Data sudah benar? (y/n): ").strip().lower()
        if j == "y":
            return True
        elif j == "n":
            return False
        else:
            print("Ketik y atau n!")


def menu(judul, opsi):
    print(f"\n--- {judul} ---")
    for o in opsi:
        print(o)
    return input("Pilih: ").strip()


# ==========================================================
# LOGIN, REGISTER, PROFIL
# ==========================================================
def login():
    users = baca("users")
    percobaan = 0
    while percobaan < 3:
        u = input("Username: ").strip()
        p = input("Password: ").strip()
        print(f"Username : {u}")            
        print(f"Password : {p}")
        if konfirmasi():                        
            percobaan = percobaan + 1
            for d in users:
                if d["username"] == u and d["password"] == p:
                    return d
            print("Username atau password salah!")
    return None


def register():
    users = baca("users")
    while True:                                
        u = isi_teks("Username baru: ")
        nama = isi_teks("Nama lengkap: ")
        p = isi_teks("Password (min 6 karakter): ")
        print(f"Username : {u}")
        print(f"Nama     : {nama}")
        print(f"Password : {p}")
        if konfirmasi():
            break
    ada = False
    for d in users:
        if d["username"] == u:
            ada = True
    if ada:
        print("Username sudah dipakai!")
    elif len(p) < 6:
        print("Password minimal 6 karakter!")
    else:
        users.append({"username": u, "password": p, "role": "customer", "nama": nama})
        simpan("users", users)
        print("Registrasi berhasil, silakan login.")


def profil(user):
    print(f"\nUsername: {user['username']}")
    print(f"Nama    : {user['nama']}")
    print(f"Role    : {user['role']}")
    ganti = input("Ganti password? (y/n): ").lower()
    if ganti != "y":
        return
    lama = input("Password lama: ")
    baru = input("Password baru (min 6 karakter): ")
    ulang = input("Ulangi password baru: ")
    if lama != user["password"] or len(baru) < 6 or baru != ulang:
        print("Gagal: password lama salah, atau password baru kurang dari 6 karakter / tidak sama.")
    else:
        users = baca("users")
        for d in users:
            if d["username"] == user["username"]:
                d["password"] = baru
        simpan("users", users)
        user["password"] = baru
        print("Password berhasil diganti.")


# ==========================================================
# Tambah, tampil, cari, ubah, hapus
# ==========================================================
def menu_layanan(role):
    pilih = ""
    while pilih != "0":
        data = baca("layanan")
        opsi = ["1. Tampilkan", "2. Cari"]
        if role == "owner":
            opsi.append("3. Tambah")
            opsi.append("4. Ubah")
            opsi.append("5. Hapus")
        opsi.append("0. Kembali")
        pilih = menu("DATA LAYANAN", opsi)

        if pilih == "1":
            tampil(data, ["id", "nama", "harga"])
        elif pilih == "2":
            kata = isi_teks("Cari nama layanan: ").lower()
            hasil = []
            for d in data:
                if kata in d["nama"].lower():
                    hasil.append(d)
            tampil(hasil, ["id", "nama", "harga"])
        elif pilih == "3" and role == "owner":
            nama = isi_teks("Nama layanan: ")
            harga = isi_angka("Harga (Rp): ")
            data.append({"id": id_baru(data), "nama": nama, "harga": harga})
            simpan("layanan", data)
            print("Layanan ditambahkan.")
        elif pilih == "4" and role == "owner":
            tampil(data, ["id", "nama", "harga"])
            d = pilih_data(data, "id")
            if d != None:
                d["nama"] = isi_teks("Nama baru: ")
                d["harga"] = isi_angka("Harga baru (Rp): ")
                simpan("layanan", data)
                print("Layanan diperbarui.")
        elif pilih == "5" and role == "owner":
            tampil(data, ["id", "nama", "harga"])
            d = pilih_data(data, "id")
            if d != None:
                yakin = input(f"Hapus '{d['nama']}'? (y/n): ").lower()
                if yakin == "y":
                    data.remove(d)
                    simpan("layanan", data)
                    print("Layanan dihapus.")
        elif pilih == "0":
            print("Kembali ke menu utama.")
        else:
            print("Pilihan tidak valid!")


def menu_stok(role):
    pilih = ""
    while pilih != "0":
        data = baca("stok")
        opsi = ["1. Tampilkan", "2. Cari"]
        if role == "owner":
            opsi.append("3. Tambah Barang Baru")
            opsi.append("4. Ubah Nama Barang dan Update Stock")
            opsi.append("5. Hapus")
        opsi.append("6. Pemakaian barang")
        opsi.append("0. Kembali")
        pilih = menu("STOK PERLENGKAPAN BARBERSHOP", opsi)

        if pilih == "1":
            tampil(data, ["id", "nama", "stok"])
        elif pilih == "2":
            kata = isi_teks("Cari nama barang: ").lower()
            hasil = []
            for d in data:
                if kata in d["nama"].lower():
                    hasil.append(d)
            tampil(hasil, ["id", "nama", "stok"])
        elif pilih == "3" and role == "owner":
            nama = isi_teks("Nama barang: ")
            jumlah = isi_angka("Jumlah stok: ")
            data.append({"id": id_baru(data), "nama": nama, "stok": jumlah})
            simpan("stok", data)
            print("Barang ditambahkan.")
        elif pilih == "4" and role == "owner":
            tampil(data, ["id", "nama", "stok"])
            d = pilih_data(data, "id")
            if d != None:
                d["nama"] = isi_teks("Nama baru: ")
                d["stok"] = isi_angka("Jumlah stok baru: ")
                simpan("stok", data)
                print("Barang diperbarui.")
        elif pilih == "5" and role == "owner":
            tampil(data, ["id", "nama", "stok"])
            d = pilih_data(data, "id")
            if d != None:
                yakin = input(f"Hapus '{d['nama']}'? (y/n): ").lower()
                if yakin == "y":
                    data.remove(d)
                    simpan("stok", data)
                    print("Barang dihapus.")
        elif pilih == "6":
            tampil(data, ["id", "nama", "stok"])
            d = pilih_data(data, "id", "Masukkan nomor barang yang mau dicatat: ")
            if d != None:
                jumlah = isi_angka("Jumlah dipakai: ")
                if jumlah > int(d["stok"]):
                    print("Stok tidak cukup!")
                else:
                    d["stok"] = int(d["stok"]) - jumlah
                    simpan("stok", data)
                    print(f"Stok {d['nama']} sekarang: {d['stok']}")
        elif pilih == "0":
            print("Kembali ke menu utama.")
        else:
            print("Pilihan tidak valid!")


# ==========================================================
# Booking, antrean
# ==========================================================
def buat_booking(user):
    layanan = baca("layanan")
    booking = baca("booking")
    tampil(layanan, ["id", "nama", "harga"])
    l = pilih_data(layanan, "id", "Silakan pilih nomor layanan yang digunakan: ") 
    if l == None:
        return

    if user["role"] == "customer":
        nama = user["nama"]
        username = user["username"]
    else:
        nama = isi_teks("Nama customer: ")
        username = "-"

    tanggal = ""
    while tanggal == "":
        t = input_tanggal("Tanggal (1-31, kosong = hari ini): ")
        if t >= str(date.today()):
            tanggal = t
        else:
            print("Tanggal sudah lewat!")
    jam = input_jam("Jam (HH:MM): ")

    nomor = 1
    terpakai = []
    for d in booking:
        if d["tanggal"] == tanggal:
            nomor = nomor + 1
            if d["jam"] == jam and d["status"] != "Batal":
                terpakai.append(d["kapster"])

    kapster = ""
    users = baca("users")
    for d in users:
        if d["role"] == "kapster" and d["nama"] not in terpakai and kapster == "":
            kapster = d["nama"]
    if kapster == "":
        print("Semua kapster penuh pada jam itu, pilih jam lain!")
        return

    booking.append({"id": id_baru(booking), "tanggal": tanggal, "jam": jam, "antrean": nomor,
                    "username": username, "nama": nama, "layanan": l["nama"],
                    "kapster": kapster, "status": "Menunggu"})
    simpan("booking", booking)
    print(f"Booking berhasil! Antrean {nomor}, {tanggal} jam {jam}, kapster {kapster}.")


def menu_booking(user):
    role = user["role"]
    kolom = ["id", "tanggal", "jam", "antrean", "nama", "layanan", "kapster", "status"]
    pilih = ""
    while pilih != "0":
        if role == "customer":
            opsi = ["1. Buat booking", "2. Lihat booking saya", "3. Batalkan booking saya", "0. Kembali"]
        else:
            opsi = ["1. Buat booking", "2. Lihat booking", "3. Cari booking", "4. Ubah status booking", "0. Kembali"]
        pilih = menu("BOOKING DAN ANTREAN", opsi)

        semua = baca("booking")
        data = []
        for d in semua:
            if role != "customer" or d["username"] == user["username"]:
                data.append(d)

        if pilih == "1":
            buat_booking(user)
        elif pilih == "2":
            tampil(data, kolom)
        elif pilih == "3" and role != "customer":
            kata = isi_teks("Cari (tanggal / nama): ").lower()
            hasil = []
            for d in data:
                if kata in d["tanggal"] or kata in d["nama"].lower():
                    hasil.append(d)
            tampil(hasil, kolom)
        elif pilih == "3" and role == "customer":
            tampil(data, kolom)
            d = pilih_data(data, "id")
            if d != None:
                if d["status"] == "Menunggu":
                    d["status"] = "Batal"
                    simpan("booking", semua)
                    print("Booking dibatalkan.")
                else:
                    print("Hanya booking berstatus Menunggu yang bisa dibatalkan.")
        elif pilih == "4" and role != "customer":
            tampil(data, kolom)
            d = pilih_data(data, "id")
            if d != None:
                s = input("Status baru (1. Menunggu  2. Selesai  3. Batal): ").strip()
                if s == "1":
                    d["status"] = "Menunggu"
                elif s == "2":
                    d["status"] = "Selesai"
                elif s == "3":
                    d["status"] = "Batal"
                else:
                    print("Pilihan tidak valid, status tidak diubah.")
                if s == "1" or s == "2" or s == "3":
                    simpan("booking", semua)
                    print("Status diperbarui.")
        elif pilih == "0":
            print("Kembali ke menu utama.")
        else:
            print("Pilihan tidak valid!")


# ==========================================================
# KASIR (olah data, hitung total, kembalian)
# ==========================================================
def kasir(user):
    layanan = baca("layanan")
    transaksi = baca("transaksi")
    tampil(layanan, ["id", "nama", "harga"])
    l = pilih_data(layanan, "id", "Silakan pilih nomor layanan yang ingin digunakan: ")  
    if l == None:
        return
    customer = isi_teks("Nama customer: ")

    if user["role"] == "kapster":
        kapster = user["nama"]
    else:
        daftar = []
        for d in baca("users"):
            if d["role"] == "kapster":
                daftar.append(d)
        tampil(daftar, ["username", "nama"])
        k = pilih_data(daftar, "username", "Silakan pilih username kapster: ")  
        if k == None:
            return
        kapster = k["nama"]

    metode = ""
    while metode == "":
        pilih = input("Metode bayar (1. Tunai  2. Transfer): ").strip()
        if pilih == "1":
            metode = "Tunai"
        elif pilih == "2":
            metode = "Transfer"
        else:
            print("Pilih 1 atau 2!")

    harga = int(l["harga"])
    bayar = harga
    if metode == "Tunai":
        bayar = isi_angka("Uang diterima: ")
        while bayar < harga:
            print(f"Uang kurang Rp{harga - bayar}!")
            bayar = isi_angka("Uang diterima: ")
    kembali = bayar - harga

    t = {"id": id_baru(transaksi), "tanggal": str(date.today()), "customer": customer,
         "layanan": l["nama"], "harga": harga, "kapster": kapster,
         "metode": metode, "bayar": bayar, "kembali": kembali}
    transaksi.append(t)
    simpan("transaksi", transaksi)

    print("\n===== STRUK BARBERSHOP LAVITA =====")
    print(f"No        : {t['id']}")
    print(f"Tanggal   : {t['tanggal']}")
    print(f"Customer  : {customer}")
    print(f"Kapster   : {kapster}")
    print(f"Layanan   : {l['nama']}")
    print(f"Total     : Rp{harga}")
    print(f"Bayar ({metode}): Rp{bayar}")
    print(f"Kembali   : Rp{kembali}")
    print("Terima kasih Sudah Berkunjung!!!")


# ==========================================================
# REKAP
# ==========================================================
def rekap_harian(tanggal):
    omzet = 0
    jumlah_customer = 0
    hitung = {}
    for d in baca("transaksi"):
        if d["tanggal"] == tanggal:
            omzet = omzet + int(d["harga"])
            jumlah_customer = jumlah_customer + 1
            if d["layanan"] in hitung:
                hitung[d["layanan"]] = hitung[d["layanan"]] + 1
            else:
                hitung[d["layanan"]] = 1

    terlaris = "-"
    jumlah = 0
    for nama in hitung:
        if hitung[nama] > jumlah:
            terlaris = nama
            jumlah = hitung[nama]

    print(f"\n=== REKAP HARIAN {tanggal} ===")
    print(f"Jumlah customer  : {jumlah_customer}")
    print(f"Omzet            : Rp{omzet}")
    print(f"Layanan terlaris : {terlaris} ({jumlah}x)")
    return omzet


def rekap_bulanan(bulan):
    omzet = 0
    jumlah_customer = 0
    hitung = {}
    for d in baca("transaksi"):
        if d["tanggal"][:7] == bulan:
            omzet = omzet + int(d["harga"])
            jumlah_customer = jumlah_customer + 1
            if d["layanan"] in hitung:
                hitung[d["layanan"]] = hitung[d["layanan"]] + 1
            else:
                hitung[d["layanan"]] = 1

    terlaris = "-"
    jumlah = 0
    for nama in hitung:
        if hitung[nama] > jumlah:
            terlaris = nama
            jumlah = hitung[nama]

    print(f"\n=== REKAP BULANAN {bulan} ===")
    print(f"Jumlah customer  : {jumlah_customer}")
    print(f"Omzet            : Rp{omzet}")
    print(f"Layanan terlaris : {terlaris} ({jumlah}x)")
    return omzet


def menu_rekap():
    pilih = ""
    while pilih != "0":
        pilih = menu("REKAP TRANSAKSI BARBERSHOP (OWNER)", ["1. Rekap harian", "2. Rekap bulanan", "3. Semua transaksi", "0. Kembali"])
        if pilih == "1":
            tanggal = input_tanggal("Tanggal (1-31, kosong = hari ini): ")
            rekap_harian(tanggal)
        elif pilih == "2":
            bulan = input("Bulan (angka 1-12, kosong = bulan ini): ").strip()
            hasil = ""
            if bulan == "":
                hasil = str(date.today())[:7]
            elif bulan.isdigit():
                if int(bulan) >= 1 and int(bulan) <= 12:
                    if int(bulan) < 10:
                        hasil = str(date.today())[:5] + "0" + str(int(bulan))
                    else:
                        hasil = str(date.today())[:5] + str(int(bulan))
            if hasil == "":
                print("Masukkan angka 1-12!")
            else:
                omzet = rekap_bulanan(hasil)
                target = input("Target omzet (kosong = lewati): ").strip()
                if target.isdigit() and int(target) > 0:
                    persen = omzet * 100 // int(target)
                    print(f"Pencapaian target Rp{target}: {persen}%")
        elif pilih == "3":
            tampil(baca("transaksi"), ["id", "tanggal", "customer", "layanan", "harga", "kapster", "metode"])
        elif pilih == "0":
            print("Kembali ke menu utama.")
        else:
            print("Pilihan tidak valid!")


# ==========================================================
# MENU UTAMA & KELUAR 
# ==========================================================
def menu_utama(user):
    role = user["role"]
    pilih = ""
    while pilih != "0":
        opsi = ["1. Data Layanan", "2. Booking dan Antrean"]
        if role != "customer":
            opsi.append("3. Kasir")
            opsi.append("4. Stok Perlengkapan")
        if role == "owner":
            opsi.append("5. Rekap")
        opsi.append("6. Profil")
        opsi.append("0. Logout")
        pilih = menu(f"BARBERSHOP LAVITA - {user['nama']} ({role})", opsi)

        if pilih == "1":
            menu_layanan(role)
        elif pilih == "2":
            menu_booking(user)
        elif pilih == "3" and role != "customer":
            kasir(user)
        elif pilih == "4" and role != "customer":
            menu_stok(role)
        elif pilih == "5" and role == "owner":
            menu_rekap()
        elif pilih == "6":
            profil(user)
        elif pilih == "0":
            print("Logout berhasil.")
        else:
            print("Pilihan tidak valid!")


def main():
    pilih = ""
    while pilih != "0":
        pilih = menu("BARBERSHOP LAVITA", ["1. Login", "2. Register ", "0. Keluar program"])
        if pilih == "1":
            user = login()
            if user != None:
                menu_utama(user)
            else:
                print("Gagal login 3x.")
        elif pilih == "2":
            register()
        elif pilih == "0":
            print("Terima kasih sudah menggunakan program kami.")
        else:
            print("Pilihan tidak valid!")


main()
