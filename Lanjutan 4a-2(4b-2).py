filename = 'guest_book.txt'

print("--- Program Pencatatan Angka ke Buku Tamu ---")
print("(Ketik 'q' untuk keluar)")

while True:
    respon = input("\nMasukkan angka favorit Anda untuk dicatat: ")
    
    if respon.lower() == 'q':
        break
        
    try:
        angka = int(respon)
        with open(filename, 'a') as file:
            file.write(f"{angka}\n")
        print(f"Angka {angka} berhasil disimpan ke {filename}!")
        
    except ValueError:
        # Kalau gagal (user input teks selain 'q'), tangkap errornya di sini
        print("Tolong masukkan angka yang valid.")