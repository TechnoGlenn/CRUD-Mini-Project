from . import Operasi

DB = "data.txt"
TEMPLATE= {
    "pk":"XXXXXX",
    "date_add":"yyyy-mm-dd",
    "penulis":255*' ',
    "judul":255*' ',
    "tahun":"yyyy"
}

def init_console():
    try:
        with open(DB,"r") as file:
            print("Database ditemukan")
    except:
        print("Membuat database baru, silahkan masukkan informasi!")
        Operasi.create_first_data()
