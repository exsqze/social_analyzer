from social_analyzer.core import SocialAnalyzer
from social_analyzer.plotting import SocialPlotter

analyzer = SocialAnalyzer('data/gaming_data.csv')
print("Data downloaded.")

plotter = SocialPlotter(analyzer.df)

print("drawing a graph of the distribution of likes...")
plotter.plot_likes_distribution()

print("drawing an activity graph...")
plotter.plot_activity_over_time()