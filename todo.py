# To-Do List Sederhana di Python

tasks = []

def show_menu():
    print("\n=== Aplikasi To-Do List ===")
    print("1. Lihat daftar tugas")
    print("2. Tambah tugas")
    print("3. Hapus tugas")
    print("4. Keluar")

def show_tasks():
    if not tasks:
        print("Belum ada tugas.")
    else:
        print("\nDaftar Tugas:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    task = input("Masukkan tugas baru: ")
    tasks.append(task)
    print(f"Tugas '{task}' berhasil ditambahkan!")

def delete_task():
    show_tasks()
    try:
        index = int(input("Masukkan nomor tugas yang ingin dihapus: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Tugas '{removed}' berhasil dihapus!")
        else:
            print("Nomor tugas tidak valid.")
    except ValueError:
        print("Masukkan angka yang benar.")

while True:
    show_menu()
    choice = input("Pilih menu (1-4): ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Keluar dari aplikasi. Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid, coba lagi.")
