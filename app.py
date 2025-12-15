import sqlite3
from flask import Flask, render_template, request, redirect 
import requests 
from datetime import datetime 

app = Flask(__name__)
APP_NAME = "The Oracle Bot"

def get_latest_price():
    try:
        connection = sqlite3.connect("crypto.db")
        cursor = connection.cursor()
        
        cursor.execute("SELECT * FROM bitcoin_history ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()
        
        connection.commit()
        connection.close()
        
        if row:
            return row[2], row[1] 
        else:
            return 0, "No Data"
            
    except Exception as e:
        print(f"Database Error: {e}")
        return 0, "Error"

@app.route("/")
def home():
    price, time = get_latest_price()
    return render_template("index.html", 
                           app_name=APP_NAME, 
                           bitcoin_price=price, 
                           last_updated=time)

@app.route("/history")
def history():
    connection = sqlite3.connect("crypto.db")
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM bitcoin_history ORDER BY id DESC LIMIT 10")
    data = cursor.fetchall()
    
    connection.close()
    
    return render_template("history.html", history_data=data)

@app.route("/settings", methods=["GET", "POST"])
def settings():
    global APP_NAME 
    
    if request.method == "POST":
        new_name = request.form.get("user_app_name")
        
        if new_name:
            APP_NAME = new_name
            
        return redirect("/")
        
    return render_template("settings.html")

@app.route("/refresh")
def refresh_data():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        response = requests.get(url, timeout=5)
        data = response.json()
        price = data['bitcoin']['usd']
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        connection = sqlite3.connect("crypto.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO bitcoin_history (timestamp, price) VALUES (?, ?)", (timestamp, price))
        connection.commit()
        connection.close()
        
    except Exception as e:
        print(f"Error fetching data: {e}")
        
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)