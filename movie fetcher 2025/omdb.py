import requests
import pandas as pd
import matplotlib.pyplot as plt


api_key=""
base="http://www.omdbapi.com/"

def fetch_searching(keyword="Heretics",year="2024",pages=3):
    movies=[]
    for page in range(1,pages+1):
        resp=requests.get(base,params={
            "apikey":api_key,"s":keyword,"type":"movie","y":year, "page":page
        }).json()
        print(f"Page {page} response: {resp}")
        if resp.get("Response")=="True":movies.extend(resp.get("Search",[]))
        else:break
    print(f"Total movies found: {len(movies)}")
    return movies
def fetch_details(imdb_id):
    resp=requests.get(base,params={
        "apikey":api_key,"i":imdb_id,
    }).json()
    print(f"Details for IMDb ID {imdb_id}: {resp}")
    if resp.get("Response")=="True":return resp
    return None

search_res=fetch_searching(keyword="Heretic",year="2024",pages=2)
if not search_res:
    print("No movies found for the given search criteria.")
else:
    
    details = [fetch_details(m["imdbID"]) for m in search_res if m]

   
    details = [d for d in details if d is not None]
    print(f"Valid movie details retrieved: {len(details)}")  

    if not details:
        print("No valid movie details retrieved.")
    else:
        
        for deets in details:
            deets.setdefault("Released", "N/A")
            deets.setdefault("Genre", "N/A")

       
        df = pd.DataFrame(details)
        print("DataFrame columns:", df.columns.tolist())
        
        df["Released_date"] = pd.to_datetime(df["Released"], errors="coerce")
        required_columns = ["Title", "Year", "Released", "Released_date", "Genre"]
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            print(f"Warning: The following columns are missing from the DataFrame: {missing_columns}")
        else:
            print(df[required_columns].head())
            

genre_series = df["Genre"].str.split(",").explode().str.strip()
genre_counts = genre_series.value_counts()
genre_counts.plot(kind="bar", figsize=(8,5), title="Movies by Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")
plt.show()
