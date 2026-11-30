import os
import random
from flask import Flask
from threading import Thread
import telebot
from telebot import types

BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

app = Flask('')

@app.route('/')
def home():
    return "Bot Zinda Hai!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

@bot.message_handler(commands=['start', 'games'])
def main_menu(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("🪨 Rock Paper Scissors", callback_data="menu_rps")
    markup.add(btn1)
    bot.send_message(message.chat.id, "🎮 **Game Zone mein swagat hai!**\nKaunsa game khelna hai?", reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data == "menu_rps")
def rps_start(call):
    markup = types.InlineKeyboardMarkup(row_width=3)
    markup.add(
        types.InlineKeyboardButton("🪨 Rock", callback_data="rps_Rock"),
        types.InlineKeyboardButton("📄 Paper", callback_data="rps_Paper"),
        types.InlineKeyboardButton("✂️ Scissors", callback_data="rps_Scissors")
    )
    bot.edit_message_text("Apna move chuno:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("rps_"))
def rps_play(call):
    user_choice = call.data.split("_")[1]
    bot_choice = random.choice(["Rock", "Paper", "Scissors"])
    
    if user_choice == bot_choice:
        res = "Draw ho gaya! 🤝"
    elif (user_choice == "Rock" and bot_choice == "Scissors") or \
         (user_choice == "Paper" and bot_choice == "Rock") or \
         (user_choice == "Scissors" and bot_choice == "Paper"):
        res = "Tum jeet gaye! 🎉"
    else:
        res = "Main jeet gaya! 😎"
        
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔄 Dobara Khelo", callback_data="menu_rps"))
    markup.add(types.InlineKeyboardButton("🔙 Main Menu", callback_data="back_main"))
    
    bot.edit_message_text(
        f"Tumne chuna: {user_choice}\nMaine chuna: {bot_choice}\n\n**{res}**",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def back_to_main(call):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("🪨 Rock Paper Scissors", callback_data="menu_rps")
    markup.add(btn1)
    bot.edit_message_text("🎮 **Game Zone**\nKaunsa game khelna hai?", call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="Markdown")

keep_alive()
bot.infinity_polling()
  
