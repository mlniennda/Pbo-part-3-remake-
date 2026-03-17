print("--- Program Penjumlahan Dua Angka ---")

input_a = input("Masukkan angka pertama: ")
input_b = input("Masukkan angka kedua: ")

try:
    angka1 = int(input_a)
    angka2 = int(input_b)
    
    hasil = angka1 + angka2
    print(f"Hasil penjumlahan {angka1} + {angka2} adalah: {hasil}")

except ValueError:
    print("Note: harus masukkan angka!.")