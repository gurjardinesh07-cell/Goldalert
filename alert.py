import os
import requests
import yfinance as yf

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

MULTIPLIER = 2.0   # औसत से कितने गुना वॉल्यूम पर अलर्ट चाहिए
LOOKBACK = 20      # पिछली कितनी कैंडल का औसत लेना है

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

data = yf.download("GC=F", interval="5m", period="1d", progress=False)
vol = data["Volume"].squeeze().dropna()

if len(vol) > LOOKBACK + 1:
    avg = vol.iloc[-(LOOKBACK + 1):-1].mean()
    last = vol.iloc[-1]
    if avg > 0 and last > MULTIPLIER * avg:
        send(f"Gold volume spike! Last: {int(last)}, Avg: {int(avg)}")
