#SET UP AND DATA PREPERATION

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

student_name = "Emmanuel B. Morris"
student_id = "TUPM-25-4170"

path = r"C:\Users\emmans laptop\Documents\lab 6 7 datasheet\spotify_top_1000_tracks.csv"
df = pd.read_csv(path)

# Data Cleaning: Extract year from mixed date formats
df['year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year
df['year'] = df['year'].fillna(df['release_date'].str[:4]).astype(int)

print("Setup Complete: Data loaded and prepared.")

#1 Identify Longest Tracks Functionality

# Student-specific parameters
color_bar = 'darkred'

# Calculations: Sort by duration (descending) and select top 10
top_10_longest = df.sort_values(by='duration_min', ascending=False).head(10)

# Output: Table
print("Top 10 Longest Tracks Table:")
display(top_10_longest[['track_name', 'artist', 'duration_min']])

# Output: Horizontal Bar Chart
plt.figure(figsize=(10, 6))
plt.barh(top_10_longest['track_name'], top_10_longest['duration_min'], color=color_bar)
plt.gca().invert_yaxis()  # Put the longest at the top

plt.title(f"{student_name} ({student_id})\nTop 10 Longest Tracks")
plt.xlabel('Duration (min)')
plt.ylabel('Track Name')
plt.tight_layout()
plt.show()

#2 Song Release Trend Functionality

# Student-specific parameters
color_bar = 'darkred'
color_line = 'teal'

# Calculations: Group by year and calculate cumulative sum
yearly_counts = df.groupby('year').size().reset_index(name='count')
yearly_counts['cumulative'] = yearly_counts['count'].cumsum()

# Output: Combined Bar and Line Chart
fig, ax1 = plt.subplots(figsize=(12, 6))

# Bar chart (Yearly counts)
ax1.bar(yearly_counts['year'], yearly_counts['count'], color=color_bar, alpha=0.7, label='Yearly Releases')
ax1.set_xlabel('Year')
ax1.set_ylabel('Number of Songs', color=color_bar)

# Line chart (Cumulative growth)
ax2 = ax1.twinx()
ax2.plot(yearly_counts['year'], yearly_counts['cumulative'], color=color_line, marker='o', markersize=4, label='Cumulative Total')
ax2.set_ylabel('Cumulative Total', color=color_line)

plt.title(f"{student_name} ({student_id})\nSong Release Trend & Cumulative Growth")
fig.tight_layout()
plt.show()