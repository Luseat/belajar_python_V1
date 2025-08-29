name = "Hanifudin Robbani"
print("Hello, nama saya {}".format(name))

variable_list = [1, "NNGODING", True, 1.0]
variable_list[0] = 'Indonesia'
print(variable_list[0])


print(x[-3])
x = ["laptop", "monitor", "mouse", "mousepad", "keyboard", "webcam", "microphone"]

print(x[0:5:2])
print(x[1:])
print(x[:5])

variable_tuple = (1, "Dicoding", 1+3j)

print(type(variable_tuple))

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

union = set1.union(set2)
print("Union:", union)

intersection = set1.intersection(set2)
print("Intersection:", intersection)

variableKeyValue = {'name': 'Perseus Evans', 'age': 20, 'isMarried': False}
variableKeyValue ['Umur'] = 21
variableKeyValue ['job'] = "Web Developer"
variableKeyValue ['name'] = "Hanifudin Robbani"


del variableKeyValue ['age']
print(variableKeyValue)

print(set([1,2,3]))
print(tuple({5,6,7}))
print('hello')

print(dict([[1,2],[3,4]]))

data_diri = {
    'firstName': 'Hanifudin',   
    'lastName': 'Robbani',      
    'age': 21,                  
    'isMarried': False          
}

print(data_diri)

kata = 'dicoding'
kata = kata.upper(d)

print(kata)

kata = 'CodeCodeDicodingCodeCode'
kata_baru = kata.replace("Dicoding", "")
print(kata_baru)

print('Dicoding Indonesia'.startswith('Dicoding'))
print("  ".join(['aku', 'sange', 'nih']))

print('hello'.join(['Dicoding','Indonesia','!']))
print('Hello Dicoding indonesia'.split())
print('''hallo,
      saye upin,
      dan ini adik saye ipin,
      halo semuanya, 
      hmnn betul betul betul'''.split('\n'))

string = 'Ayo Belajar Coding di Dicoding'
print(string.replace('Belajar', 'Bermain'))

string = 'Dicoding'
print(string.isupper())
string = 'dicoding'
print(string.islower())
kata = 'dicoding'
print(kata.isalpha())
print('380000'.isdecimal())
print("       ".isspace())
print('Hello Motherfucker'.istitle())

teks = "Coding"
tambah_number = teks.zfill(4)
print(tambah_number)

print('Dicoding'.rjust(20,'$'))
print('Dicoding'.ljust(20,'$'))
print('Dicoding'.center(30, '-'))

stl =  'Halo!\nKapan terakhir kali kita bertemu?\nKita bertemu hari Jum\'at yang lalu.'
print(stl)

print(r'Dicoding\tIndonesia')

contoh_list = [1,3,3,5,5,5,7,7,9]
print(contoh_list)
print(len(contoh_list))

contoh_list =set([1,2,3,4,5,6,7,8,9],)
print(contoh_list)
print(len(contoh_list))

contoh_set ={(1,2),(3,4)}

for item in contoh_set:
    print(contoh_set)

element_pertama = next(iter(contoh_set))
print(element_pertama)


contoh_list = "Belajar Python di Dicoding"
print(contoh_list)
print(len(contoh_list))

angka =[13, 7, 24, 5, 96, 84, 71, 11, 38]
print(min(angka))
print(max(angka))

genap = [2, 4, 4, 6, 6, 6, 8, 10, 10]
print(genap.count(6,10))

string = "belajar python di dicoding sangat menyenangkan"
substring = "a"
print(string.count(substring))

kalimat = "belajar python di Dicoding sangat menyenangkan"
print('Dicoding' in kalimat)
print('tidak' in kalimat)
print('Dicoding' not in kalimat)
print('tidak' not in kalimat)

data = ['shirt', 'L', 'White']

apparel = data[0]
color = data[1]
size = data[2]
print(data)
print(apparel)
print(color)
print(size)

kendaraan = ['motor', 'mobil', 'helikopter', 'pesawat']
kendaraan.sort(reverse=True) #sort()
print(kendaraan)

def hitung(x):
    if x <=0:
        return 0
    return x + hitung(x - 2)
print(hitung(5))

urutan = ['Dicoding','Belajar','Menyenagkan','Indonesia','Sangat']
urutan.sort()
print(urutan)

