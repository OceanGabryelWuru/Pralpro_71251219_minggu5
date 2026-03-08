def cek_digit_belakang(a, b, c):
    digit_a = a % 10
    digit_b = b % 10
    digit_c = c % 10

    if digit_a == digit_b or digit_a == digit_c or digit_b == digit_c:
        return True
    else:
        return False

print("Program Cek Digit Terakhir")
print("-" * 30)
#melakukan pengecekan dengan kode program di bawah
try:
    bilangan1 = int(input("Masukkan bilangan pertama: "))
    bilangan2 = int(input("Masukkan bilangan kedua: "))
    bilangan3 = int(input("Masukkan bilangan ketiga: "))
    
    hasil = cek_digit_belakang(bilangan1, bilangan2, bilangan3)
    print(f"Output = {hasil}")
    
except ValueError:
    print("Error: Harap masukkan bilangan bulat yang valid!")    
