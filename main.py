import sqlite3
import re
import threading
from datetime import datetime, time
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = os.environ.get("TOKEN")
KATEGORI_MASUK = ["gaji"]
KATEGORI_KELUAR = ["ongkos", "uang rokok", "makan", "belanja", "kost"]
SEMUA_KATEGORI = KATEGORI_MASUK + KATEGORI_KELUAR

app_flask = Flask(__name__)
@app_flask.route('/')
def home():
    return "Bot uang Bos jalan!"
def run_flask():
    port = int(os.environ.get("PORT", 8000))
    app_flask.run(host='0.0.0.0', port=port)

db = sqlite3.connect("uang.db", check_same_thread=False)
db.execute("""
CREATE TABLE IF NOT EXISTS transaksi (
    id INTEGER PRIMARY KEY AUTOINCREMENT
