from src.data_loader import get_stock_data
from src.indicators import add_indicators
from src.strategy import generate_signal

# Veriyi çek
data = get_stock_data("AAPL")

# Göstergeleri ekle
data = add_indicators(data)

# Sinyal üret
signal = generate_signal(data)

# Son verileri göster
print(data[["Close", "EMA20", "RSI", "MACD", "MACD_SIGNAL"]].tail())

# Kararı yazdır
print("\n==========================")
print("SİNYAL:", signal)
print("==========================")