class mobil:
    warna = 'merah'

mobil_1 = mobil()
mobil_1.warna = "Biru"
print(mobil_1.wa)


class Mobil:
    # Atribut kelas
    warna = "Merah"
mobil1 = Mobil()
print(mobil1.warna)
mobil2 = Mobil()
print(mobil2.warna)
# Mengubah atribut kelas
Mobil.warna = "Hitam"
print(mobil1.warna)
print(mobil2.warna)
# Class Constructor




class mobil:
    # atribut instance
    def __init__(self) -> None:
        self.warna = 'Merah'
mobil_1 = mobil()
mobil_2 = mobil()

print(mobil_1.warna)
print(mobil_2.warna)
# Mengubah atribut instance
mobil_1.warna = 'Hitam'
# Menampilkan kembali atribut warna
print(mobil_1.warna)
print(mobil_2.warna)





class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan
        
mobil_1 = Mobil('Merah', 'DicodingCar', 160)

print(mobil_1.warna)
print(mobil_1.merek)
print(mobil_1.kecepatan)




def my_decorator(func):
    def wraper():
        print("sebelum fungsi dieksekusi. ")
        func()
        print("setelah fungsi dieksekusi")
    return wraper
# Dekorasi fungsi dengan decorator
@my_decorator
def say_hello():
    print("Hello, Word!")
# Memanggil fungsi yang sudah didekorasi
say_hello()






class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan

    def tambah_kecepatan(self):
        self.kecepatan += 10

mobil_1 = Mobil("Merah", "DicodingCar", 160)
print("Sebelum ditambahkan: ")
print(mobil_1.kecepatan)

mobil_1.tambah_kecepatan()        # Memanggil metode tambah_kecepatan.

print("Setelah ditambahkan: ")
print(mobil_1.kecepatan)





class Mobil:
    def __init__(self, merek):
        self.merek = merek
    
    @staticmethod
    def intro_mobil():
        print("Ini adalah metode dari kelas Mobil")
        
Mobil.intro_mobil()
mobil_1 = Mobil("DicodingCar")
mobil_1.intro_mobil()



class mobil1:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan
        
    def tambah_kecepatan(self):
        self.kecepatan += 10

class MobilSport(mobil1):
    def turbo(self):
        self.kecepatan += 50
        
# kelas mobil dasar
mobil_1 = mobil1( "merah", "DicodingCar", 160)
print(mobil_1.kecepatan)

# Kelas mobil sport
Mobil_sport_1 = MobilSport("Hitam", "DicodingSportCar", 160)
print(Mobil_sport_1.kecepatan)
Mobil_sport_1.turbo()
print(Mobil_sport_1.kecepatan)






class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan
    def tambah_kecepatan(self): # tambah kecepatan
        self.kecepatan += 10
class MobilSport (Mobil):
    def turbo(self):
        self.kecepatan += 50
    def tambah_kecepatan(self): # tambah kecepatan
        self.kecepatan += 20
# kelas mobil sport
mobil_sport_1 = MobilSport("Hitam", "DicodingCar", 160)
print(mobil_sport_1.kecepatan)
mobil_sport_1.tambah_kecepatan() #memanggil metode baru tambah kecepatan
print(mobil_sport_1.kecepatan)