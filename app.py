from flask import Flask, render_template,request , redirect
import requests 
import mysql.connector
from dotenv import load_dotenv
load_dotenv() 
import os
apikey= os.getenv("APIKEY")

con=mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_DATABASE")
    )

cursor=con.cursor()


url="https://api.api-ninjas.com/v1/quotes"
headers={'X-Api-Key': apikey}
def get_quote():
    response=requests.get(url,headers=headers)
    data=response.json()
    if isinstance(data,list) and len(data)>0:
        quote_value = data[0]['quote']
        author_value = data[0]['author']
        category_value = data[0]['category']
        return quote_value, author_value, category_value
    else:
        return "No quote found"
        
app=Flask(__name__)
app.config['SECRET_KEY']=os.getenv("SECRETKEY")

@app.route('/', methods=['GET','POST'])
def hompepage():
    return render_template('home.html')


@app.route('/home')
def home():
    quote,author,category=get_quote()
    return render_template('ai_quote.html',
                           quote1 =quote,
                           author1=author,
                           category1=category)
    
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor.execute("SELECT * FROM user WHERE username=%s AND password=%s", [username, password])
        user = cursor.fetchone()
        if user:
            return redirect('/home')
        else:
            return redirect('/login', error="Invalid credentials")
    return render_template('login.html')

@app.route('/registration', methods=['GET','POST'])
def registration():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        cursor.execute("INSERT INTO user (username, email, password) VALUES (%s, %s, %s)", [username, email, password])
        con.commit()
        return redirect('/login')
    return render_template('registration.html')

@app.route('/logout')
def logout():
    return redirect('/login')


app.run(use_reloader=True)
