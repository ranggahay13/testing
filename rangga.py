import random

# Program Tebak Angka
print("Selamat datang di Game Tebak Angka!")
print("Saya sudah memilih angka antara 1 sampai 10.")

# komputer pilih angka random
angka_rahasia = random.randint(1, 10)

# pengguna diberi kesempatan 3x
for kesempatan in range(3):
    tebakan = int(input("Masukkan tebakanmu: "))

    if tebakan == angka_rahasia:
        print("🎉 Selamat! Tebakanmu benar.")
        break
    elif tebakan < angka_rahasia:
        print("Tebakanmu terlalu kecil.")
    else:
        print("Tebakanmu terlalu besar.")

# kalau salah terus
else:
    print(f"😢 Sayang sekali, angka yang benar adalah {angka_rahasia}.")
