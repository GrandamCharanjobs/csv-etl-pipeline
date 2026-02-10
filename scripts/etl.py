import os
import pandas as pd
import sqlite3

# CONFIG
CSV_PATH = os.path.join("data", "netflix_titles.csv")  # Put your CSV here
DB_PATH = "data/netflix_pipeline.db"  # SQLite file will be created automatically

def extract_and_transform():
    df = pd.read_csv(CSV_PATH)
    
    # Keep key columns
    df = df[["show_id", "title", "type", "country", "date_added", 
             "release_year", "rating", "duration"]]
    
    # Clean data
    df["title"] = df["title"].fillna("Unknown").str.strip()
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("NR")
    df = df.drop_duplicates(subset=["show_id"])
    
    return df

def load_to_sqlite(df):
    # Connect to SQLite (creates file if it doesn't exist)
    conn = sqlite3.connect(DB_PATH)
    
    # Clear table and load fresh data
    df.to_sql("netflix_titles", conn, if_exists="replace", index=False)
    
    # Verify count
    count = pd.read_sql("SELECT COUNT(*) as row_count FROM netflix_titles", conn).iloc[0]["row_count"]
    conn.close()
    
    print(f"✅ Loaded {count} rows into SQLite database: {DB_PATH}")

def main():
    df = extract_and_transform()
    load_to_sqlite(df)
    print("🎉 ETL Pipeline Complete!")

if __name__ == "__main__":
    main()
