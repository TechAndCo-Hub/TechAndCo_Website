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
    
    
@app.route('/courses/', methods=['GET', 'POST'])
def courses():
    if request.method == 'GET':
        return render_template('products.html')
    
    
# @app.route('/error', methods=['GET', 'POST'])
# def error():
#     if request.method == 'GET':
#         return render_template('errors/404.html')

@app.errorhandler(400)
def bad_request(e):
    return render_template("errors/400.html"), 400

@app.errorhandler(403)
def forbidden(e):
    return render_template("errors/403.html"), 403

@app.errorhandler(404)
def page_not_found(e):
    return render_template("errors/404.html"), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return render_template("errors/405.html"), 405

@app.errorhandler(500)
def internal_server_error(e):
    return render_template("errors/500.html"), 500