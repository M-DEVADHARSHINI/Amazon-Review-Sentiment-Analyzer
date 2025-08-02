import pandas as pd
import re
import string
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'\d+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return ' '.join(words)

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    df = df[['reviewText', 'overall']].dropna()
    df = df.rename(columns={'reviewText': 'Text', 'overall': 'Score'})
    df['Cleaned_Text'] = df['Text'].apply(clean_text)
    return df