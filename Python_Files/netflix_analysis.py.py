#print("Netflix User Behavior Analysis Project Started")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------
# LOAD DATASET
# -----------------------------------

df = pd.read_csv(
    r"c:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Dataset\netflix_data.csv.csv"
)

print("DATASET LOADED SUCCESSFULLY")

# -----------------------------------
# CLEAN COLUMN NAMES
# -----------------------------------

df.columns = df.columns.str.strip()

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# -----------------------------------
# DISPLAY FIRST 5 ROWS
# -----------------------------------

print("\nFIRST 5 ROWS:")
print(df.head())

# -----------------------------------
# DATASET SHAPE
# -----------------------------------

print("\nDATASET SHAPE:")
print(df.shape)

# -----------------------------------
# MISSING VALUES BEFORE CLEANING
# -----------------------------------

print("\nMISSING VALUES BEFORE CLEANING:")
print(df.isnull().sum())

# -----------------------------------
# REMOVE DUPLICATES
# -----------------------------------

df = df.drop_duplicates()

print("\nDUPLICATE ROWS REMOVED")

# -----------------------------------
# HANDLE MISSING VALUES
# -----------------------------------

# Fill missing director names
if 'director' in df.columns:
    df['director'] = df['director'].fillna("Unknown")

# Fill missing cast names
if 'cast' in df.columns:
    df['cast'] = df['cast'].fillna("Not Available")

# Fill missing country
if 'country' in df.columns:
    df['country'] = df['country'].fillna("Unknown")

# Fill missing rating
if 'rating' in df.columns:
    df['rating'] = df['rating'].fillna("Not Rated")

# -----------------------------------
# CONVERT DATE COLUMN
# -----------------------------------

if 'date_added' in df.columns:

    df['date_added'] = pd.to_datetime(
        df['date_added'],
        errors='coerce'
    )

print("\nDATE COLUMN CONVERTED SUCCESSFULLY")

# -----------------------------------
# CREATE NEW COLUMNS
# -----------------------------------

if 'date_added' in df.columns:

    # Year Added
    df['year_added'] = df['date_added'].dt.year

    # Month Added
    df['month_added'] = df['date_added'].dt.month_name()

    # Day Added
    df['day_added'] = df['date_added'].dt.day

print("\nNEW COLUMNS CREATED SUCCESSFULLY")

# -----------------------------------
# MISSING VALUES AFTER CLEANING
# -----------------------------------

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# -----------------------------------
# DATA TYPES
# -----------------------------------

print("\nDATA TYPES:")
print(df.dtypes)

# -----------------------------------
# FINAL DATASET SHAPE
# -----------------------------------

print("\nFINAL DATASET SHAPE:")
print(df.shape)

# -----------------------------------
# SAVE CLEANED DATASET
# -----------------------------------

df.to_csv(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Dataset\netflix_cleaned.csv",
    index=False
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")

# -----------------------------------
# EXPLORATORY DATA ANALYSIS (EDA)
# -----------------------------------

print("\n========== NETFLIX EDA ==========")

# -----------------------------------
# MOVIES VS TV SHOWS
# -----------------------------------

print("\nMOVIES VS TV SHOWS:")

type_counts = df['type'].value_counts()

print(type_counts)

# -----------------------------------
# TOP 10 COUNTRIES
# -----------------------------------

print("\nTOP 10 COUNTRIES:")

top_countries = df['country'].value_counts().head(10)

print(top_countries)

# -----------------------------------
# TOP RATINGS
# -----------------------------------

print("\nTOP CONTENT RATINGS:")

top_ratings = df['rating'].value_counts().head(10)

print(top_ratings)

# -----------------------------------
# CONTENT RELEASED BY YEAR
# -----------------------------------

print("\nCONTENT RELEASED BY YEAR:")

release_years = df['release_year'].value_counts().sort_index()

print(release_years)

# -----------------------------------
# MOST COMMON GENRES
# -----------------------------------

print("\nMOST COMMON GENRES:")

genres = df['listed_in'].str.split(',', expand=True).stack()

top_genres = genres.value_counts().head(10)

print(top_genres)

# -----------------------------------
# MOST FREQUENT DIRECTORS
# -----------------------------------

print("\nTOP DIRECTORS:")

top_directors = df['director'].value_counts().head(10)

print(top_directors)

# -----------------------------------
# MOST FREQUENT ACTORS
# -----------------------------------

print("\nTOP ACTORS:")

actors = df['cast'].str.split(',', expand=True).stack()

top_actors = actors.value_counts().head(10)

print(top_actors)

# -----------------------------------
# DATA VISUALIZATION
# -----------------------------------

print("\n========== DATA VISUALIZATION ==========")

import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set(style="darkgrid")

# -----------------------------------
# 1. MOVIES VS TV SHOWS PIE CHART
# -----------------------------------

type_counts = df['type'].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    type_counts,
    labels=type_counts.index,
    autopct='%1.1f%%'
)

plt.title("Movies vs TV Shows on Netflix")

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\movies_vs_tvshows.png"
)

plt.show()

# -----------------------------------
# 2. TOP 10 GENRES BAR CHART
# -----------------------------------

genres = df['listed_in'].str.split(',', expand=True).stack()

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")

plt.xlabel("Count")
plt.ylabel("Genres")

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\top_genres.png"
)

plt.show()

# -----------------------------------
# 3. TOP CONTENT RATINGS
# -----------------------------------

