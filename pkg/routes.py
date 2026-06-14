# import random,os,secrets,json
from functools import wraps
from flask import render_template,redirect,request,flash,session
# from werkzeug.security import generate_password_hash,check_password_hash
# from werkzeug.utils import secure_filename
# from datetime import datetime
# from markupsafe import escape
# from flask_mail import Mail,Message


# from pkg import Message
from pkg import app

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template('index.html')
    
    
@app.route('/products/', methods=['GET', 'POST'])
def products():
    if request.method == 'GET':
        return render_template('products.html')
    
    
@app.route('/error', methods=['GET', 'POST'])
def error():
    if request.method == 'GET':
        return render_template('errors/404.html')