from flask import Flask, render_template, request
import requests
import re
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

STEAM_API_KEY = os.getenv("STEAM_API_KEY")
if not STEAM_API_KEY:
    raise ValueError("STEAM_API_KEY environment variable is not set. Please create a .env file with your API key.")

STEAM_ID_REGEX = re.compile(r"^\d{17}$")

def resolve_steam_id(profile_input):
    # Direct SteamID64
    if STEAM_ID_REGEX.match(profile_input):
        return profile_input

    # Custom URL
    match = re.search(r"steamcommunity\.com/id/([^/]+)", profile_input)
    if not match:
        return None

    vanity = match.group(1)
    url = "https://api.steampowered.com/ISteamUser/ResolveVanityURL/v1/"
    params = {
        "key": STEAM_API_KEY,
        "vanityurl": vanity
    }

    res = requests.get(url, params=params).json()
    if res["response"]["success"] != 1:
        return None

    return res["response"]["steamid"]

def get_avatar(steam_id):
    url = "https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v2/"
    params = {
        "key": STEAM_API_KEY,
        "steamids": steam_id
    }

    res = requests.get(url, params=params).json()
    players = res["response"]["players"]

    if not players:
        return None

    return {
        "name": players[0]["personaname"],
        "avatar": players[0]["avatarfull"]
    }

@app.route("/", methods=["GET", "POST"])
def index():
    avatar_data = None
    error = None

    if request.method == "POST":
        user_input = request.form.get("profile")
        steam_id = resolve_steam_id(user_input)

        if not steam_id:
            error = "Invalid Steam profile or SteamID."
        else:
            avatar_data = get_avatar(steam_id)
            if not avatar_data:
                error = "Failed to fetch avatar."

    return render_template("index.html", avatar=avatar_data, error=error)

if __name__ == "__main__":
    app.run(debug=True)
