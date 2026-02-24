# import flask 
from flask import *
import pymysql
import os
# initialize the app 
app=Flask(__name__)

# configure the upload folder 
app.config["UPLOAD_FOLDER"]="static/images"



# define your route/endpoint
@app.route("/api/signup",methods=["POST"])
# define function to signup 
def signup():
    # get user inputs from the form 
    username=request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]
    # establish connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert 
    sql="insert into users(username,email,password,phone) values(%s,%s,%s,%s)"
    # define your data 
    # NB:its the user inputs from step 3
    data=(username,email,password,phone)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return Response to the user 
    return jsonify({"message":"signup successful"})


# define your route/endpoint
@app.route("/api/signin",methods=["POST"])
# define function to signin
def signin():
    # get user inputs from the form 
    email=request.form["email"]
    password=request.form["password"]
    # establish connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql to insert 
    sql="select * from users where email=%s and password=%s"
    # define your data 
    data=(email,password)
    # execute/run query
    cursor.execute(sql,data)
    # check if user exists
    if cursor.rowcount==0:
        return jsonify({"message":"signin failed"})
    else:
        # fetch the user 
        user=cursor.fetchone()
        return jsonify({"message":"signin success","user":user})




@app.route("/api/addproduct",methods=["POST"])
# define function to addproduct
def addproduct():
    # get user inputs from the form 
    product_name=request.form["product_name"]
    product_description=request.form["product_description"]
    product_cost=request.form["product_cost"]
    product_photo=request.files["product_photo"]

    # get filename 
    filename=product_photo.filename
    # specify where image will be saved 
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)
    # save the photo 
    product_photo.save(photopath)

    # establish connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert 
    sql="insert into product_details(product_name,product_description,product_cost,product_photo) values(%s,%s,%s,%s)"
    # define your data 
    # NB:its the user inputs from step 3
    data=(product_name,product_description,product_cost,filename)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return Response to the user 
    return jsonify({"message":"product added successful"})



# get/fetch products 
# define endpoint
@app.route("/api/getproducts")
# define your function 
def getproduts():
    # connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # sql to select 
    sql="select * from product_details"
    # excecute/run query 
    cursor.execute(sql)
    # fetch all products
    allproducts=cursor.fetchall()
    return jsonify(allproducts)



# add laptops
# define your route
@app.route("/api/addlaptops",methods=["POST"])
# define function to addproduct
def addlaptops():
    # get user inputs from the form 
    name = request.form["name"]
    brand = request.form["brand"]
    processor = request.form["processor"]
    ram = request.form["ram"]
    storage = request.form["storage"]
    screensize = request.form["screensize"]
    price = request.form["price"]    
    stock = request.form["stock"]
    photo=request.files["photo"]
    # get filename 
    filename=photo.filename
    # specify where image will be saved 
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)
    # save the photo 
    photo.save(photopath)

    # establish connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # sql to insert
    sql="insert into laptops(name, brand, processor, ram, storage, screensize, price, stock, photo) values (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
    # define your data 
    data=(name, brand, processor, ram, storage, screensize, price, stock, filename)
    # Execute/run query
    cursor.execute(sql, data)

    # Commit/save changes
    connection.commit()
    # return response to the user 
    return jsonify({"message":"laptop added successful"})



# get/fetch products 
# define endpoint
@app.route("/api/getlaptops")
# define your function 
def getlaptops():
    # connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # sql to select 
    sql="select * from laptops"
    # excecute/run query 
    cursor.execute(sql)
    # fetch all products
    getlaptops=cursor.fetchall()
    return jsonify(getlaptops)


    



























































# run the app 
app.run(debug=True)