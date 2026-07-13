def generate_signal(data):
    rsi = data["RSI"].iloc[-1]
    close = data["Close"].iloc[-1]
    ema20 = data["EMA20"].iloc[-1]

    if rsi < 30 and close > ema20:
        return "🟢 AL"

    elif rsi > 70 and close < ema20:
        return "🔴 SAT"

    else:
        return "🟡 BEKLE"