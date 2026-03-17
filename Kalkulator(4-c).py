angka1 = float(input("Masukkan angka pertama: "))
operator = input("Pilih operaor (+, -, *, /): ")
angka2 = float(input("Masukkan angka kedua: "))

if operator == '+' :
    hasil = angka1 + angka2
elif operator == '-' : 
    hasil = angka1 - angka2
elif operator == '*' :
    hasil = angka1 * angka2
elif operator == '/' :
    if angka2 != 0:
        hasil = angka1 / angka2
    else:
        hasil = "Operator tidak di kenali."

print("Hasil:", hasil)