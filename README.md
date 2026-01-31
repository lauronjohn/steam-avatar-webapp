# 🎮 Steam Avatar Downloader (Web App)

A simple Flask-based web application that allows users to download **Steam profile avatars** using either a **SteamID64** or a **custom Steam profile URL** (`/id/username`).

The app uses the **official Steam Web API** (no scraping) to reliably resolve profiles and fetch the full-size avatar.

<img width="1370" height="807" alt="Screenshot 2026-02-01 at 12 30 23 AM" src="https://github.com/user-attachments/assets/729c3f18-78ec-41df-9679-7ff5bd7a73e4" />

## ✨ Features

- ✅ Supports **SteamID64**
- ✅ Supports **custom Steam profile URLs**
- ✅ Automatically resolves vanity URLs
- ✅ Downloads **full-size avatars**
- ✅ Simple and clean web interface
- ✅ Built with Python & Flask

---

## 🧱 Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS
- **API**: Steam Web API


## 🔑 Prerequisites

### 1. Python

* Python **3.8+**

### 2. Steam Web API Key

Get a free API key from:

https://steamcommunity.com/dev/apikey

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/lauronjohn/steam-avatar-webapp.git
cd steam-avatar-webapp

```

### 2. Install Dependencies

```bash
pip install -r requirements.txt

```

---

## ⚙️ Configuration

Open/Create an `.env` and replace the placeholder with your actual key:

```python
STEAM_API_KEY = "YOUR_API_KEY_HERE"

```

---

## ▶️ Running the App

Run the Flask application:

```bash
python app.py
```

Then open your browser and navigate to:
http://127.0.0.1:5000

---

## 🧪 Usage

Enter one of the following in the input field:

**SteamID64:**

```text
76561198000000000

```

**Custom Profile URL:**

```text
[https://steamcommunity.com/id/username](https://steamcommunity.com/id/username)

```

1. Click **Get Avatar**
2. Click **Download Avatar** to save the image.

---

## 📄 License

This project is provided for educational purposes.

*Steam and the Steam logo are trademarks of Valve Corporation.*

---

## 🤝 Contributing

Pull requests and improvements are welcome!

Feel free to fork the project and submit changes.

---

## ⭐ Acknowledgments

* Valve Steam Web API
* Flask Framework
