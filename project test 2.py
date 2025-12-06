import re
import pandas as pd
from collections import Counter

def parse_chat(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        data = f.readlines()

    messages = []

    # Correct pattern for your WhatsApp format
    pattern = r'^\[(\d{1,2}/\d{1,2}/\d{2}), (\d{1,2}:\d{2}:\d{2}\s?[APap][Mm])\] ([^:]+): (.*)'

    for line in data:
        match = re.match(pattern, line)
        if match:
            date, time, author, message = match.groups()
            messages.append([date, time, author, message])

    df = pd.DataFrame(messages, columns=["Date", "Time", "Author", "Message"])
    return df


def analyze_chat(df):
    if df.empty:
        print("No data to analyse — format mismatch or empty file.")
        return

    print("\n===== BASIC STATS =====\n")

    print("Total Messages:", len(df))

    print("\nMessages Per Person:")
    print(df["Author"].value_counts())

    print("\nMost Active Dates:")
    print(df["Date"].value_counts().head())

    all_words = " ".join(df["Message"]).lower().split()
    print("\nMost Common Words:")
    print(Counter(all_words).most_common(10))


# 🔥 PUT YOUR PATH HERE
filepath = r"C:\Users\mohdh\OneDrive\Desktop\project\chat.txt.txt"

df = parse_chat(filepath)
analyze_chat(df)
