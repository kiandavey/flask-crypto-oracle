# 🔮 The Oracle - Flask Crypto Dashboard

**The Oracle** is a web application that serves as a frontend dashboard for tracking Bitcoin prices. It demonstrates how to connect a Python web server (Flask) to a backend database (SQLite) and render dynamic HTML pages.

## 🚀 Features

* **Web Interface**: Replaces the command-line interface with a responsive web UI using **Bootstrap 5**.
* **Dynamic Templating**: Uses **Jinja2** inheritance (`{% extends "base.html" %}`) to maintain a consistent navigation bar and footer across all pages.
* **Database Integration**:
    * **Home Route (`/`)**: Fetches the latest single price point from `crypto.db`.
    * **History Route (`/history`)**: queries the last 10 records to populate a data table.
    * **Data Entry**: A "Refresh" button that triggers a live API call to CoinGecko and saves the result to the database.
* **User Settings**: A configuration page to dynamically rename the application using `POST` requests.

## 🛠️ Tech Stack

* **Backend**: Python, Flask.
* **Database**: SQLite3.
* **Frontend**: HTML5, Bootstrap 5 (CDN).
* **API**: CoinGecko (Public API).

## 📂 Project Structure

```text
flask-crypto-oracle/
├── app.py              # Main application logic and routes
├── crypto.db           # SQLite database (stores price history)
├── static/             # CSS/JS files (if added later)
└── templates/          # HTML Templates
    ├── base.html       # Layout master file
    ├── index.html      # Homepage (Latest Price)
    ├── history.html    # Table view of past data
    └── settings.html   # Form to change app name
