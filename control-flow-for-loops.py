#for, while



# states = ['KA', "KE", "TE", 'AP']


# for state in states:
#     print(f"The current value of state is {state}")


# list_of_age_of_ppl = [21, 33, 1000, 45, 67, 90, 12, 3, 4, 0]


# adults = []
# children = []


# for age in list_of_age_of_ppl:
#     if age >= 18:
#         adults.append(age)
#     else:
#         children.append(age)



# continue ==> skip the iteration

# break    ==> break the for loop


# pass


# for i in range(10):
#     print(i)
#     break
#     print(f"The value of i is = {i}")



# print("Execution completed!!!")



# for i in 12:
#     print(i)
#     break
# else:
#     print("Done")



# for el in <sequence>:
#     <staements> 


# set1 = {"IN", "PK", "BN", "SL"}

# for i in set1:
#     print(i)

# data = { "id": 3,
#     "title": "Mens Cotton Jacket",
#     "price": 55.99,
#     "description": "great outerwear jackets for Spring/Autumn/Winter, suitable for many occasions, such as working, hiking, camping, mountain/rock climbing, cycling, traveling or other outdoors. Good gift choice for you or your family member. A warm hearted love to Father, husband or son in this thanksgiving or Christmas Day.",
#     "category": "men's clothing",
#     "image": "https://fakestoreapi.com/img/71li-ujtlUL._AC_UX679_t.png",
#     "rating": {
#       "rate": 4.7,
#       "count": 500}
#       }


# for k, v in data.items():
#     print(f'The value of key "{k}" is "{v}" ')



# products = [{
#     "id": 1,
#     "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops",
#     "price": 109.95,
#     "description": "Your perfect pack for everyday use and walks in the forest. Stash your laptop (up to 15 inches) in the padded sleeve, your everyday",
#     "category": "men's clothing",
#     "image": "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png",
#     "rating": {
#       "rate": 3.9,
#       "count": 120
#     }
#   },
#   {
#     "id": 2,
#     "title": "Mens Casual Premium Slim Fit T-Shirts ",
#     "price": 22.3,
#     "description": "Slim-fitting style, contrast raglan long sleeve, three-button henley placket, light weight & soft fabric for breathable and comfortable wearing. And Solid stitched shirts with round neck made for durability and a great fit for casual fashion wear and diehard baseball fans. The Henley style round neckline includes a three-button placket.",
#     "category": "men's clothing",
#     "image": "https://fakestoreapi.com/img/71-3HjGNDUL._AC_SY879._SX._UX._SY._UY_t.png",
#     "rating": {
#       "rate": 4.1,
#       "count": 259
#     }
#   },
#   {
#     "id": 3,
#     "title": "Mens Cotton Jacket",
#     "price": 55.99,
#     "description": "great outerwear jackets for Spring/Autumn/Winter, suitable for many occasions, such as working, hiking, camping, mountain/rock climbing, cycling, traveling or other outdoors. Good gift choice for you or your family member. A warm hearted love to Father, husband or son in this thanksgiving or Christmas Day.",
#     "category": "men's clothing",
#     "image": "https://fakestoreapi.com/img/71li-ujtlUL._AC_UX679_t.png",
#     "rating": {
#       "rate": 4.7,
#       "count": 500
#     }
#   }]

# sum = 0
# for el in products:
#     print(f"{el.get('title'):<50} \t  {el.get('price')}")
#     print('-'* 40)
#     sum += el.get('price')
    
# print(f"\n{'Total' :<50} \t {sum}")


states = ['KA', "KE", "TE", 'AP']
# states.reverse()

# for state in states:
#     print(state)


# for el in range(10, 0, -1):
#     print(el)


# for i, state in enumerate(states):
#     print(f"The value at the index {i} is {state}")



numbers = [2, 4, 5, 6, 7, 8]


# squares = []

# for number in numbers:
#     squares.append(number * number)


# squares = [i * i for i in numbers]
# print(squares)


# states = ['KA', "KE", "TE", 'AP']

# lower_states = [i.lower() for i in states]

# print(lower_states)

# numbers = [2, 4, 5, 6, 7, 8]


# for i in numbers:
#     numbers.pop()
#     print(numbers)


#factorial 



# number = 5
# fac = 1



# for i in range(number, 0, -1):
#     fac *= i

# print(fac)


# str1 = "india"

# rev = ""

# for ch in str1:
#     rev = ch + rev


# print(rev)
