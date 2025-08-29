# import array
# x = array.array("i", [1,2,3,4,5])
# print(x)
# print(type(x))


# siswa = [90, 100, 50, 80, 85, 45, 80, 75, 50, 60]

# print(siswa)
# print(siswa[0])


# dekalrasi array
# var_list = [1,2,3]
# for element in var_list:
#     print(id(element))


# Mendefinisikan Nilai Default
# varr_arr = [0 for i in range(10)]
# print(varr_arr)


# var_arr = [0 for i in range(10)]
# for i in range(10):
#     var_arr[i] = i 
# print(var_arr)


# Mengakses Element Array
# var_arr = [9,8,7,6,5,4,3,2,1,0]
# print(var_arr[0])



# Pemrosesan Sekuensial pada Array 
# var_arr = [1,2,3,4,5]

# for i in range(len(var_arr)):
#     current_element = var_arr[i]
#     next_index = i+1

#     if next_index < len(var_arr):
#         next_element = var_arr[next_index]
#     else:
#         next_element = None

#     print(f"current_elemnt: {current_element}, next_element: {next_element}")




# mencari nilai terbesar dalam array
# varr_arr=[1,7,2,89,3]
# left_pointer = varr_arr[0]

# for i in range (1, len(varr_arr)):
#     right_pointer = varr_arr[i]
#     if right_pointer > left_pointer:
#         left_pointer = right_pointer

# print(left_pointer)





# mencari nilai terbesar dalam array
# varr_arr=[1,7,2,89,3]
# left_pointer = varr_arr[0]
# for i in range (1, len(varr_arr)):
#     right_pointer = varr_arr[i]
#     if right_pointer > left_pointer:
#         left_pointer = right_pointer

# print(left_pointer)



# Kuis Koding
var_array = [i for i in range(101)]

total = 0
for num in var_array:
    total += num
result = total/len(var_array)
print(result)