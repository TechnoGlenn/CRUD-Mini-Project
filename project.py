import os
import CRUD as CRUD

if __name__ == "__main__":
    sistem_operasi = os.name
    match sistem_operasi:
        case "posix": os.system("clear")
        case "nt": os.system("cls")

    print("SELAMAT DATANG DI PROGRAM")
    print("DATABASE PERPUSTAKAAN")
    print("="*40)

    #cek database
    CRUD.init_console()

    print(f"1. Read Data")
    print(f"2. Create Data")
    print(f"3. Update Data")
    print(f"4. Delete Data\n")


while True:
    match sistem_operasi:
        case "posix": os.system("clear")
        case "nt": os.system("cls")

    print("SELAMAT DATANG DI PROGRAM")
    print("DATABASE PERPUSTAKAAN")
    print("="*40)

    print(f"1. Read Data")
    print(f"2. Create Data")
    print(f"3. Update Data")
    print(f"4. Delete Data\n")

    user_option = input("Masukkan Metode= ")

    match user_option:
        case "1": CRUD.read_console()
        case "2": CRUD.create_console()
        case "3": CRUD.update_console()
        case "4": print("Delete")
        case _:print("PILIH METODE 1-4!")
    
    isDone = input("apakah selesai? y/n= ")

    if isDone == "y" or isDone == "Y":
        break

print("Program selesai.")



