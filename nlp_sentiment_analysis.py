import pandas as pd
import string
from textblob import TextBlob

# Load the CSV dataset
df = pd.read_csv("reviews.csv")

# Function to clean text data
def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text

# Apply text cleaning
df["cleaned_review"] = df["review"].apply(clean_text)

# Function to calculate sentiment score
def get_sentiment_score(text):
    return TextBlob(text).sentiment.polarity

# Function to label sentiment
def get_sentiment_label(score):
    if score > 0.1:
        return "Positive"
    elif score < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Calculate sentiment scores
df["sentiment_score"] = df["cleaned_review"].apply(get_sentiment_score)

# Create sentiment labels
df["sentiment_label"] = df["sentiment_score"].apply(get_sentiment_label)

# Print final dataset
print(df)

# Print final statistics
print("\nSentiment Statistics:")
print(df["sentiment_label"].value_counts())

# Save the result as a new CSV file
df.to_csv("reviews_with_sentiment.csv", index=False)

print("\nAnalysis completed. Output saved as reviews_with_sentiment.csv")