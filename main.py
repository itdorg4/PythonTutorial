# import maths


# num1 = 2
# num2 = 3

# out = maths.add(num1, num2)

# print(f"sum of {num1} and {num2} is {out}")



# print(dir(maths))


# import os


# # # text_file = [i for i in os.listdir('/Users/itd/Desktop/') if i.endswith('.zip')]


# # os.chdir('/Users/itd/Desktop/')


# # print(os.getcwd())


# # print(os.listdir())






import re


data = r"Your order 2427624 has been shipped on 21st October"

pattern = r'\d+'


# out = re.search(pattern, data)
# print(out.group(0))


# out = re.findall(pattern, data)


# out2 = re.sub(pattern, "*", data)



# out = re.match(pattern, data)



# data = "info@some.com"



# email = re.compile(r"\w+@[a-zA-Z]+.\w+", re.I)



# print(email.match(data))



import json

students = [
    {
        "id":1,
        "name": "Virat",
        "skills":None,
        "Sings":True
    },
    {
        "id":2,
        "name": "Rahul"
    },
    {
        "id":3,
        "name": "Rohith"
    }
]



# with open('students.json', 'w') as file1:
#     json.dump(students, file1)


# out = json.dumps(students)


# new_data = json.loads(out)

# print(type(new_data))
# print(new_data)



# with open('employee.json', 'r') as f2:
#     employee = json.load(f2)


# print(type(employee))

# http status codes

# 1xx information

# 2xx success

# 3xx redirection

# 4xx client errors

# 5xx server error 




# import requests

# response = requests.get('https://api.github.com/user', 
#                         auth=('user', 'pass'), 
#                         data={'search': 't-shirt'}, 
#                         headers={
#                         "Authorization": "Bearer YOUR_ACCESS_TOKEN",
#                         "Accept": "application/json",
#                         "User-Agent": "DemoFSD/1.0"
#                     })

# print(response.text)


# APIs

# HTTP requests

# GET

# POST

# PUT

# PATCH

# DELETE


# read ==> get ==> "https://www.amazon.in/bags"

# insert ==> post ==> "https://www.amazon.in/bags" data={'bag': 'skybag', 'price':200}, 

# update whole data ==> put ==> "https://www.amazon.in/bags" data={id:123, 'bag': 'skybag', 'price':200}, 

# update a single field ==> patch ==> "https://www.amazon.in/bags" data={id:123, 'price':200}, 

# delete ==> delete ==> "https://www.amazon.in/bags" data={id:123},




# REST APIs


# requests.get(url)

# requests.post(url, data, headers={'Authorization': 324o8y324oy32 })

# requests.put(url, data, headers={'Authorization': 324o8y324oy32 })

# requests.patch(url, data, headers={'Authorization': 324o8y324oy32 })

# requests.delete(url, data, headers={'Authorization': 324o8y324oy32 })



# import urllib.request

# # url = "https://mrcet.com/downloads/digital_notes/CSE/III%20Year/PYTHON%20PROGRAMMING%20NOTES.pdf"

# # urllib.request.urlretrieve(url, 'python2.pdf')



# files = ["https://mrcet.com/downloads/digital_notes/CSE/III%20Year/PYTHON%20PROGRAMMING%20NOTES.pdf"]

# for i, file in enumerate(files):
#     urllib.request.urlretrieve(file, f'file_{i}.pdf')





# import requests

# q = input("Search fo rthe book name...")

# res = requests.get('https://www.googleapis.com/books/v1/volumes',
#                    params={'q':q, "maxresults":10})

# print(res)


import mysql.connector



cnx = mysql.connector.connect(
    host='127.0.0.1',
    port=3306,
    user='root',
    password='1234567890',
    database='ambe_times')


cur = cnx.cursor()


cur.execute("select * from products")

for id, name, desc, price in cur.fetchall():
    if price < 100:
        print(name, price)


cnx.close()

