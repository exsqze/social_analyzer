import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class SocialPlotter:
    def __init__(self, df):
        self.df = df
        sns.set_theme(style="whitegrid")

    def plot_total_likes(self):
        plt.figure(figsize=(10, 6))
        data = self.df.groupby('game')['likes'].sum().sort_values(ascending=False).reset_index()
        sns.barplot(data=data, x='game', y='likes', palette='viridis')
        plt.title('Which game gathered the most likes?', fontsize=16)
        plt.xlabel('Game')
        plt.ylabel('Total Likes')
        plt.tight_layout()
        plt.show()

    def plot_likes_distribution(self):
        plt.figure(figsize=(12, 6))
        sns.boxplot(data=self.df, x='game', y='likes', palette='coolwarm')
        plt.title('Likes Distribution (Stability Analysis)', fontsize=16)
        plt.xlabel('Game')
        plt.ylabel('Likes Count')
        plt.tight_layout()
        plt.show()

    def plot_activity_over_time(self):
        plt.figure(figsize=(12, 6))
        activity = self.df.groupby(['date', 'game']).size().reset_index(name='counts')
        sns.lineplot(data=activity, x='date', y='counts', hue='game', marker='o')
        plt.title('Activity over time', fontsize=16)
        plt.xlabel('Date')
        plt.ylabel('Posts Count')
        plt.tight_layout()
        plt.show()

    def plot_sentiment_impact(self):
        plt.figure(figsize=(10, 6))
        data = self.df.groupby('sentiment')['likes'].mean().reset_index()
        
        colors = {'Positive': '#2ecc71', 'Negative': '#e74c3c', 'Neutral': '#95a5a6'}
        
        sns.barplot(data=data, x='sentiment', y='likes', palette=colors)
        
        plt.title('What gets more likes: Wins or Losses?', fontsize=16)
        plt.xlabel('Sentiment')
        plt.ylabel('Average Likes')
        plt.tight_layout()
        plt.show()