#import the libraries
import pandas as pd
import matplotlib.pyplot as plt
#load the data
df = pd.read_csv("netflix_titles.csv")

#clean data
df = df.dropna(subset=("type","title","director","cast","country","date_added","release_year","duration"))
#========================================
# Movie Vs Show Counts
#========================================
type_counts = df["type"].value_counts()
plt.figure(figsize=(6,4))
#plot Bar chart
plt.bar(type_counts.index,type_counts.values,color=["skyblue","orange"])
plt.title("Number of Movies Vs TV shows on netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("Movies_VS_TVshows")
plt.show()

#=========================================
# Content Rating Analysis
#=========================================
rating_counts= df["rating"].value_counts()
plt.figure(figsize=(8,6))
#plot piechart
plt.pie(rating_counts,labels=rating_counts.index,autopct="%1.1f%%",startangle=90)
plt.title("Percentage Of Contant Rating")
plt.tight_layout()
plt.savefig("Contant_Rating_pie.png")
plt.show()

#=========================================
# Movie Duration Analysis
#=========================================
Movie_df = df[df["type"]=="Movie"].copy()
Movie_df["duration_int"] = Movie_df["duration"].str.replace("min","").astype(int)
#plot histogram
plt.figure(figsize=(8,6))
plt.hist(Movie_df["duration_int"],bins=30,color="purple",edgecolor="black")
plt.title("Distribution Of Movie Duration")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number Of Movies")
plt.tight_layout()
plt.savefig("Movie_Duration_histogram.png")
plt.show()

#=========================================
#  Analys Release Year Of Shows
#=========================================
Release_counts = df["release_year"].value_counts().sort_index()
plt.figure(figsize=(10,6))
# Plot scatter
plt.scatter(Release_counts.index,Release_counts.values,color="red")
plt.title("Release Year Vs Number Of Shows")
plt.xlabel("Release Year")
plt.ylabel("Number Of Shows")
plt.tight_layout()
plt.savefig("Realese_Year_scatter.png")
plt.show()

#==========================================
# Analys Top 10 countries By No. Of Shows
#==========================================
Country_counts = df["country"].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(Country_counts.index,Country_counts.values,color="teal")
plt.title("Top 10 Countries By Number Of Shows")
plt.xlabel("Number Of Shows")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("Top10_Countries.png")
plt.show()

#==========================================
# Analys Content by year (Movies and TV shows)
#==========================================
Content_by_year = df.groupby(["release_year","type"]).size().unstack().fillna(0)
#==========================================
#Create two subplots to compare movies and TV shows
#==========================================

fig,ax = plt.subplots(1,2,figsize=(12,5))

# 1st subplot : Movies
ax[0].plot(Content_by_year.index,Content_by_year["Movie"],color="blue")
ax[0].set_title("Movies Released Per Year")
ax[0].set_xlabel("Year")
ax[0].set_ylabel("Number Of Movies")

#2nd  subplot : TV Shows
ax[1].plot(Content_by_year.index,Content_by_year["TV Show"],color="red")
ax[1].set_title("TV Shows Released Per Year")
ax[1].set_xlabel("Year")
ax[1].set_ylabel("Number Of Movies")

#========================================
# Overall title for comparison
#========================================
fig.suptitle("Comparison Of Movies and TV shows Release Over Year")
plt.tight_layout()
plt.savefig("Movies_TV_Shows_Comparison.png")
plt.show()