var_list = [792564, 465231, 203748, 981037, 857219, 314092, 608345, 123907, 736890, 985026, 
179430, 450218, 680934, 543187, 978260, 283045, 617902, 405826, 820913, 731095, 
592403, 109237, 874956, 605132, 214978, 674519, 391047, 825160, 509317, 768490, 
950283, 307491, 487610, 532198, 605132, 160984, 609873, 245016, 879043, 734126, 
351809, 670594, 920873, 605132, 596410, 135890, 804512, 683420, 290753, 931560, 
175430, 950672, 378490, 284105, 746098, 503624, 605132, 167432, 974810, 519463, 
407835, 740326, 281709, 630921, 953284, 605132, 429731, 183607, 369012, 541380, 
605132, 217605, 496803, 827309, 153607, 605132, 720459, 381904, 594031, 810235, 
673925, 492157, 835096, 260481, 956024, 540329, 806295, 320158, 751903, 980465, 
235780, 857943, 605132, 125094, 620493, 913250
]

panjang = len(var_list)
maksimal = max(var_list)
minimal = min(var_list)
banyak = var_list.count(605132)

print("Panjang: ", panjang)
print("Maksimal: ",maksimal)
print("Minimal: ", minimal)
print("Banyak: ", banyak)

x = { 'name': 'Coding', 'age': 20, 'isMarried': False }
x ['name'] = "Dicoding"
print(x)

print(dict([['name','Dicoding'],['age',17]]))

x = 10
y = 2
result = x - y
print(result)

angka = [2, 4, 6, 8]
huruf = ['P', 'Y', 'T', 'H', 'O', 'N']
gabung = angka + huruf

print(gabung)


huruf = ['P', 'Y', 'T', 'H', 'O', 'N']
replikasi = huruf * 2

print(replikasi)


a = True
a = not a
print(a)

b = 6
b -= 1
print(b)

c = 6
c +=1
print(c)

d = 10
print(d)


print(2+2)
print(3<10)
print(True or False)

x = 11
y = 5
result = x ** y , x // y , x % y
print(result)


x = "Dicoding"
y = "Indonesia"
print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

print(True and True)
print(True and False)
print(False and True)
print(False and False)

print(True or True)
print(True or False)
print(False or True)
print(False or False)

print(not True)
print(not False)

dico = 750000

if(dico > 500000):
    harga_diskon = dico * 10 / 100
    total_harga = dico - harga_diskon 
else:
    total_harga = dico

print(total_harga)

x = 1960 
y = 901 
print(x % y) 


print("Selamat datang dalam program Python!\n")
print("Silakan masukkan data diri Anda.")
nama = input("Masukkan nama Anda: ")
tahun_lahir = input("Masukkan tahun lahir Anda: ")
umur = 2025 - int(tahun_lahir)

print(f"Selamat datang {nama} dalam program Python, per 2025 umur Anda adalah {umur} tahun.\n")
print("Terima kasih telah menggunakan program Python!")

a = 9
b = 6

