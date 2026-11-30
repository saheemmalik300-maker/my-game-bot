import os
from flask import Flask, render_template_string, send_from_directory
from threading import Thread
import telebot
from telebot import types

BOT_TOKEN = os.environ.get('BOT_TOKEN')
WEB_URL = os.environ.get('WEB_URL', '')

bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)

# --- YAHAN TUMHARE 200+ GAMES KI LIST AAYEGI ---
GAMES_LIST = [
    {
        "id": "flappy",
        "name": "Cyber Flappy",
        "cat": "Arcade",
        "icon": "🐦",
        "color": "linear-gradient(135deg, #00c6ff, #0072ff)",
        "file": "flappy.html",
        "rating": "4.9",
        "desc": "Neon pipes ke beech se udo aur high score banao!"
    },
    # Agle games yahan add hote jayenge!
]

HUB_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Jarvis Gaming Hub</title>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Roboto, sans-serif; -webkit-tap-highlight-color: transparent; }
        body { background: #090b10; color: #ffffff; padding-bottom: 30px; }
        
        /* Top Header */
        .header {
            background: rgba(15, 19, 28, 0.9);
            backdrop-filter: blur(10px);
            padding: 16px;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid rgba(0, 242, 254, 0.15);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo { font-size: 20px; font-weight: 800; background: linear-gradient(90deg, #00f2fe, #4facfe); -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing: 0.5px; }
        .badge { background: rgba(0, 242, 254, 0.15); color: #00f2fe; padding: 4px 10px; border-radius: 12px; font-size: 12px; font-weight: 700; border: 1px solid rgba(0, 242, 254, 0.3); }

        /* Search Bar */
        .search-box { padding: 14px 16px 6px; }
        .search-input {
            width: 100%;
            background: #141824;
            border: 1px solid #252c3d;
            color: white;
            padding: 12px 16px;
            border-radius: 14px;
            font-size: 14px;
            outline: none;
            transition: 0.3s;
        }
        .search-input:focus { border-color: #00f2fe; box-shadow: 0 0 12px rgba(0, 242, 254, 0.2); }

        /* Categories */
        .cats { display: flex; gap: 8px; overflow-x: auto; padding: 10px 16px; scrollbar-width: none; }
        .cats::-webkit-scrollbar { display: none; }
        .cat-btn {
            background: #141824;
            color: #8e9bb0;
            border: 1px solid #252c3d;
            padding: 7px 14px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            white-space: nowrap;
            cursor: pointer;
            transition: 0.2s;
        }
        .cat-btn.active { background: linear-gradient(90deg, #00f2fe, #4facfe); color: #05070a; border-color: transparent; font-weight: 700; }

        /* Featured Banner */
        .banner {
            margin: 10px 16px 18px;
            background: linear-gradient(135deg, #1a1f35 0%, #0d121d 100%);
            border: 1px solid rgba(0, 242, 254, 0.25);
            border-radius: 18px;
            padding: 18px;
            position: relative;
            overflow: hidden;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.5);
        }
        .banner-tag { background: #ff0055; color: white; font-size: 10px; font-weight: 800; padding: 3px 8px; border-radius: 6px; text-transform: uppercase; letter-spacing: 1px; }
        .banner h3 { font-size: 20px; margin: 8px 0 4px; color: #fff; }
        .banner p { font-size: 12px; color: #9aa5b8; margin-bottom: 14px; max-width: 75%; }
        .banner-play {
            background: linear-gradient(90deg, #00f2fe, #4facfe);
            color: #05070a;
            text-decoration: none;
            padding: 9px 20px;
            border-radius: 12px;
            font-weight: 800;
            font-size: 13px;
            display: inline-block;
            box-shadow: 0 4px 15px rgba(0, 242, 254, 0.4);
        }
        .banner-emoji { position: absolute; right: 15px; bottom: 10px; font-size: 65px; opacity: 0.9; filter: drop-shadow(0 0 10px rgba(0,242,254,0.5)); }

        /* Section Title */
        .sec-title { padding: 0 16px 12px; font-size: 16px; font-weight: 700; color: #e2e8f0; display: flex; justify-content: space-between; }

        /* Games Grid */
        .grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; padding: 0 16px; }
        .card {
            background: #131722;
            border: 1px solid #1f2636;
            border-radius: 18px;
            padding: 14px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: transform 0.2s, border-color 0.2s;
        }
        .card:active { transform: scale(0.96); border-color: #00f2fe; }
        .icon-box {
            width: 56px;
            height: 56px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 30px;
            margin-bottom: 10px;
            box-shadow: 0 6px 15px rgba(0,0,0,0.4);
        }
        .game-title { font-size: 15px; font-weight: 700; color: #fff; margin-bottom: 3px; }
        .game-meta { font-size: 11px; color: #7e8b9f; margin-bottom: 12px; display: flex; align-items: center; gap: 6px; }
        .play-btn {
            width: 100%;
            text-align: center;
            background: rgba(0, 242, 254, 0.12);
            color: #00f2fe;
            border: 1px solid rgba(0, 242, 254, 0.3);
            padding: 8px 0;
            border-radius: 12px;
            font-size: 13px;
            font-weight: 700;
            text-decoration: none;
            transition: 0.2s;
        }
        .play-btn:active { background: #00f2fe; color: #05070a; }
    </style>
</head>
<body>
    <div class="header">
        <div class="logo">⚡ JARVIS HUB</div>
        <div class="badge">{{ games|length }} Games</div>
    </div>

    <div class="search-box">
        <input type="text" id="searchInput" class="search-input" placeholder="🔍 Search 200+ games..." onkeyup="filterGames()">
    </div>

    <div class="cats">
        <button class="cat-btn active" onclick="filterCat('All', this)">🔥 All</button>
        <button class="cat-btn" onclick="filterCat('Arcade', this)">🕹️ Arcade</button>
        <button class="cat-btn" onclick="filterCat('Action', this)">⚔️ Action</button>
        <button class="cat-btn" onclick="filterCat('Puzzle', this)">🧩 Puzzle</button>
        <button class="cat-btn" onclick="filterCat('Racing', this)">🏎️ Racing</button>
    </div>

    {% if games %}
    <div class="banner">
        <span class="banner-tag">Featured Game</span>
        <h3>{{ games[0].name }}</h3>
        <p>{{ games[0].desc }}</p>
        <a href="/play/{{ games[0].file }}" class="banner-play">▶ PLAY NOW</a>
        <div class="banner-emoji">{{ games[0].icon }}</div>
    </div>
    {% endif %}

    <div class="sec-title">
        <span>All Games</span>
    </div>

    <div class="grid" id="gamesGrid">
        {% for game in games %}
        <div class="card game-item" data-name="{{ game.name.lower() }}" data-cat="{{ game.cat }}">
            <div>
                <div class="icon-box" style="background: {{ game.color }};">{{ game.icon }}</div>
                <div class="game-title">{{ game.name }}</div>
                <div class="game-meta">
                    <span>⭐ {{ game.rating }}</span> • <span>{{ game.cat }}</span>
                </div>
            </div>
            <a href="/play/{{ game.file }}" class="play-btn">PLAY</a>
        </div>
        {% endfor %}
    </div>

    <script>
        const tg = window.Telegram.WebApp;
        tg.expand(); // Full screen open karega

        let currentCat = 'All';
        function filterCat(cat, btn) {
            currentCat = cat;
            document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            filterGames();
        }

        function filterGames() {
            const query = document.getElementById('searchInput').value.toLowerCase();
            document.querySelectorAll('.game-item').forEach(card => {
                const name = card.getAttribute('data-name');
                const cat = card.getAttribute('data-cat');
                const matchSearch = name.includes(query);
                const matchCat = (currentCat === 'All' || cat === currentCat);
                card.style.display = (matchSearch && matchCat) ? 'flex' : 'none';
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def hub():
    return render_template_string(HUB_HTML, games=GAMES_LIST)

@app.route('/play/<filename>')
def play_game(filename):
    return send_from_directory('games', filename)

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup()
    if WEB_URL:
        web_app = types.WebAppInfo(WEB_URL)
        btn = types.InlineKeyboardButton("🎮 Open Jarvis Gaming Hub", web_app=web_app)
        markup.add(btn)
        bot.send_message(message.chat.id, "⚡ **Jarvis Gaming Hub** taiyar hai!\nNeeche button dabakar apna Game Store kholo:", reply_markup=markup, parse_mode="Markdown")
    else:
        bot.send_message(message.chat.id, "⚠️ Render mein WEB_URL set karna baaki hai!")

keep_alive()
bot.infinity_polling()
