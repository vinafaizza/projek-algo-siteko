import pandas as pd
import os
import csv
from datetime import datetime
from tabulate import tabulate


def menu_awal():
    file_admin()
    filenya()
    while True:
        os.system('cls')
        header()
        print("1. Admin")
        print("2. Pengguna")
        print("Ctrl + C untuk keluar aplikasi")

        pilihan_menuawal = input('Masuk Sebagai: ')

        if pilihan_menuawal == "1":
            login_admin()
        elif pilihan_menuawal == "2":
            pengguna()
        else:
            print('Maaf, Mohon inputkan nomor yang benar!')
            input('Enter untuk lanjut.')
            continue


def file_admin():
    if not os.path.exists('Data Admin.csv'):
        admin = {
            'Username' : ['admin'],
            'Password' : ['admin'],
            }
        admin = pd.DataFrame(admin)
        admin.to_csv('Data Admin.csv', index = False)


def login_admin():
    file_admin()
    while True:
        os.system('cls')
        print(60* "=")
        tengah ="SELAMAT DATANG ADMIN".center(60)
        print(tengah)
        print(60* "=")
        print()
        username = input('Masukkan Username: ')
        password = input('Masukkan Password: ')
        if username == "" and password == "":
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Username dan Password Tidak Boleh Kosong!')
            input('Enter Untuk Lanjut')
            return
        if username == "":
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Username Tidak Boleh Kosong!')
            input('Enter Untuk Lanjut')
            return  
        if password == "":
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Password Tidak Boleh Kosong!')
            input('Enter Untuk Lanjut')
            return 
        
        ketemu = False
        with open('Data Admin.csv', newline='') as file:
            reader = csv.DictReader(file)
            for data in reader:
                if data['Username'] == username and data['Password'] == password:
                    ketemu = True
                    menu_admin()
                    break
        if not ketemu:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Username atau Password Salah!')
            input('Enter Untuk Lanjut')
            menu_awal()
            break


