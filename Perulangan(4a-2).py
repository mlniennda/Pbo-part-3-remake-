print("\n--- Buku Tamu ---")
while True:
    nama_tamu = input("Masukkan nama (atau 'keluar' untuk berhenti): ")
    if nama_tamu.lower() == 'keluar':
        break
    with open('guest_book.txt', 'a') as f:
        f.write(f"{nama_tamu}\n")
    print(f"Halo {nama_tamu}, nama Anda sudah dicatat!")