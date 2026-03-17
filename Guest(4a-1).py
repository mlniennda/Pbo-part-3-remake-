nama_tamu = input("Masukkan nama Anda: ")

with open("guest.txt", "w") as file:
    file.write(nama_tamu)

print(f"Nama '{nama_tamu}' telah berhasil disimpan!")