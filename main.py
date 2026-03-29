import pandas as pd
import yfinance as yf

stocks = ["RELIANCE.NS","TCS.NS","INFY.NS","HDFCBANK.NS"]

def get_data(stock):
    t = yf.Ticker(stock)
    d = t.history(period="1d")

    if d.empty:
        return None

    price = d["Close"].iloc[-1]
    high = d["High"].iloc[-1]
    low = d["Low"].iloc[-1]

    return price, high, low

rows = []

for s in stocks:
    data = get_data(s)
    if not data:
        continue

    price, high, low = data

    # dummy fundamentals (later upgrade)
    roe, roce, debt, pe, face = 20, 25, 0.5, 30, 10

    score = (roe*1.5) + (roce*1.2) - (debt*10)

    if score > 40:
        signal = "BUY"
    elif score > 25:
        signal = "WATCH"
    else:
        signal = "SELL"

    rows.append({
        "Stock Name": s,
        "Price": round(price,2),
        "High Price": round(high,2),
        "Low Price": round(low,2),
        "Face Value": face,
        "ROE": roe,
        "ROCE": roce,
        "Debt": debt,
        "P/E": pe,
        "Score": round(score,2),
        "Signal": signal
    })

df = pd.DataFrame(rows)
df.to_csv("data.csv", index=False)

print("CSV updated")