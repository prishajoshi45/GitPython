import mysql.connector as conn

con = conn.connect(
    host="localhost",
    user="root",
    password="root",
    database="project"
)

cur = con.cursor()

email1= input("ENTER YOUR EMAIL :")
password1= input("ENTER YOUR PASSWORD :")

# query="insert into user (email,password) values (%s,%s);"
query1="select * from user where email= '"+email1+"' and password= '"+password1+"';"

# v=(email1,password1)
# cur.execute(query,v)

# con.commit()

cur.execute(query1)

r = cur.fetchone()
user = list(r)
print(user)


q1 = "select * from product;"
cur.execute(q1)
f = cur.fetchall()
product = list(f)
# print(product)
products = []
for i in product:
    products.append(list(i))

for i in products:
    print(i)
p = input("Enter the product id : ")

que = "insert into orders(user_id,product_id) values(%s,%s)"
d = (user[0],p)
print(que)

cur.execute(que,d)
con.commit()