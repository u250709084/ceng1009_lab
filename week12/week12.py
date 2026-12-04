# def combine_lists(list1,list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1,2,3,4]
# b = ["red","yellow","green"]
# combine_lists(a,b)
#
# def print_common_elements(list1,list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a = [1,2,3,4,5]
# b = [4,5,6,7,8]
# print_common_elements(a,b)

# def check_polindrom(a_list):
#     reversed_list = []
#     for elem in list:
#         reversed_list.insert(0,elem)
#     if reversed_list == a_list:
#         print("Polindrom")
#     else:
#         print("Not Polindrom")
#
# list = [1,2,3,2,1]
# b = [4,5,6]
# check_polindrom(list)
# check_polindrom(b)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [18,3,8,18,2]
# print(second_largest(a))

# def filter_range(list):
#     result = []
#     for i in list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
#
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))

##SINAV SORULARI##

# def interleaveStrings(str1,str2):
#     result = ""
#     for i in range(len(str1)):
#         result += str1[i] + str2[i]
#     return result
# print(interleaveStrings("CAT", "DOG"))

# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
#
# print(isStrong(145))

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("PASSED: ", passed)
# print("FAILED: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Avarage: ", total/count)

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
#
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
#
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
#
# print(a, b)
# print(list1)
# print(list2)
# print(list3)