top_ratings = df['rating'].value_counts().head(10)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_ratings.index,
    y=top_ratings.values
)

plt.title("Top Netflix Ratings")

plt.xlabel("Ratings")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\ratings_distribution.png"
)

plt.show()

# -----------------------------------
# 4. CONTENT RELEASE TREND
# -----------------------------------

release_trend = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(14,6))

plt.plot(
    release_trend.index,
    release_trend.values
)

plt.title("Netflix Content Release Trend")

plt.xlabel("Release Year")
plt.ylabel("Number of Shows")

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\release_trend.png"
)

plt.show()

# -----------------------------------
# 5. TOP 10 COUNTRIES
# -----------------------------------

top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries Producing Netflix Content")

plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\top_countries.png"
)

plt.show()

# ----------------------------------
# 6. HEATMAP CORRELATION
# ----------------------------------

numeric_df = df.select_dtypes(include=['int64', 'float64'])

# Correlation Matrix
corr_matrix = numeric_df.corr()

plt.figure(figsize=(10, 6))

sns.heatmap(
    corr_matrix,
    annot=True,               # Show correlation values
    fmt=".2f",                # Display only 2 decimal places
    cmap="RdYlBu_r",          # Professional color palette
    linewidths=1.5,           # Cell borders
    linecolor="white",
    square=True,              # Square cells
    cbar_kws={"label": "Correlation Coefficient"},
    annot_kws={
        "size": 11,
        "weight": "bold",
        "color": "black"
    },
    vmin=-1,
    vmax=1
)

plt.title(
    "Netflix Dataset Correlation Heatmap",
    fontsize=18,
    fontweight="bold",
    pad=20
)

plt.xticks(rotation=30, ha='right', fontsize=11)
plt.yticks(rotation=0, fontsize=11)

plt.tight_layout()

plt.savefig(
    r"C:\Users\admin\Documents\Netflix_User_Behavior_Analysis\Screenshots\correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nALL CHARTS SAVED SUCCESSFULLY")

# -----------------------------------
# ADVANCED ANALYSIS & INSIGHTS
# -----------------------------------

print("\n========== ADVANCED ANALYSIS ==========")

# -----------------------------------
# MOVIES VS TV SHOWS PERCENTAGE
# -----------------------------------

print("\nMOVIES VS TV SHOWS PERCENTAGE:")

type_percentage = (
    df['type']
    .value_counts(normalize=True) * 100
)

print(type_percentage)

# -----------------------------------
# MOST COMMON CONTENT RATING
# -----------------------------------

print("\nMOST COMMON CONTENT RATING:")

most_common_rating = df['rating'].mode()[0]

print(most_common_rating)

# -----------------------------------
# YEAR WITH HIGHEST CONTENT RELEASE
# -----------------------------------

print("\nYEAR WITH HIGHEST CONTENT RELEASE:")

top_year = df['release_year'].value_counts().idxmax()

print(top_year)

# -----------------------------------
# MOST POPULAR GENRE
# -----------------------------------

print("\nMOST POPULAR GENRE:")

genres = df['listed_in'].str.split(',', expand=True).stack()

most_popular_genre = genres.value_counts().idxmax()

print(most_popular_genre)

# -----------------------------------
# COUNTRY WITH MOST CONTENT
# -----------------------------------

print("\nCOUNTRY WITH MOST CONTENT:")

top_country = df['country'].value_counts().idxmax()

print(top_country)

# -----------------------------------
# LONGEST MOVIE DURATION
# -----------------------------------

print("\nLONGEST MOVIE DURATION:")

movie_df = df[df['type'] == 'Movie'].copy()

movie_df['duration_int'] = (
    movie_df['duration']
    .str.replace(' min', '', regex=False)
)

movie_df['duration_int'] = pd.to_numeric(
    movie_df['duration_int'],
    errors='coerce'
)

longest_movie = movie_df.loc[
    movie_df['duration_int'].idxmax()
]

print(longest_movie[['title', 'duration']])

# -----------------------------------
# TV SHOWS WITH MOST SEASONS
# -----------------------------------

print("\nTV SHOW WITH MOST SEASONS:")

tv_df = df[df['type'] == 'TV Show'].copy()

tv_df['season_count'] = (
    tv_df['duration']
    .str.replace(' Seasons', '', regex=False)
    .str.replace(' Season', '', regex=False)
)

tv_df['season_count'] = pd.to_numeric(
    tv_df['season_count'],
    errors='coerce'
)

top_show = tv_df.loc[
    tv_df['season_count'].idxmax()
]

print(top_show[['title', 'duration']])

# -----------------------------------
# CONTENT ADDED YEARLY
# -----------------------------------

print("\nCONTENT ADDED YEARLY:")

content_added = df['year_added'].value_counts().sort_index()

print(content_added)

# -----------------------------------
# INSIGHT SUMMARY
# -----------------------------------

print("\n========== BUSINESS INSIGHTS ==========")

print("1. Netflix contains more Movies or TV Shows depending on the dataset distribution.")

print("2. Certain genres dominate Netflix content.")

print("3. Some countries contribute significantly more content.")

print("4. Netflix content growth increased rapidly in recent years.")

print("5. Viewer-focused ratings such as TV-MA and TV-14 appear frequently.")

print("6. Long-duration movies and multi-season TV shows attract audience engagement.")
