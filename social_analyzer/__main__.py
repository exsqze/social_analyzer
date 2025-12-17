import sys
import os

# Add dir in path
sys.path.append(os.getcwd())

from social_analyzer.core import SocialAnalyzer
from social_analyzer.plotting import SocialPlotter

def print_menu():
    print("\n" + "="*30)
    print("SOCIAL ANALYZER v1.0")
    print("="*30)
    print("1. Show general statistics")
    print("2. Show TOP 5 posts")
    print("3. Graph: Total Likes (Bar)")
    print("4. Graph: Like Distribution (Box)")
    print("5. Graph: Dynamics over time (Line)")
    print("6. Hype vs Toxic Analysis (Sentiment)")
    print("-" * 30)
    print("7. Show Top Players (MVP)")
    print("8. Search News by Date")
    print("-" * 30)
    print("0. Exit")
    print("="*30)

def main():
    # path
    file_path = 'data/gaming_data.csv'
    
    print(f"Loading data from: {file_path}")
    
    try:
        # initialization
        analyzer = SocialAnalyzer(file_path)
        plotter = SocialPlotter(analyzer.df)
    except FileNotFoundError:
        print("File not found. Run the generator first.")
        return
    except Exception as e:
        print(f"Error: {e}")
        return

    while True:
        print_menu()
        choice = input("Your choice: ")

        if choice == '1':
            stats = analyzer.get_likes_by_game()
            print("\n--- Game statistics ---")
            print(stats)
            
        elif choice == '2':
            top = analyzer.get_top_posts()
            print("\n--- TOP 5 Most Popular Posts ---")
            # beautiful output with .rstrip('.') to remove trailing dots
            for i, row in top.iterrows():
                print(f"[{row['game']}] {row['likes']} likes | {row['clean_text'].rstrip('.')}")

        elif choice == '3':
            print("Drawing a graph of total likes...")
            plotter.plot_total_likes()
            
        elif choice == '4':
            print("Drawing a boxplot...")
            plotter.plot_likes_distribution()
            
        elif choice == '5':
            print("Drawing an activity graph...")
            plotter.plot_activity_over_time()

        elif choice == '6':
            print("\n--- SENTIMENT ANALYSIS ---")
            stats = analyzer.get_sentiment_stats()
            print("Average likes by mood:")
            print(stats)
            print("\nDrawing sentiment graph...")
            plotter.plot_sentiment_impact()

        # NEW MVP SECTION
        elif choice == '7':
            print("\n--- 🏆 TOP PLAYERS (MVP) ---")
            # Get top 10 players
            top_players = analyzer.get_top_players(10)
            
            # Print table header
            print(f"{'Player':<15} | {'Game':<10} | {'Posts':<5} | {'Avg Likes'}")
            print("-" * 50)
            
            # Print rows
            for (player, game), row in top_players.iterrows():
                print(f"{player:<15} | {game:<10} | {int(row['count']):<5} | {row['mean']:.1f}")

        elif choice == '8':
            print("\n--- NEWS SEARCH ---")
            
            # markdown
            available = analyzer.get_available_months()
            print("Available months in dataset: (9), (10), (11), (12)")
            
            date_input = input("Enter Month (e.g. '10') or Date (e.g. '10-15'): ")
            
            try:
                if '-' in date_input:
                    parts = date_input.split('-')
                    month = int(parts[0])
                    day = int(parts[1])
                    
                    print(f"Searching top news for date: {month}-{day}...")
                    results = analyzer.search_news(month, day)
                    
                else:
                    # just month
                    month = int(date_input)
                    print(f"Searching top news for month: {month}...")
                    results = analyzer.search_news(month)
                
                # RESULTS OUTPUT
                if not results.empty:
                    print(f"\nFound {len(results)} posts:")
                    for i, row in results.iterrows():
                        date_str = row['date'].strftime('%Y-%m-%d')
                        print(f"{date_str} | {row['likes']} likes")
                        print(f"   [{row['game']}] {row['clean_text'].rstrip('.')}")
                        print("-" * 40)
                else:
                    print("No news found for this date.")
                    
            except ValueError:
                print("Invalid format! Use numbers (e.g., '9' or '9-25').")

        # -----------------------

        elif choice == '0':
            print("Goodbye")
            break
        else:
            print("Wrong choice, try again.")

if __name__ == "__main__":
    main()