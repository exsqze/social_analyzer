import pandas as pd
import re

class SocialAnalyzer:
    def __init__(self, filepath):
        """
        Class initialization. file path: path to the csv file
        """
        try:
            self.df = pd.read_csv(filepath)
            self._preprocess()
            self._analyze_sentiment() # <--- ВАЖЛИВО: Запускаємо аналіз настроїв при старті
            print(f"File uploaded successfully. Found {len(self.df)} records.")
        except FileNotFoundError:
            print(f"Error: File {filepath} not founded.")
            raise
        except Exception as e:
            print(f"Error while reading CSV: {e}")
            raise

    def _preprocess(self):
        """Internal method: clear data, retrieve game name AND player name"""
        self.df['date'] = pd.to_datetime(self.df['date'])
        
        # 1. Extract game name
        self.df['game'] = self.df['text'].str.extract(r'\[(.*?)\]')
        
        # 2. Create clear text without game name
        self.df['clean_text'] = self.df['text'].str.replace(r'\[.*?\]\s*', '', regex=True)

        # 3. Extract Player Name
        self.df['player'] = self.df['clean_text'].apply(lambda x: str(x).split()[0].replace(':', ''))

    def _analyze_sentiment(self):
        """Determines the sentiment of the post based on keywords"""
        positive_words = ['legendary', 'perfect', 'insane', 'clean', 'masterclass', 
                          'won', 'secured', 'dominated', 'beautiful', 'god']
        negative_words = ['painful', 'disaster', 'suffering', 'bad', 'worst', 
                          'failed', 'missed', 'choked', 'lost', 'terrible']

        def get_sentiment(text):
            text_lower = str(text).lower()
            if any(word in text_lower for word in positive_words):
                return 'Positive'
            elif any(word in text_lower for word in negative_words):
                return 'Negative'
            else:
                return 'Neutral'

        self.df['sentiment'] = self.df['clean_text'].apply(get_sentiment)

    def get_basic_stats(self):
        """Returns general statistics"""
        return {
            'total_posts': len(self.df),
            'unique_games': self.df['game'].nunique(),
            'unique_players': self.df['player'].nunique(),
            'total_likes': self.df['likes'].sum(),
            'avg_likes': round(self.df['likes'].mean(), 2)
        }

    def get_likes_by_game(self):
        """Groups data by games"""
        stats = self.df.groupby('game')['likes'].agg(['count', 'mean', 'sum'])
        stats['mean'] = stats['mean'].round(1)
        return stats.sort_values(by='mean', ascending=False)

    def get_top_posts(self, n=5):
        """Returns the top N posts by likes."""
        return self.df.sort_values(by='likes', ascending=False).head(n)

    def get_top_players(self, n=5):
        """Returns top players based on average likes."""
        stats = self.df.groupby(['player', 'game'])['likes'].agg(['count', 'mean'])
        return stats.sort_values(by='mean', ascending=False).head(n)

    def get_sentiment_stats(self):
        """Returns statistics: which mood gathers more likes"""
        return self.df.groupby('sentiment')['likes'].mean().round(1).sort_values(ascending=False)
    
    def search_news(self, month, day=None, limit=10):
        """
        Searches for news by date.
        :param month: month number (int)
        :param day: day number (int, optional)
        :param limit: how many news to show (top)
        """
        # Creating a filter by month
        mask = (self.df['date'].dt.month == month)
        
        if day is not None:
            mask = mask & (self.df['date'].dt.day == day)
            
        result = self.df[mask].sort_values(by='likes', ascending=False).head(limit)
        
        return result
        
    def get_available_months(self):
        """Helper method: shows which months are in the database"""
        return sorted(self.df['date'].dt.month.unique())