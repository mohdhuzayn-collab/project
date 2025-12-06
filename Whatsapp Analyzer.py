import re
import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
import emoji  # Install with: pip install emoji
def parse_chat(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = f.readlines()
    except FileNotFoundError:
        print("Error: File not found. Check the path.")
        return pd.DataFrame()  # Return empty DataFrame

    messages = []
    # Updated pattern for 24-hour time (no am/pm)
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
        print("No data to analyze.")
        return

    print("\n========== BASIC STATS ==========")
    print("Total Messages:", len(df))
    print("Total Participants:", df['Author'].nunique())
    print("\nMessages per participant:\n", df['Author'].value_counts())

    # Word Count
    df['WordCount'] = df['Message'].apply(lambda x: len(str(x).split()))
    print("\nAverage Words per Message:", round(df['WordCount'].mean(), 2))

    # Most used words (excluding common stopwords)
    all_words = " ".join(df["Message"]).lower().split()
    # Simple stopwords list (expand as needed)
    stopwords = set(["the", "and", "is", "in", "to", "of", "a", "that", "it", "with", "as", "for", "was", "on", "are", "be", "this", "have", "or", "by", "at", "an"])
    filtered_words = [w for w in all_words if w not in stopwords and len(w) > 2]
    common_words = Counter(filtered_words).most_common(10)
    print("\nMost Common Words (excluding stopwords):", common_words)

    # Emoji Count using emoji library
    all_text = " ".join(df["Message"])
    emojis = [c for c in all_text if emoji.is_emoji(c)]
    print("\nTotal Emojis Used:", len(emojis))

def plot_activity(df):
    if df.empty:
        return

    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')  # Handle date errors
    messages_per_day = df.groupby(df['Date'].dt.date).size()

    plt.figure(figsize=(10,4))
    plt.plot(messages_per_day)
    plt.title("Messages per Day")
    plt.xlabel("Date")
    plt.ylabel("Messages")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Run
filepath = input("Enter the path to your WhatsApp chat .txt file: ")
df = parse_chat(filepath)
analyze_chat(df)
plot_activity(df)
