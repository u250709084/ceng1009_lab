# --------------- EXERCİSE 1 ---------------- #
# import sys
#
#
# infile = open("studentdata.txt","r")
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = []
#     for item in values[1:]:
#         scores.append(int(item))
#
#     total = sum(scores)
#     average = total / len(scores)
#
#     print(name, "min:" , min(scores), "max:" , max(scores), "avg:" , average)
#
# infile.close()



# --------------- EXERCİSE 2 ---------------- #


# infile = open("studentdata.txt","r")
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = []
#     for item in values[1:]:
#         scores.append(int(item))
#
#     print(name, "min:" , min(scores), "max:" , max(scores))
#
# infile.close()


# --------------- EXERCİSE 3 ---------------- #

# import turtle
#
# wn = turtle.Screen()
# wn.bgcolor("lightyellow")
# wn.setup(660,460)
# wn.setworldcoordinates(-260, -260, 400, 200)
#
# t = turtle.Turtle()
# t.color("red")
# t.pensize(2)
# t.speed(0)
# t.hideturtle()
#
# infile = open("mystery.txt","r")
#
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == "UP":
#         t.up()
#     elif values[0] == "DOWN":
#         t.down()
#     else:
#         x = int(values[0])
#         y = int(values[1])
#         t.goto(x,y)
#
# infile.close()
# wn.exitonclick()


# --------------- EXERCİSE 4 ---------------- #

# outfile = open("numbers.txt", 'w')
#
# for i in range(5):
#     num = int(input("Enter a number: " + str(i+1) + ":"))
#     outfile.write(str(num) + "\n")
#
# outfile.close()
#
# infile = open("numbers.txt", 'r')
#
# total = 0
# for line in infile:
#     total += int(line)
#
# infile.close()
#
# print("The sum of the numbers is: " , total)


# --------------- EXERCİSE 5 ---------------- #


# def count_word(filename, target):
#     count = 0
#     infile = open(filename, 'r')
#     for line in infile:
#         for word in line.split():
#             word = word.strip('.,!?;:"()')
#             if  word == target:
#                 count += 1
#     infile.close()
#     return count
#
# result = count_word("python_text.txt", "Python")
#
# print("'Python' appears", result, "times")

# --------------- EXERCİSE 6 ---------------- #

# infile = open("students.txt", "r")
# names = []
#
# for line in infile:
#     name = line.strip()
#     if name != "":
#         names.append(name)
# infile.close()
#
# names.sort()
#
# outfile = open("sorted_students.txt", "w")
# for name in names:
#     outfile.write(name + "\n")
# outfile.close()
#
# print("Sorted", names)
# print ("Saved to sorted_students.txt")

# --------------- EXERCİSE 7 ---------------- #

# def remove_blank_lines(source, destination):
#     infile = open(source, 'r')
#     outfile = open(destination, 'w')
#     kept = 0
#     for line in infile:
#         if line.strip() != '':
#             outfile.write(line)
#             kept += 1
#     infile.close()
#     outfile.close()
#     return kept
# lines_kept = remove_blank_lines("messy.txt", "clean.txt")
# print("Kept", lines_kept, "Lines, clean.txt now contains:")
# check = open("clean.txt", "r")
# print(check.read())

# --------------- EXERCİSE 8 ---------------- #

# def filter_even(filename):
#     with open(filename, "r") as file:
#         for line in file:
#             for item in line.split():
#                 number = int(item)
#                 if number % 2 == 0:
#                     print(number)
#
# filter_even("values.txt")