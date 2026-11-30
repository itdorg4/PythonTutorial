
# Function is a reusable block of code, that performs a particualr task

    # mark1 = 90
    # mark2 = 80
    # total = mark1 + mark2 + 5
    # print(total)



# Inbuilt functions


# len()

# hash()

# print()

# id()



# str.replace('a', 'b')


# lst.append('a')

# lst.pop()


#user defined functions


# def selfIntroduction(name, age, place):
#     print("Hello Everyone!")
#     print(f"Myslef {name}, im {age} years old and Im from {place}!")







# selfIntroduction("Virat", 36, "Bangalore")

# a  = 10
# b = 20

# c = a + b


# selfIntroduction("Rohit", 39, "Mumbai")




# sendOTP()

# verifyOTP(usr_otp)


# greetMessage()



# def greetUser():
#     print("Welcome to ITDefined")




# print(greetUser())

# counter = 0

# def square(num):
#     global counter
#     counter += 1
#     sqr = num * num
#     return sqr




# sq = square


# print(sq(15))


# downloadFile():


#     print("suucessfully downloaded!!") 


# the_user = 'Virat'

# def greet():
#     print("Hi user, Welcome to ITD")


# def greet(user):
#     print(f"Hi {user}, Welcome to ITD")


# def print(data):
#     return None

# print("data")


# def greet(user='guest'):
#     print(f"Hi {user}, Welcome to ITD")

# greet()
# greet("Rajani")
# greet("Kanth")


# def profile(name='Guest', age='30', place='Banglore'):
#     print("Hello Everyone!")
#     print(f"Myslef {name}, im {age} years old and Im from {place}!")


# profile(place='Delhi', name="Raj", age=23) #Keyword Arguments



# def profile2(name, age, place):
#     print("Hello Everyone!")
#     print(f"Myslef {name}, im {age} years old and Im from {place}!")

# profile2(place='Delhi', name="Raj", age=23) #Keyword Arguments

# # profile2('Delhi')                         #Position Arguments




#**args
# def some_func(*nums):
#     out = 1
#     for d in nums:
#         out *= d

#     print(out)



# some_func(1, 10, 30, 20)


# #**kwargs
# def some_func(**profile):
#     print(profile)


# # some_func(first_name='Virat', last_name='Kohli')

# some_func(age=30, city='Delhi')



# def some_function(lst_num):
#     out = 1
#     for d in lst_num:
#         out *= d

#     print(out)

# data = 10,20,3,2

# some_function(data)







# def some_func(inp_data):
#     double_data = inp_data
#     print(id(double_data))


#     for index, value in enumerate(double_data):
#         double_data[index] = value * 2


#     return double_data



# data = [11, 12, 13, 14]
# print(id(data))
# output = some_func(data)


# print(output)
# print(data)


# Call by value 

# Call by Reference ===> Pointers


data = 123, 456, 789


# data_1 = str(data[0])

# # print(int(data_1[0]))

# new_data = []

# for digit in data:
#     sum_of_digits = 0
#     for ch in str(digit):
#         sum_of_digits += int(ch)
#     new_data.append(sum_of_digits)

# print(new_data)




# def print_outputs(func_obj):
#     func_obj(20,40)




# print_outputs(10)





# def maths(num1, num2):

#     while (True):
#         operation = input("Enter the operation you want perform \n  1. Addition \n  2. Subtraction \n  3. Multiplication \n \n ")
#         if operation == "1":
#             add(num1, num2)
#         elif operation == "2":
#             sub(num1, num2)
#         elif operation == "3":
#             mul(num1, num2)
#         else:
#             print("Enter a valid option!")
    
# def add(num1, num2):
#     print(num1 + num2)

# def sub(num1, num2):
#     print(num1 - num2)

# def mul(num1, num2):
#     print(num1 * num2)

# maths(20,10)



# def maths(num1, num2):
#     def add(a, b):
#         print(f"The sum of a and b is = {a+b}")

#     add(num1, num2)


# maths(10,20)



# def add(num1, num2):
#     sum = num1 + num2
#     return (
#     sum   )




# def maths(num1, num2):
#     add = num1 + num2
#     sub = num1 - num2
#     mul = num1 * num2

#     return add, sub, mul

    

# out = maths(20, 30)


# print(out)

# def add(a, b):
#     print(f"The sum of a and b is = {a+b}")

# def sub(a, b):
#     print(f"The sum of a and b is = {a-b}")

# def mul(a, b):
#     print(f"The multiplication of a and b is = {a*b}")



# def maths():
#         operation = input("Enter the operation you want perform \n  1. Addition \n  2. Subtraction \n  3. Multiplication \n \n ")
#         if operation == "1":
#             return add
#         elif operation == "2":
#             return sub
#         elif operation == "3":
#             return mul
#         else:
#             print("Enter a valid option!")
#             return print


# out = maths()


# out(20, 30)





#L E G B

counter = 0



# def incCounter():
#     global counter
#     counter = counter + 1






# def decCounter():
#     global counter
#     counter = counter - 1



# incCounter()
# incCounter()
# incCounter()
# incCounter()

# decCounter()


# counter += 30

# print(counter)






# scope = "GLOBAL"

# def outer():
#     global scope
#     scope = "ENCLOSING"
#     def inner():
#         scope = "LOCAL"
#         print("This is inner function L ==>", scope)

#     inner()
#     print("This is enclosing function E ==>", scope)


# outer()

# print("This is global function  G ==>", scope)




# def function1():
#     def function2():
#         def function3():
#             print("This is nested function")

#         return function3

#     return function2


# out_f1 = function1()

# out_f2 = out_f1()


# out_f2()

# function1()()()







#recusrsion

#factorial



# def factorial(num):
#     if num <= 1:
#         return 1

#     return num * factorial(num-1)


# out = factorial(1)




# print (out)






# def make_counter():
#     count = 0
#     def inc():
#         nonlocal count
#         count += 1

#         return count

#     return inc




# c = make_counter()


# print(c())
# print(c())
# print(c())
# print(c())



def multiplier(num1):
    def inner(num2):
        return num2 * num1

    return inner




#double

dobler = multiplier(2)
tripler = multiplier(3)

tripler(10)




# for num in range(1, 6):
#     print(f"the doubler output of {num} is {dobler(num)}")
#     print(f"the tripller output of {num} is {tripler(num)} \n\n")


# Closure
#     Its a function that remombers the the variables from the scope it was created
#     and kepp using thme even afte rthe execution of the outer scope



# inner function function can remember the outer function's input even after the 
# outer function has finished its execution


# print(dobler)
# print(tripler)



# x = lambda num: num ** 2




# add = lambda a, b, c : a + b + c


# print(add(1, 2, 3))


def muliplier(num1):
    return lambda num2: num2 * num1








# double = muliplier(2)

# into10 = muliplier(10) 

# print(into10(9))



# # sequece ==> for

# # while ==> embedded system 



# count = 0


# while count != 3 :
#     x = input("Enter a number")



# for i in range(2, 11, 2):
#     print(i)

# num = 1
# while num <= 10:

#     if num % 2 == 0:
#         print(num)

#     num += 1