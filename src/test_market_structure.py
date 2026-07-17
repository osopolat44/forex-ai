import pandas as pd

from market_structure import (
    find_swing_high,
    find_swing_low,
    detect_market_structure
)


# Örnek mum verileri
data = pd.DataFrame({

    "High": [150, 155, 170, 160, 158, 175, 165, 180, 170],
    "Low": [140, 135, 145, 130, 132, 140, 125, 145, 138]

})


# Swing High noktalarını bul
swing_highs = find_swing_high(data)

# Swing Low noktalarını bul
swing_lows = find_swing_low(data)

# Market Structure tespiti
market_structure = detect_market_structure(
    swing_highs,
    swing_lows
)

# Sonuçları ekrana yazdır
print("\nSwing High:")
print(swing_highs)

print("\nSwing Low:")
print(swing_lows)

print("\nMarket Structure:")
print(market_structure)