# result = a + b
print(a**2)
print(b//3)
print(b//3)
print(a**2)



for i in range(10):
    print(i)

x = 1
y  = 2

temp = x
x = y
y = temp
print("Setelah pertukaran: ")
print("x = ", x)
print("y = ", y)


x = 1
y = 2

x, y = y, x    # One-liner
print('Setelah pertukaran: ')
print('x =', x)
print('y =', y)

for i in range(10):
    print(i)



x = 1
y = 2
x, y = y, x
print(x, y)


Ketersediaan = input("Belanja Ibu: ")
if Ketersediaan == "Daging Ayam":
    print("Ibu Memasak Daging Dirumah")
else:
    print("Ibu Akan Memasak Tempe")

score = input("masukan nilai: ")
score = 100

if score == 100:
    print("sempurna")


x = input("hello: ")
if x == "hanif":
    print("True")
else:
    print("False")



tinggi_badan = 120

if tinggi_badan >= 160:
    print("anda boleh masuk rollcoster")
else:
    print("anda tidak boleh rollcoster")



nilai = 65

if nilai >= 80:
    print("Nilai nada dapat A")
    print("Pertahankan")
elif nilai >= 70:
    print("Anda dapat nilai B")
    print("Bagus")
elif nilai >= 60:
    print("Anda dapat nilai C")
    print("Tingkatkan")
else:
    print("waduh nilai anda jeblok")


nilai = 81
perilaku = 'tidak baik'

if nilai >= 80 and perilaku == 'baik':
    print("Selamat! Anda mendapat nilai A dan telah berkelakuan baik")
    print("pertahankan!")
elif nilai >= 80 and perilaku != 'baik':
    print("Selamat! Anda mendapat nilai A dan telah berkelakuan kurang baik")
    print("perbaiki lagi ya")
else:
    print("Yuk belajar lebih giat lagi!")



lulus = False
print("selamat") if lulus == True else print("perbaiki")

lulus = False
if lulus:
    print("selamat")
else:
    print("perbaiki")



lulus = True
kelulusan = ("Anda belum lulus.", "selamat, Anda  lulus.")[lulus]
print(kelulusan)

var_list=[1,2,3,4,5,6,7,8,9,10]
for i in var_list:
    print(i)

for i in range (70):
    print(i)
for i in range (1,10,2):
    print(i)


counter = 1
while counter <= 5:
    print(counter)
    counter += 1 #increment

for i in range (1, 3):
    for j in range (1, 3):
        print(i, j)


for i in range (2):
    print("perulangan luar :", i)
    for j in range (10):
        print("perulangan dalam :", j)
        if j == 1:
            break


for huruf in 'Dico ding':
    if huruf == ' ':
        break
    print(' huruf saat ini : {}', format (huruf))



for huruf in 'Dico ding':
    if huruf == ' ':
        continue
    print(' huruf saat ini : {}', format (huruf))


numbers = [1,2,3,4,5]
for num in numbers:
    if num == 6: # angka 6 harus ditemukan di dalam array
        print("angka ditemukan! break! ")
        break
    else:

count = 0
while count < 3:
    print("dicoding indonesia")
    count += 1
else:
    print("Blok else dieksekusi karena kondisi pada while salah (3<3 == False).")



n = 10
while n > 0:
    n = n - 1
    if n == 7:
        break
    print(n)
else:
    print("loop selesai")


x = 10

if x > 5:
    pass
else:
    print("Nilai x tidak memenuhi kondisi")



angka = [1,2,3,4]
pangkat = []
for n in angka:
    pangkat.append(n**2)
    print(pangkat)



angka = [1,2,3,4]
pangkat = [n**2 for n in angka]
print(pangkat)

evenNumber = []

for i in range (501):
    if i % 1 == 0:
        evenNumber.append(i)
print(evenNumber)

while
i = 1
while i < 3:
    print("dicoding")
    i+=1






z = 0       # try-except
try:
    print(1/z)
except ZeroDivisionError:
    print("anda tidak bisa membagi angka dengan nol")



var_dict = {"rata-rata" : "1.0"}
try:
    print(f"rata-rata adalah {var_dict['rata-rata']}")
except KeyError:
    print("key tidak ditemukan!")
except TypeError:
    print("Anda tidak bisa membagi nilai dengan tipe data string")
else:
    print("Kode ini dieksekusi jika tidak ada exception.")
finally:
    print("Kode ini dieksekusi terlepas dari ada atau tidaknya exception.")



var = -1
if var < 0:
    raise ValueError("Bilangan negatif tidak diperbolehkan")
else:
    for i in range(var):
        print(i+1)


import array
x = array.array("i", [1,2,3,4,5])
print(x)
print(type(x))


siswa = [90, 100, 50, 80, 85, 45, 80, 75, 50, 60]
print(siswa)
print(siswa[0])


dekalrasi array
var_list = [1,2,3]
for element in var_list:
    print(id(element))


Mendefinisikan Nilai Default
varr_arr = [0 for i in range(10)]
print(varr_arr)


var_arr = [0 for i in range(10)]
for i in range(10):
    var_arr[i] = i 
print(var_arr)


Mengakses Element Array
var_arr = [9,8,7,6,5,4,3,2,1,0]
print(var_arr[0])



Pemrosesan Sekuensial pada Array 
var_arr = [1,2,3,4,5]

for i in range(len(var_arr)):
    current_element = var_arr[i]
    next_index = i+1

    if next_index < len(var_arr):
        next_element = var_arr[next_index]
    else:
        next_element = None

    print(f"current_elemnt: {current_element}, next_element: {next_element}")



mencari nilai terbesar dalam array
varr_arr=[1,7,2,89,3]
left_pointer = varr_arr[0]

for i in range (1, len(varr_arr)):
    right_pointer = varr_arr[i]
    if right_pointer > left_pointer:
        left_pointer = right_pointer

print(left_pointer)




matriks
matriks = [[1,2,3],
           [4,5,6],
           [7,8,9]]
print(matriks)



Matriks
import numpy
matriks = numpy.array([[1,2,3], [4,5,6],[7,8,9]])
print(matriks) 


Matriks Python & Matriks NumPy
import numpy
import sys

var_list = [[1,2,3], [4,5,6,], [7,8,9]]
var_arr= numpy.array([[1,2,3], [4,5,6],[7,8,9]])
print("Ukuran keseluruhan element list dalam bytes = ",sys.getsizeof(var_list)*len(var_list))
print("Ukuran NumPy dalam bytes = ", var_arr.size*var_arr.itemsize)



Deklarasi matriks dengan nilai defaulth
matriks = [[0 for j in range (4)] for i in range (3)]
print(matriks)



Akses Elemen Matriks 
var_mat = [{1,2,3,4,5},
           [6,7,8,9,10],
           [11,12,13,14,15],
           [16,17,18,19,20],
           [21,22,23,24,25]]
print(var_mat[2][1])




Membuat Matriks 2x2
var_mat = [[5, 0],
           [1, -2]]
def_mat = [[0 for j in range(2)] for i in range(2)]

for i in range(len(var_mat)):
    for j in range(len(var_mat[0])):
        def_mat[i][j] = var_mat[i][j]*2
print(def_mat)



Membuat matriks 2x2 menggunakan library NumPy
import numpy as np
var_mat = np.array([[5,0],
                    [1,-2]])
result = var_mat * 2
print(result)




Subprogam Rumus Luas Persegi Panjang
Luas Pertama
panjang =int(input("panjang : "))
lebar = int(input("lebar : "))
luas_persegi_panjang = panjang * lebar
print(luas_persegi_panjang)
Luas kedua
panjang = 4
lebar = 15

luas_persegi_panjang = panjang * lebar
print(luas_persegi_panjang)


Subprogam Rumus Luas Persegi Panjang menggunakan fungsi
def mencari_luas_persegi_panjang(panjang, lebar):
    luas_persegi_panjang = panjang * lebar 
    return luas_persegi_panjang
luas_persegi_panjang_pertama = mencari_luas_persegi_panjang(5,10)
print(luas_persegi_panjang_pertama)
luas_persegi_panjang_kedua = mencari_luas_persegi_panjang(10,20)
print(luas_persegi_panjang_kedua)




Positional-or-Keyword
def greeting(nama, pesan):
    return "Halo, " + nama + "! " + pesan
print(greeting("Hanifudin", "Selamat pagi"))



Var-Positional (Variadic Positional Parameter)
def hitung_total(*args):
    print(type(args))
    total = sum(args)
    return total
print(hitung_total(1,2,3))



Object Orientied Pemograman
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



class Mobil:
    def __init__(self, merek):
        self.merek = merek
    @classmethod
    def intro_mobil(*args):
        print(args)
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






class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan
    def tambah_kecepatan(self):
        self.kecepatan += 10
class MobilSport(Mobil):
    def turbo(self):
        self.kecepatan += 50
    def tambah_kecepatan(self):
        super().tambah_kecepatan()
        print("Kecepatan Anda meningkat! Hati-Hati!")
# Kelas Mobil Sport
mobil_sport_1 = MobilSport("Hitam", "DicodingSportCar", 160)
mobil_sport_1.tambah_kecepatan()     # Memanggil metode baru tambah kecepatan()
print(mobil_sport_1.kecepatan)




# Kusi Object-Oriented Progamming (OOP)
class Animal:
    def __init__(self,name, age, species):
        """

        Class Animal
        :param name: string, nama hewan
        :param age: int, umur hewan
        :param species: string, spesies hewan
        """
        self.name = name
        self.age = age
        self.species = species
class Cat(Animal):
    def deskripsi( self):
        """
        Method mendapatkan deskripsi kucing
        :return: string deskripsi kucing
        """
        return f"{self.name} adalah kucing berjenis {self.species} yang sudah berumur {self.age} tahun"
    def suara(self):
        """
        Mendapatkan suara kucing
        :return: string "meow!"
        """
        return "meow!"
myCat = Cat(name = "Neko", age=3, species="Persian")



