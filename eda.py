import matplotlib.pyplot as plt
from wordcloud import WordCloud

def plot_score_distribution(df):
    fig, ax = plt.subplots()
    df['Score'].value_counts().sort_index().plot(kind='bar', ax=ax, color='skyblue')
    ax.set_title("Review Score Distribution")
    ax.set_xlabel("Score")
    ax.set_ylabel("Count")
    return fig

def plot_review_length(df):
    fig, ax = plt.subplots()
    df['Review_Length'] = df['Text'].apply(lambda x: len(str(x).split()))
    df['Review_Length'].plot.hist(ax=ax, bins=30, color='orange')
    ax.set_title("Review Length Distribution")
    ax.set_xlabel("Word Count")
    return fig

def generate_wordcloud(df):
    text = " ".join(df['Cleaned_Text'])
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    return fig