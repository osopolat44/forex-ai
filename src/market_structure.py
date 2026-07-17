import pandas as pd


def find_swing_high(data):

    swing_highs = []

    for i in range(2, len(data) - 2):

        if (
            data["High"][i] > data["High"][i - 1]
            and data["High"][i] > data["High"][i - 2]
            and data["High"][i] > data["High"][i + 1]
            and data["High"][i] > data["High"][i + 2]
        ):

            swing_highs.append(
                {
                    "index": i,
                    "price": data["High"][i],
                }
            )

    return swing_highs


def find_swing_low(data):

    swing_lows = []

    for i in range(2, len(data) - 2):

        if (
            data["Low"][i] < data["Low"][i - 1]
            and data["Low"][i] < data["Low"][i - 2]
            and data["Low"][i] < data["Low"][i + 1]
            and data["Low"][i] < data["Low"][i + 2]
        ):

            swing_lows.append(
                {
                    "index": i,
                    "price": data["Low"][i],
                }
            )

    return swing_lows


def detect_market_structure(swing_highs, swing_lows):

    market_structure = []

    # Higher High ve Lower High kontrolü
    for i in range(1, len(swing_highs)):

        previous_high = swing_highs[i - 1]["price"]
        current_high = swing_highs[i]["price"]

        if is_higher_high(previous_high, current_high):
            market_structure.append("HH")

        elif is_lower_high(previous_high, current_high):
            market_structure.append("LH")

    # Higher Low ve Lower Low kontrolü
    for i in range(1, len(swing_lows)):

        previous_low = swing_lows[i - 1]["price"]
        current_low = swing_lows[i]["price"]

        if is_higher_low(previous_low, current_low):
            market_structure.append("HL")

        elif is_lower_low(previous_low, current_low):
            market_structure.append("LL")

    return market_structure


def detect_trend(market_structure):

    if "HH" in market_structure and "HL" in market_structure:
        return "BULLISH"

    elif "LH" in market_structure and "LL" in market_structure:
        return "BEARISH"

    else:
        return "SIDEWAYS"


def detect_bos():
    pass


def detect_choch():
    pass


def is_higher_high(previous_high, current_high):

    return current_high > previous_high


def is_higher_low(previous_low, current_low):

    return current_low > previous_low


def is_lower_high(previous_high, current_high):

    return current_high < previous_high


def is_lower_low(previous_low, current_low):

    return current_low < previous_low