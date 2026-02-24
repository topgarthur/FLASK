# import flask 
from flask import *
# initalize the app 
app=Flask(__name__)
# define your route/endpoint 
@app.route("/api/home")
# define a function 
def home():
    return jsonify({"message" : "welcome to home"})

# products
@app.route("/api/products")
def products():
    return jsonify({"message" : "welcome to products"})

# services
@app.route("/api/services")
def services():
    return jsonify({"message": "welcome to services"})

# contact
@app.route("/api/contact")
def contacts():
    return jsonify({"message":"welcome to contact"})

# shopping
@app.route("/api/shopping")
def shopping():
    return jsonify({"message":"welcome to shopping"})

# groceries
@app.route("/api/groceries")
def groceries():
    return jsonify({"message":"welcome to groceries"})

# addition 

@app.route("/api/add",methods=["POST"])
def addition():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)+int(num2)
    return jsonify({"sum":answer})

# subraction 
@app.route("/api/sub",methods=["POST"])
def subtraction():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)-int(num2)
    return jsonify({"sub":answer})

# Multiplication
@app.route("/api/multiply",methods=["POST"])
def multiplication():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)*int(num2)
    return jsonify({"multiply":answer})

@app.route("/api/div",methods=["POST"])
def division():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)/int(num2)
    return jsonify({"div":answer})

@app.route("/api/si",methods=["POST"])
def simpleintrest():
    p=request.form["p"]
    r=request.form["r"]
    t=request.form["t"]
    answer= (int(p)*int(r)*int(t))/100
    return jsonify({"simpleintrest":answer})

    
















# run the app 
app.run(debug=True)