def buat_akun_admin():
    file_admin()
    os.system('cls')
    print(60* "=")
    tengah ="BUAT AKUN ADMIN".center(60)
    print(tengah)
    print(60* "=")
    print()
    username_baru = input('Masukkan Username: ')
    password_baru = input('Masukkan Password: ')
    if username_baru == "" and password_baru == "":
        os.system('cls')
        print('Username dan Password Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return
    if username_baru == "":
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Username Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return  
    if password_baru == "":
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Password Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return 
    
    atmin = pd.read_csv('Data Admin.csv')
    if username_baru in atmin['Username'].values:
        os.system('cls')
        print('\n =====GAGAL=====')
        print(f'Username "{username_baru}" Sudah Digunkan!')
        input('Enter Untuk Lanjut')
        return
        
    atmin = pd.concat([atmin, pd.DataFrame({
        "Username": [username_baru], 
        "Password": [password_baru]
        })], ignore_index=True)
    atmin.to_csv('Data Admin.csv', index=False)
    os.system('cls')
    print('\n =====BERHASIL=====')
    print("Akun Berhasil Dibuat!")
    input('Enter Untuk Lanjut')
    menu_pengaturan_admin()
    

def reset_password_admin():
    print(60* "=")
    tengah ="RESET PASSWORD AKUN ADMIN".center(60)
    print(tengah)
    print(60* "=")
    print()

    atmin = pd.read_csv('Data Admin.csv')

    username = input('Masukkan Username: ')
    password_lama = input('Masukkan Password Lama: ')

    if ((atmin['Username'] == username) & (atmin['Password'] == password_lama)).any():
        os.system('cls')
        password_baru = input('Masukkan Password Baru: ')
        if password_baru == "":
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Password Baru Tidak Boleh Kosong')
            input('Enter Untuk Lanjut')
            return
        konfirmasi = input('Konfirmasi Passwordnya: ')

        if password_baru != konfirmasi:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('\n Mohon Masukkan Password Dengan Benar!')
            input('Enter Untuk Lanjut')
            return

        atmin.loc[atmin['Username']== username, 'Password'] = password_baru
        atmin.to_csv('Data Admin.csv',  index=False)

        os.system('cls')
        print('\n =====BERHASIL=====')
        print(f'Password Akun Admin "{username}" Berhasil Diubah!')
        input('Enter Untuk Lanjut')
        menu_pengaturan_admin()
    else:
        os.system('cls')
        print('Username atau Password Salah!')
        input('Enter Untuk Lanjut')
        menu_pengaturan_admin()



def menu_pengaturan_admin():
    file_admin()
    while True:
        os.system('cls')
        print(60* '=')
        tengah ='MENU PENGATURAN ADMIN'.center(60)
        print(tengah)
        print()
        print('1. Buat Akun Admin')
        print('2. Ubah Password')
        print('0. Kembali')

        input_pengaturan = input('Masukkan Pilihan: ')
        if input_pengaturan == "1":
            buat_akun_admin()
        elif input_pengaturan == "2":
            reset_password_admin()
        elif input_pengaturan == "0":
            menu_admin()
        else:
            os.system('cls')
            print('Maaf, Mohon inputkan nomor yang benar!')
            input('Enter untuk lanjut.')
            menu_pengaturan_admin()
            break


#NGANU FILE
def filenya():
    if not os.path.exists('Data Produk.csv'):
        produk = {
            'Nama Produk': ["Teh", "Kopi"],
            'Jumlah /kg' : [0,0],
            'Harga (Rp)' : [0,0]
        }
        produk = pd.DataFrame(produk)
        produk.to_csv('Data Produk.csv', index = False)

#MENU ADMIN
def menu_admin():
    filenya()
    while True:
        os.system('cls')
        print(60* '=')
        print('MENU ADMIN'.center(60))
        print(60* '=')
        lihat_produk()
        print('Pilihlah Pilihan:')
        print()
        print('1. Ubah Harga')
        print('2. Tambah Stock')
        print('3. Kurangi Stock')
        print('4. Tambah Produk')
        print('5. Hapus Produk')
        print('6. Lihat Riwayat Pelanggan')
        print('0. Kembali ke Menu Utama')
        print('99. Pengaturan Admin')

        pilihan_menu_admin = input('Masukkan Pilihan: ')
        if pilihan_menu_admin == "1":
            ubah_harga_produk()
        elif pilihan_menu_admin == "2":
            nambah_stok_produk()
        elif pilihan_menu_admin == "3":
            ngurang_stok_produk()
        elif pilihan_menu_admin == "4":
            tambah_data()
        elif pilihan_menu_admin == "5":
            hapus_data()
        elif pilihan_menu_admin == "6":
            lihat_riwayat()
        elif pilihan_menu_admin == "0":
            menu_awal()
            break
        elif pilihan_menu_admin == "99":
            menu_pengaturan_admin()
        else:
            os.system('cls')
            print('Masukkan Pilihan Yang Benar!')
            input('Enter Untuk Lanjut')
            continue


#MELIHAT DATA
def lihat_produk():
    z = pd.read_csv('Data Produk.csv')
    z.index =  range(1,len(z) + 1,)
    tabel = tabulate(z,
        headers="keys",
        tablefmt="grid",    
        stralign="center",   
        numalign="center"    
    )
    print(tabel)


#MERUBAH HARGA
def ubah_harga_produk():
    filenya()
    os.system('cls')
    print("\n =====DATA PRODUK SAAT INI=====".center(60))
    lihat_produk()
    print() 

    z = pd.read_csv('Data Produk.csv')
    try:
        index = int(input('Masukkan Nomor Produk Yang Akan Diubah Harganya: '))
        indek = index - 1
        if indek < 0 or indek >= len(z):
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'Nomor Produk "{index}" Tidak Ada!')
            input('Enter Untuk Lanjut')
            return

        harga_baru = int(input(f'Masukkan Harga Baru "{z.loc[indek,'Nama Produk']}": Rp.'))
        if harga_baru <= 999:
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'Harga "Rp.{harga_baru}" Harus Diatas 1000!')
            input('Enter Untuk Lanjut')
            return

        z.loc[indek, 'Harga (Rp)'] = harga_baru
        z.to_csv('Data Produk.csv', index=False)

        os.system('cls')
        print('\n =====BERHASIL=====')
        print(f'Harga "{z.loc[indek, 'Nama Produk']}" Berhasil Diubah Rp.{harga_baru}')
        input('Enter Untuk Lanjut')
        menu_admin()

    except ValueError:
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Mohon Input Stok Yang Benar Yaaa')
        print()
        input('Enter Untuk Lanjut')
        return


#MENAMBAH STOK
def nambah_stok_produk():
    filenya()
    os.system('cls')
    print("\n =====DATA PRODUK SAAT INI=====".center(60))
    lihat_produk()
    print() 

    z = pd.read_csv('Data Produk.csv')
    try:
        index = int(input('Masukkan Nomor Produk Yang Akan Ditambahkan: '))
        indek = index - 1
        if indek < 0 or indek >= len(z):
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'Nomor Produk "{index}" Tidak Ada!')
            input('Enter Untuk Lanjut')
            return

        tambah = int(input(f'Masukkan Tambahan Stok "{z.loc[indek,'Nama Produk']}": '))
        if tambah <= 0:
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'Stok "{tambah}" Tidak Ditambahkan!')
            input('Enter Untuk Lanjut')
            return

        z.loc[indek, 'Jumlah /kg'] += tambah
        z.to_csv('Data Produk.csv', index=False)

        os.system('cls')
        print('\n =====BERHASIL=====')
        print(f'Stok "{z.loc[indek, 'Nama Produk']}" Berhasil Ditambah {tambah} Kg')
        input('Enter Untuk Lanjut')
        menu_admin()

    except ValueError:
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Mohon Input Stok Yang Benar!')
        print()
        input('Enter Untuk Lanjut')
        return


