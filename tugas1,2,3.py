#tugas1
def cek_angka(a, b, c):
    
    if a != b and a != c and b != c:
        if (a + b == c) or (a + c == b) or (b + c == a):
            return True
        else:
            return False

#tugas2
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

#tugas3
c_to_f = lambda c: (9/5) * c + 32
c_to_r = lambda c: 0.8 * c

# Eksekusi Test-Case
hasil_1 = c_to_f(100)
hasil_2 = c_to_r(80)
hasil_3 = c_to_f(0)

# Menampilkan Hasil
print(f"• Input C = 100. Output F = {hasil_1}")
print(f"• Input C = 80.  Output R = {hasil_2}")
print(f"• Input C = 0.   Output F = {hasil_3}")
    