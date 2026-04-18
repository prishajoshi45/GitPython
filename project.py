import mysql.connector as conn

con = conn.connect(
    host="localhost",
    user="root",
    password="root",
    database="project"
)

cur = con.cursor()

while True :
    print("1.Register")
    print("2.login")
    print("0.exit")
    a=int(input("Enter : "))

    if a==1:
        print("REGISTER")
        email1= input("ENTER YOUR EMAIL :")
        password1= input("ENTER YOUR PASSWORD :")

        query="insert into user (email,password) values ('"+email1+"','"+password1+"');"
        cur.execute(query)

        con.commit()
    
    elif a==2:
        print("LOGIN")
        email2= input("ENTER YOUR EMAIL :")
        password2= input("ENTER YOUR PASSWORD :")

        query1="select * from user where email= '"+email2+"' and password= '"+password2+"';"
        cur.execute(query1)
        user = cur.fetchone()
        if user:
            print("Login Successful!")

            q2="select * from product;"
            cur.execute(q2)
            r=cur.fetchall()
            print(r)

            a=input("ENTER USER ID=")
            b=input("ENTER PRODUCT ID=")

            q3="insert into orders(product_id, user_id) values('"+b+"','"+a+"');"
            cur.execute(q3)
            con.commit()
            print("Order Placed")

        else:
            print("Email Or Password Didnt Matched!")
    
    else:
        break