#NGURANGIN STOK
def ngurang_stok_produk():
    filenya()
    os.system('cls')
    print("\n =====DATA PRODUK SAAT INI=====".center(60))
    lihat_produk()
    print()

    x = pd.read_csv('Data Produk.csv') 
    try:
        index = int(input('Masukkan Nomor Stok Produk Yang Dikurangkan: '))
        indek = index - 1

        if indek < 0 or indek >= len(x):
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'Nomor Produk "{index}" Tidak Ada!')
            input('Enter Untuk Lanjut')
            return
        
        kurang = int(input(f'Masukkan Pengurangan Stok "{x.loc[indek,'Nama Produk']}": '))
        if kurang <= 0:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Pengurangan Harus Lebih Dari 0!')
            input('Enter Untuk Lanjut')
            return
        if kurang >= x.loc[indek, 'Jumlah /kg']:
            os.system('cls')
            print('\n =====GAGAL=====')
            print(f'"{kurang}" Lebih Besar Daripada Stok Saat Ini!')
            input('Enter Untuk Lanjut')
            return
        
        x.loc[indek, 'Jumlah /kg'] -= kurang
        x.to_csv('Data Produk.csv', index=False)

    except ValueError:
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Mohon Input Yang Benar!')
        print()
        input('Enter Untuk Lanjut')
        return
            

#TAMBAH DATA
def tambah_data():
    filenya()
    os.system('cls')
    print("\n =====DATA PRODUK SAAT INI=====".center(60))
    lihat_produk()
    print()
    z = pd.read_csv('Data Produk.csv')

    nama = input("Masukkan Nama Produk Baru: ").strip()
    if nama == "":
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Nama Produk Tidak Boleh Kosong!')
        input('Enter Untuk Lanjut')
        return
    nama_besar = nama.title()
    if nama_besar in z['Nama Produk'].values:
        os.system('cls')
        print('\n =====GAGAL=====')
        print(f'Produk "{nama_besar}" Sudah Ada!')
        input('Enter Untuk Lanjut')
        return

    try:
        jumlah = int(input("Masukkan Jumlahnya (kg): "))
        if jumlah <= 0:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Stok Harus Lebih Dari 0!')
            input('Enter Untuk Lanjut')
            return
        if jumlah > 1000:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Stok Maksimal 1000 kg!')
            input('Enter Untuk Lanjut')
            return
        
        harga = int(input("Masukkan Harganya: Rp."))
        if harga <= 999:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Harga Harus Lebih Dari 1000!')
            input('Enter Untuk Lanjut')
            return
        
        z = pd.concat([z, pd.DataFrame({
            'Nama Produk': [nama_besar], 
            'Jumlah /kg': [jumlah], 
            'Harga (Rp)':[harga]
            })], ignore_index = True)
        z.to_csv('Data Produk.csv', index=False)

        os.system('cls')
        print('\n =====BERHASIL=====')
        print(f'Produk "{nama_besar}" Berhasil Ditambahkan!')
        input('Enter Untuk Lanjut')
        menu_admin()

    except ValueError:
        os.system('cls')
        print('\n =====GAGAL=====')
        print('Mohon Input Yang Benar!')
        print()
        input('Enter Untuk Lanjut')
        return


#HAPUS DATA
def hapus_data():
    filenya()
    os.system('cls')
    print("\n =====DATA PRODUK SAAT INI=====".center(60))
    lihat_produk()
    print()

    z = pd.read_csv('Data Produk.csv')
    while True:
        try:
            index = int(input('Masukkan Nomor Produk Yang Mau Dihapus: '))
            indek = index - 1

            if indek < 0 or indek >= len(z):
                os.system('cls')
                print('\n =====GAGAL=====')
                print(f'Nomor Produk "{index}" Tidak Ada!')
                input('Enter Untuk Lanjut')
                return
            
            konfirmasi = input(f'Apakah Yakin Ingin Menghapus "{z.loc[indek,'Nama Produk']}"? (y/n): ').lower()
            if konfirmasi == "n":
                return
            elif konfirmasi == "y":        
                produk = z.loc[indek, 'Nama Produk']
                z = z.drop(indek)
                z = z.reset_index(drop=True)
                z.to_csv('Data Produk.csv', index=False)

                os.system('cls')
                print('\n =====BERHASIL=====')
                print(f'Produk "{produk}" Berhasil Dihapus!')
                input('Enter Untuk Lanjut')
                menu_admin()
            else:
                os.system('cls')
                print('\n =====GAGAL=====')
                print('Mohon Input Yang Benar!')
                print()
                input('Enter Untuk Lanjut')
                return

        except ValueError:
            os.system('cls')
            print('\n =====GAGAL=====')
            print('Mohon Input Yang Benar!')
            print()
            input('Enter Untuk Lanjut')
            continue

def lihat_riwayat():
    os.system('cls')
    print(60 * "=")
    print("RIWAYAT BELANJA".center(60))
    print(60 * "=")

    if not os.path.exists('riwayat_transaksi.csv'):
        os.system('cls')
        print('\n =====GAGAL=====')
        print("\nBelum ada riwayat transaksi!")
        input("\nEnter untuk kembali.")
        return
    
    z = pd.read_csv('riwayat_transaksi.csv')

    if z.empty:
        os.system('cls')
        print('\n =====GAGAL=====')
        print("\nBelum ada riwayat transaksi!")
        input("\nEnter untuk kembali.")
        return

    z.index = range(1, len(z) + 1)

    tabel = tabulate(z,
        headers="keys",
        tablefmt="grid",    
        showindex=False,
        stralign="center",   
        numalign="center"    
    )
    print("\n" + tabel + "\n")
    input("Enter untuk kembali.")

    
