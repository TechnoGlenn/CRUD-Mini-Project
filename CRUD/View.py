from . import Operasi

def update_console():
    while True:
        read_console()
        no_buku = int(input("Pilih nomor buku yang akan di update!\n==> "))
        data_buku = Operasi.read(index=no_buku)

        if data_buku:
            data_break = data_buku.split(",")
            data_strip = data_buku.strip().split(",")
        pk = data_break[0]
        date_add = data_break[1]
        penulis = data_break[2]
        judul = data_break[3]
        tahun = data_strip[4]
        
        while True:
            if data_buku:
                print("\n"+"="*50)
                print(f"""Silahkan pilih data yang akan diubah:
1. Judul\t= {judul}
2. Penulis\t= {penulis}
3. Tahun\t= {tahun}""")
                print("="*50)
                
                pilihan = input("Pilih Opsi 1-3= ")

                match pilihan:
                    case "1": opsi = input("Masukkan Judul=")
                    case "2": opsi = input("Masukkan Penulis=")
                    case "3": opsi = input("Masukkan Tahun=")

            else:
                print("Data tiak valid, masukkan angka yang valid woi!")

def create_console():
    print("\n\n"+"="*100)
    print("Silahkan tambah buku\n")
    penulis = input("Penulis\t= ")
    judul = input("Judul\t=")
    while True:
        try:
            tahun = int(input("Tahun\t= "))
            if len(str(tahun)) <= 4:
                break
            else:
                print("Silahkan masukkan tahun yang valid!")
        except:
            print("Tahun harus angka, silahkan masukkan angka(yyyy)")
    
    Operasi.create(tahun, judul, penulis)
    print("berikut data baru anda")
    read_console()

def read_console():
    data_file = Operasi.read()
    
    index = "No"
    judul = "Judul"
    penulis = "Penulis"
    tahun = "Tahun"

    #header
    print("\n"+"="*100)
    print(f"{index:4} | {judul:40} | {penulis:40} | {tahun:5}")
    print("-"*100)

    #data
    for index,data in enumerate(data_file):
        data_break = data.split(",")
        pk = data_break[0]
        date_add = data_break[1]
        penulis = data_break[2]
        judul = data_break[3]
        tahun = data_break[4]
        print(f"{index+1:4} | {judul:.40} | {penulis:.40} | {tahun:4}", end="")

    #footer
    print("\n"+"="*100)
