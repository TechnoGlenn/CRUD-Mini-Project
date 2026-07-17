from . import Database
from .Util import random_string
import time

def create(tahun, judul, penulis):
        data = Database.TEMPLATE.copy()

        data["pk"] = random_string(6)
        data["date_add"] = time.strftime("%Y-%m-%d %H-%M-%S-%z", time.gmtime())
        data["penulis"] = penulis + Database.TEMPLATE["penulis"][len(penulis):]
        data["judul"] = judul + Database.TEMPLATE["judul"][len(judul):]
        data["tahun"] = str(tahun)

        data_str = f'{data["pk"]},{data["date_add"]},{data["penulis"]},{data["judul"]},{data["tahun"]}\n'
        
        try:
                with open(Database.DB,'a',encoding='utf-8') as file:
                        file.write(data_str)
        except:
                print("Gadak gadak")

def create_first_data():
        penulis = input("Penulis= ")
        judul = input("Judul= ")
        while True:
                try:
                        tahun = int(input("Tahun\t= "))
                        if len(str(tahun)) <= 4:
                                break
                        else:
                                print("Silahkan masukkan tahun yang valid!")
                except:
                        print("Tahun harus angka, silahkan masukkan angka(yyyy)")

        data = Database.TEMPLATE.copy()

        data["pk"] = random_string(6)
        data["date_add"] = time.strftime("%Y-%m-%d %H-%M-%S-%z", time.gmtime())
        data["penulis"] = penulis + Database.TEMPLATE["penulis"][len(penulis):]
        data["judul"] = judul + Database.TEMPLATE["judul"][len(judul):]
        data["tahun"] = str(tahun)

        data_str = f'{data["pk"]},{data["date_add"]},{data["penulis"]},{data["judul"]},{data["tahun"]}\n'
        print(data_str)
        try:
                with open(Database.DB,'w',encoding='utf-8') as file:
                        file.write(data_str)
        except:
                print("Gadak gadak")

def read(**kwargs):
        try:
                with open(Database.DB,'r') as file:
                        content = file.readlines()
                        if "index" in kwargs:
                                index_buku = content[kwargs["index"]-1]
                                return index_buku
                        else:
                                return content
                        
        except:
                print("No No NO")
                return False