#PENGGUNA
def pengguna():
    while True:
        os.system('cls')
        print(60*"=")
        tengah="SELAMAT DATANG PENGGUNA".center(60)
        print(tengah)
        print(60*"=")
        print("1. Login User")
        print("2. Register User")
        print("0. Keluar")

        pilihan_menuuser = input('Masuk Sebagai: ')

        if pilihan_menuuser == "1":
            login_user()
        elif pilihan_menuuser == "2":
            register_user()
        elif pilihan_menuuser == "0":
            menu_awal()
        else:
            os.system('cls')
            print('Mohon inputkan nomor yang benar.')
            input('Enter untuk lanjut.')
            pengguna()
            break

def login_user():
    os.system('cls')
    print(60*"=")
    tengah="SELAMAT DATANG USER".center(60)
    print(tengah)
    print(60*"=")
    username = input("Masukkan Username : ")
    password = input("Masukkan Password : ")
    if username == "" and password == "":
        os.system('cls')
        print("Login gagal! Username dan Password Tidak Boleh Kosong.")
        input('Enter Untuk Lanjut')
        return
    if username == "":
        os.system('cls')
        print("Login gagal! Username Tidak Boleh Kosong.")
        input('Enter Untuk Lanjut')
        return
    if password == "":
        os.system('cls')
        print("Login gagal! Password Tidak Boleh Kosong.")
        input('Enter Untuk Lanjut')
        return
    
    if not os.path.exists("datauser.csv"):
        os.system('cls')
        print("Belum ada akun terdaftar, Silakan buat akun.")
        input('Enter untuk lanjut.')
        return

    with open("datauser.csv", newline='') as file:
        reader = csv.DictReader(file)
        for data in reader:
            if data["username"] == username and data["password"] == password:
                print(f"Login berhasil! Selamat datang, {username}")
                MenuUtama(username)
                return
    os.system('cls')    
    print("Login gagal! Username atau password salah.")
    input('Enter untuk lanjut.')


