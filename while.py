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

for i in range (1,3):
    for j in range (1,3):
        print(i,j)


for i in range (2):
    print("perulangan luar :", i)
    for j in range (10):
        print("perulangan dalam :", j)
        if j == 1:
            break



for huruf in 'Dico ding':
    if huruf == '':
        break
    print(' huruf saat ini : {}', format (huruf))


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
        print("angka tidak ditemukan: ")



count = 0
while count < 3:
    print("dicoding indonesia")
    count += 1
else:
    print("Blok else dieksekusi karena kondisi pada while salah (3<3 == False).")


x = 10

if x > 5:
    pass
else:
    print("Nilai x tidak memenuhi kondisi")