def register_user():
    os.system('cls')
    print(60*"=")
    tengah="REGISTER AKUN USER BARU".center(60)
    print(tengah)
    print(60*"=")
    username = input("Masukkan username baru: ")
    password = input("Masukkan password: ")

    if username == "" and password == "":
        os.system('cls')
        print('Username dan Password Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return
    if username == "":
        os.system('cls')
        print('Username Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return  
    if password == "":
        os.system('cls')
        print('Password Tidak Boleh Kosong')
        input('Enter Untuk Lanjut')
        return 
    
    if not os.path.exists("datauser.csv"):
        x = pd.DataFrame(columns=["username", "password"])
        x.to_csv("datauser.csv", index=False)

    x = pd.read_csv("datauser.csv")
    if username in x["username"].values:
        os.system('cls')
        print("Username sudah digunakan, silakan pilih yang lain.")
        input('Enter untuk lanjut.')
        return

    x = pd.concat([x, pd.DataFrame({"username": [username], "password": [password]})], ignore_index=True)
    x.to_csv("datauser.csv", index=False)
    
    os.system('cls')
    print("Akun berhasil dibuat! Silakan login sekarang.")
    input('Enter untuk lanjut.')

def MenuUtama(user):
    while True:
        os.system('cls')
        print(60*"=")
        tengah="MENU UTAMA USER".center(60)
        print(tengah)
        print(60*"=")
        lihat_produk()
        print(60*"_")
        while True:
            print("\n===== MENU USER =====")
            print("1. Beli")
            print("2. Keranjang Belanja") 
            print("0. Keluar")
            try:
                pilihan = int(input("Masukkan pilihan menu : ").strip())
            except ValueError:
                os.system('cls')
                print("Masukkan Nomor Yang Benar")
                input('Enter untuk lanjut.')
                continue
            if pilihan == 1:
                beli(user)
            elif pilihan == 2:
                keranjang(user)
            elif pilihan == 0:
                return
            break


def beli(user):
    while True: 
        os.system('cls')
        print(60*"=")
        tengah="BELANJA PRODUK".center(60)
        print(tengah)
        print(60*"=")
        lihat_produk()
        print(60*"_")
        tampilkan_keranjang_sementara(user)
        produk = pd.read_csv('Data Produk.csv')
           
        while True:
            tampilkan_keranjang_sementara(user)
            pilihan_input = input("\nPilih nomor produk (Enter untuk selesai, 0 untuk batal): ").strip()
            
            if pilihan_input == "":  
                if os.path.exists('keranjang.csv'):
                    keranjang_df = pd.read_csv('keranjang.csv')
                    keranjang_user = keranjang_df[keranjang_df['Username'] == user]
                if not  keranjang_user.empty:
                        pilihan_akhir = tampilkan_pilihan_akhir(user)
                        if pilihan_akhir:
                            return
                        else:
                            continue   
                else:
                    os.system('cls')
                    print("\nKeranjang kosong!")
                    input("Enter untuk lanjut.")
                    return

            if pilihan_input == "0":
                konfirmasi = input("Yakin ingin membatalkan belanja? [Y] [N]: ").upper()
                if konfirmasi == 'Y':
                    os.system('cls')
                    print("Belanja Dibatalkan!")
                    input("Enter untuk lanjut.")
                    return
                else:
                    continue
            try:
                pilihan = int(pilihan_input)
                pilihan_index = pilihan - 1
                if pilihan_index < 0 or pilihan_index >= len(produk):
                    os.system('cls')
                    print(f'\nNomor Produk "{pilihan}" Tidak Ada!')
                    input('Enter Untuk Lanjut')
                    continue
                break

            except ValueError:
                os.system('cls')
                print("Input harus berupa angka, Enter untuk selesai, atau 0 untuk batal!")
                input("Enter untuk lanjut.")
                continue
        
        nama_produk = produk.iloc[pilihan_index, 0]
        harga_produk = int(produk.iloc[pilihan_index, 2])
        stok_tersedia = int(produk.iloc[pilihan_index, 1])
        
        if stok_tersedia <= 0:
            os.system('cls')
            print("\nMaaf, stok produk habis!")
            input("Enter untuk memilih produk lain.")
            continue
        
        while True:
            try:
                jumlah_input = int(input("\nMasukkan jumlah (0 untuk batal): ").strip())
                if jumlah_input < 0:
                    os.system('cls')
                    print('Jumlah Harus Lebih Dari 0!')
                    input('Enter Untuk Lanjut')
                    continue                 
                if jumlah_input == 0:
                    os.system('cls')
                    print("Produk dibatalkan")
                    input("Enter Untuk Lanjut.")
                    break
                elif jumlah_input > stok_tersedia:
                    print(f"Stok tidak mencukupi! Stok yang tersedia hanya: {stok_tersedia} kg")
                    continue
                else:
                    total_harga = harga_produk * jumlah_input

                    masukin_keranjang(user, nama_produk, jumlah_input, harga_produk, total_harga)
                    break
                    
            except ValueError:
                os.system('cls')
                print("Input harus berupa angka!")
                input("Enter Untuk Lanjut.")
                continue

def masukin_keranjang(user, nama_produk, jumlah_input, harga_satuan, total_harga):
    if not os.path.exists('keranjang.csv'):
        keranjang_df = pd.DataFrame(columns=['Username', 'Produk', 'Jumlah', 'Harga Satuan', 'Total Harga'])
        keranjang_df.to_csv('keranjang.csv', index=False)
    
    keranjang_df = pd.read_csv('keranjang.csv')
    
    keranjang_user = keranjang_df[(keranjang_df['Username'] == user) & (keranjang_df['Produk'] == nama_produk)]
    
    if not keranjang_user.empty:
        index = keranjang_user.index[0]
        keranjang_df.loc[index, 'Jumlah'] = int(keranjang_df.loc[index, 'Jumlah']) + jumlah_input
        keranjang_df.loc[index, 'Total Harga'] = int(keranjang_df.loc[index, 'Jumlah']) * harga_satuan
    else:
        keranjang_baru = pd.DataFrame({
            'Username': [user],
            'Produk': [nama_produk],
            'Jumlah': [jumlah_input],
            'Harga Satuan': [harga_satuan],
            'Total Harga': [total_harga]
        })
        keranjang_df = pd.concat([keranjang_df, keranjang_baru], ignore_index=True)
    
    keranjang_df.to_csv('keranjang.csv', index=False)


def tampilkan_pilihan_akhir(user):
    os.system('cls')
    print(60*"=")
    print("RINGKASAN BELANJA".center(60))
    print(60*"=")
    
    keranjang_df = pd.read_csv('keranjang.csv')
    keranjang_user = keranjang_df[keranjang_df['Username'] == user]
    
    for i in range(len(keranjang_user)):
        produk = keranjang_user.iloc[i]['Produk']
        jumlah_input = int(keranjang_user.iloc[i]['Jumlah'])
        harga_satuan = int(keranjang_user.iloc[i]['Harga Satuan'])
        total_harga = int(keranjang_user.iloc[i]['Total Harga'])

        print(f"{produk} {jumlah_input} kg x Rp {harga_satuan:,} = Rp {total_harga:,}")
        total_belanja = keranjang_user['Total Harga'].sum()

    
    print(60*"-")
    print(f"TOTAL: Rp {total_belanja:,}")
    print(60*"=")
    
    print("\nPilihan:")
    print("1. Bayar Sekarang")
    print("2. Simpan untuk Nanti")
    print("3. Tambah Produk Lagi")
    print("4. Hapus Keranjang")
    print("0. Batal")
    
    while True:
        pilihan = input("\nMasukkan pilihan: ").strip()
        
        if pilihan == "1":
            bayar_produk(user)
            return True
        
        elif pilihan == "2":
            os.system('cls')
            print("\n✓ Keranjang tersimpan! Anda bisa checkout nanti di menu Keranjang.")
            input("Enter Untuk Lanjut")
            return True
        
        elif pilihan == "3":
            return False
        
        elif pilihan == "4":
            konfirmasi = input("Yakin ingin menghapus semua keranjang? [Y/N]: ").upper()
            if konfirmasi == 'Y':
                keranjang_df = pd.read_csv('keranjang.csv')
                keranjang_df = keranjang_df[keranjang_df['Username'] != user]
                keranjang_df.to_csv('keranjang.csv', index=False)
                os.system('cls')
                print("\n✓ Keranjang dihapus!")
                input("Enter Untuk Lanjut")
                return True
        
        elif pilihan == "0":
            konfirmasi = input("Keranjang akan tetap tersimpan. Lanjutkan? [Y] [N]: ").upper()
            if konfirmasi == 'Y':
                os.system('cls')
                print("\n✓ Keranjang tersimpan!")
                input("Enter Untuk Lanjut")
                return True
            else:
                continue
        else:
            os.system('cls')
            print('Maaf, Mohon inputkan nomor yang benar.')
            input("Enter Untuk Lanjut")


def bayar_produk(user):
    os.system('cls')
    print("=" * 60)
    print("CHECKOUT".center(60))
    print("=" * 60)
    
    keranjang_df = pd.read_csv('keranjang.csv')
    user_keranjang = keranjang_df[keranjang_df['Username'] == user]
    
    if len(user_keranjang) == 0:
        os.system('cls')
        print("\nKeranjang Anda kosong!")
        input("Enter Untuk Lanjut")
        return
    
    print("\nRingkasan Belanja:")
    for i in user_keranjang.index:
        produk = user_keranjang.loc[i, 'Produk']
        jumlah = user_keranjang.loc[i, 'Jumlah']
        harga_satuan = user_keranjang.loc[i, 'Harga Satuan']
        total_harga = user_keranjang.loc[i, 'Total Harga']

        print(f"{i+1}. {produk} - {jumlah} kg x Rp {harga_satuan:,} = Rp {total_harga:,}")
    
    total_belanja = sum(user_keranjang['Total Harga'])
    print("-" * 60)
    print(f"TOTAL BELANJA: Rp {total_belanja:,}")
    print("=" * 60)
    
    produk_df = pd.read_csv('Data Produk.csv')

    for i in user_keranjang.index:
        nama_produk = user_keranjang.loc[i, 'Produk']
        jumlah_beli = user_keranjang.loc[i, 'Jumlah']

        data_produk = produk_df[produk_df['Nama Produk'] == nama_produk]

        if len(data_produk) == 0:
            os.system('cls')
            print(f"\nProduk '{nama_produk}' tidak ditemukan!")
            input("Enter Untuk Lanjut")
            return
        
        stok = data_produk.iloc[0]['Jumlah /kg']
        if stok < jumlah_beli:
            os.system('cls')
            print(f"\nStok '{nama_produk}' tidak cukup!")
            print(f"Tersedia: {stok} kg, Dibutuhkan: {jumlah_beli} kg")
            input("Enter Untuk Lanjut")
            return
    
    if input("\nLanjutkan pembayaran? (y/n): ").lower() != 'y':
        os.system('cls')
        print("Pembayaran dibatalkan!")
        input("Enter Untuk Lanjut")
        return
    
    while True:
        try:
            bayar = int(input(f"\nMasukkan pembayaran: Rp "))
            if bayar >= total_belanja:
                kembalian = bayar - total_belanja
                break
            print(f"Kurang Rp {total_belanja - bayar:,}")
        except ValueError:
            os.system('cls')
            print("Masukkan angka yang valid!")
            input("Enter Untuk Lanjut")
    
    for i in user_keranjang.index:
        nama_produk = user_keranjang.loc[i, 'Produk']
        jumlah_beli = user_keranjang.loc[i, 'Jumlah']

        idx = produk_df[produk_df['Nama Produk'] == nama_produk].index[0]
        produk_df.loc[idx, 'Jumlah /kg'] -= jumlah_beli
    
    produk_df.to_csv('Data Produk.csv', index=False)
    
    cetak_struk_dari_csv(user, user_keranjang, total_belanja, bayar, kembalian)
    
    for i in user_keranjang.index:
        simpan_riwayat_transaksi(
            user,
            user_keranjang.loc[i, 'Produk'],
            user_keranjang.loc[i, 'Jumlah'],
            user_keranjang.loc[i, 'Harga Satuan'],
            user_keranjang.loc[i, 'Total Harga']
        )
    
    keranjang_df[keranjang_df['Username'] != user].to_csv('keranjang.csv', index=False)
    print("\n✓ Pembayaran berhasil!")
    while True:
        input("\nEnter Untuk untuk kembali ke menu utama.")
        menu_awal()
        break
    


def cetak_struk_dari_csv(user, keranjang_user, total_belanja, bayar, kembalian):
    os.system('cls')
    print(60*"=")
    print("STRUK PEMBELIAN".center(60))
    print(60*"=")
    print(f"Username       : {user}")
    print(f"Tanggal        : {datetime.now().strftime('%D-%M-%Y %H:%M:%S')}")
    print(60*"-")
    
    for i in range(len(keranjang_user)):
        produk = keranjang_user.iloc[i]['Produk']
        harga_satuan = int(keranjang_user.iloc[i]['Harga Satuan'])
        jumlah = int(keranjang_user.iloc[i]['Jumlah'])
        subtotal = int(keranjang_user.iloc[i]['Total Harga'])

        print(f"\n{i+1}. Produk       : {produk}")
        print(f"   Harga Satuan : Rp {harga_satuan:,} /kg")
        print(f"   Jumlah       : {jumlah} kg")
        print(f"   Subtotal     : Rp {subtotal:,}")
        
    print(60*"-")
    print(f"Total Harga    : Rp {total_belanja:,}")
    print(f"Pembayaran     : Rp {bayar:,}")
    print(f"Kembalian      : Rp {kembalian:,}")
    print(60*"=")
    print("TERIMA KASIH ATAS PEMBELIAN ANDA!".center(60))
    print(60*"=")


def simpan_riwayat_transaksi(user, nama_produk, jumlah, harga_satuan, total_harga):  
    if not os.path.exists('riwayat_transaksi.csv'):
        riwayat_df = pd.DataFrame(columns=['Username', 'Produk', 'Jumlah', 'Harga Satuan', 'Total Harga', 'Tanggal'])
        riwayat_df.to_csv('riwayat_transaksi.csv', index=False)
    
    riwayat_df = pd.read_csv('riwayat_transaksi.csv')
    riwayat_baru = pd.DataFrame({
        'Username': [user],
        'Produk': [nama_produk],
        'Jumlah': [jumlah],
        'Harga Satuan': [harga_satuan],
        'Total Harga': [total_harga],
        'Tanggal': [datetime.now().strftime('%D-%M-%Y %H:%M:%S')]
    })
    
    riwayat_df = pd.concat([riwayat_df, riwayat_baru], ignore_index=True)
    riwayat_df.to_csv('riwayat_transaksi.csv', index=False)


def keranjang(user):
    while True:
        os.system('cls')
        print(60*"=")
        tengah="KERANJANG BELANJA".center(60)
        print(tengah)
        print(60*"=")
        
        if not os.path.exists('keranjang.csv'):
            os.system('cls')
            print("\nKeranjang belanja Anda masih kosong!")
            input("Enter Untuk Lanjut")
            return
        
        keranjang_df = pd.read_csv('keranjang.csv')
        keranjang_user = keranjang_df[keranjang_df['Username'] == user]
        
        if keranjang_user.empty:
            os.system('cls')
            print("\nKeranjang belanja Anda masih kosong!")
            input("Enter Untuk Lanjut")
            return
        
        print("\nIsi Keranjang:")
        tampilkan_keranjang = keranjang_user[['Produk', 'Jumlah', 'Harga Satuan', 'Total Harga']].copy()
        tampilkan_keranjang.index = range(1, len(tampilkan_keranjang) + 1)
        tabel = tabulate(tampilkan_keranjang,
        headers="keys",
        tablefmt="grid",    
        showindex=False,
        stralign="center",   
        numalign="center"    
    )
        print("\n" + tabel + "\n")
        
        total_belanja = keranjang_user['Total Harga'].sum()
        print(60*"-")
        print(f"Total Belanja: Rp {int(total_belanja):,}")
        print(60*"=")
        
        print("\nPilihan:")
        print("1. Checkout / Bayar Semua")
        print("2. Tambah Item Baru")
        print("3. Ubah Jumlah Item")
        print("4. Hapus Item")
        print("5. Hapus Semua Keranjang")
        print("0. Kembali")
        
        pilihan = input("\nMasukkan pilihan: ").strip()
        
        if pilihan == '1':
            bayar_produk(user)
            break
        elif pilihan == '2':
            beli(user)
            break
        elif pilihan == '3':
            ubah_jumlah_keranjang(user)
        elif pilihan == '4':
            hapus_item_keranjang(user)
        elif pilihan == '5':
            hapus_semua_keranjang(user)
            break
        elif pilihan == '0':
            return
        else:
            os.system('cls')
            print('Maaf, Mohon inputkan nomor yang benar.')
            input("Enter Untuk Lanjut")

def tampilkan_keranjang_sementara(user):
    if not os.path.exists('keranjang.csv'):
        return
    
    keranjang_df = pd.read_csv('keranjang.csv')
    user_cart = keranjang_df[keranjang_df['Username'] == user]
    
    if not user_cart.empty:
        print("\n--- KERANJANG SEMENTARA ---")
        total_sementara = 0
        for idx, item in user_cart.iterrows():
            print(f"{item['Produk']} - {int(item['Jumlah'])} kg x Rp {int(item['Harga Satuan']):,} = Rp {int(item['Total Harga']):,}")
            total_sementara += int(item['Total Harga'])
        print(f"Total Sementara: Rp {total_sementara:,}")
        print(60*"-")
    
def ubah_jumlah_keranjang(user):
    os.system('cls')
    print(60*"=")
    print("UBAH JUMLAH ITEM".center(60))
    print(60*"=")
    
    keranjang_df = pd.read_csv('keranjang.csv')
    keranjang_user = keranjang_df[keranjang_df['Username'] == user]

    tampilkan_keranjang = keranjang_user[['Produk', 'Jumlah', 'Harga Satuan']].copy()
    tampilkan_keranjang.index = range(1, len(tampilkan_keranjang) + 1)
    tabel = tabulate(tampilkan_keranjang,
        headers="keys",
        tablefmt="grid",    
        stralign="center",   
        numalign="center"    
    )
    print("\n" + tabel + "\n")
    
    try:
        pilihan = int(input("\nPilih nomor item yang ingin diubah (0 untuk batal): "))
        if pilihan == 0:
            return
        
        if 1 <= pilihan <= len(keranjang_user):
            item_index = keranjang_user.iloc[pilihan - 1].name
            produk_name = keranjang_user.iloc[pilihan - 1]['Produk']
            harga_satuan = int(keranjang_user.iloc[pilihan - 1]['Harga Satuan'])
        
            produk_df = pd.read_csv('Data Produk.csv')
            baris_produk = produk_df[produk_df['Nama Produk'] == produk_name]
            
            if baris_produk.empty:
                print(f"\nProduk '{produk_name}' tidak ditemukan!")
                input("Tekan Enter untuk kembali...")
                return
            
            stok_tersedia = int(baris_produk.iloc[0]['Jumlah /kg'])
            print(f"\nStok tersedia: {stok_tersedia} kg")
            
            jumlah_baru = int(input("Masukkan jumlah baru (kg): "))
            
            if jumlah_baru <= 0:
                os.system('cls')
                print("Jumlah harus lebih dari 0!")
                input("Enter Untuk Lanjut")
                return
            elif jumlah_baru > stok_tersedia:
                os.system('cls')
                print(f"Stok tidak mencukupi! Stok tersedia: {stok_tersedia} kg")
                input("Enter Untuk Lanjut")
                return
            
            keranjang_df = pd.read_csv('keranjang.csv')
            keranjang_df.loc[item_index, 'Jumlah'] = jumlah_baru
            keranjang_df.loc[item_index, 'Total Harga'] = jumlah_baru * harga_satuan
            keranjang_df.to_csv('keranjang.csv', index=False)

            os.system('cls')       
            print("\n✓ Jumlah item berhasil diubah!")
            input("Enter Untuk Lanjut")
        else:
            os.system('cls')       
            print("Nomor item tidak valid!")
            input("Enter Untuk Lanjut")
    except ValueError:
        os.system('cls')       
        print("Input harus berupa angka!")
        input("Enter Untuk Lanjut")


def hapus_item_keranjang(user):
    os.system('cls')
    print(60*"=")
    print("HAPUS ITEM KERANJANG".center(60))
    print(60*"=")
    
    keranjang_df = pd.read_csv('keranjang.csv')
    keranjang_user = keranjang_df[keranjang_df['Username'] == user]
    

    tampilkan_keranjang = keranjang_user[['Produk', 'Jumlah', 'Total Harga']].copy()
    tampilkan_keranjang.index = range(1, len(tampilkan_keranjang) + 1)
    tabel = tabulate(tampilkan_keranjang,
        headers="keys",
        tablefmt="grid",    
        stralign="center",   
        numalign="center"    
    )
    print("\n" + tabel + "\n")
    
    try:
        pilihan = int(input("\nPilih nomor item yang ingin dihapus (0 untuk batal): "))
        if pilihan == 0:
            return
        
        if 1 <= pilihan <= len(keranjang_user):
            konfirmasi = input(f"Yakin ingin menghapus item ini? [Y] [N]: ").upper()
            if konfirmasi == 'Y':
                keranjang_df = pd.read_csv('keranjang.csv')
                idx_to_delete = keranjang_user.iloc[pilihan - 1].name
                keranjang_df = keranjang_df.drop(idx_to_delete)
                keranjang_df = keranjang_df.reset_index(drop=True)
                keranjang_df.to_csv('keranjang.csv', index=False)
                
                os.system('cls')
                print("\nItem berhasil dihapus!")
                input("Enter Untuk Lanjut")
        else:
            os.system('cls')
            print("Nomor item tidak valid!")
            input("Enter Untuk Lanjut")
    except ValueError:
        os.system('cls')
        print("Input harus berupa angka!")
        input("Enter Untuk Lanjut")


def hapus_semua_keranjang(user):
    konfirmasi = input("\nYakin ingin menghapus semua keranjang? [Y] [N]: ").upper().strip()
    if konfirmasi == 'Y':
        keranjang_df = pd.read_csv('keranjang.csv')
        keranjang_df = keranjang_df[keranjang_df['Username'] != user]
        keranjang_df.to_csv('keranjang.csv', index=False)
        
        os.system('cls')
        print("\n Semua keranjang berhasil dihapus!")
        input("Enter untuk kembali")

def header():
    header = """
  *  ✦   9€  · *  · ═══════════════════════════════════════════════════════  ·  *  ✦   9€  · *  ·

                        ███████╗ ██╗ ████████╗ ███████╗ ██╗  ██╗  ██████╗ 
                        ██╔════╝ ██║ ╚══██╔══╝ ██╔════╝ ██║ ██╔╝ ██╔═══██╗
                        ███████╗ ██║    ██║    █████╗   █████╔╝  ██║   ██║
                        ╚════██║ ██║    ██║    ██╔══╝   ██╔═██╗  ██║   ██║
                        ███████║ ██║    ██║    ███████╗ ██║  ██╗ ╚██████╔╝
                        ╚══════╝ ╚═╝    ╚═╝    ╚══════╝ ╚═╝  ╚═╝  ╚═════╝ 

  *  ✦   9€  · *  · ═══════════════════════════════════════════════════════  ·  *  ✦   9€  · *  ·

═══════════════════════════════════════════════════════════════════════════════════════════════════

                              Selamat Datang di aplikasi kami! ^-^
                          Untuk masuk silahkan pilih opsi dibawah ini"""
    print(header)

menu_awal()