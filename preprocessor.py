import pandas as pd

def preprocess():
    # Read datasets
    df = pd.read_csv("athlete_events.csv.zip")
    region_df = pd.read_csv("noc_regions.csv")

    # Check columns
    print("DF Columns:")
    print(df.columns.tolist())

    print("Region DF Columns:")
    print(region_df.columns.tolist())

    # Filter Summer Olympics
    df = df[df["Season"] == "Summer"]

    # Before Merge
    print("Before Merge:")
    print(df.columns.tolist())

    # Merge only ONCE
    df = pd.merge(df, region_df, on="NOC", how="left")

    # After Merge
    print("After Merge:")
    print(df.columns.tolist())

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # One Hot Encoding
    df = pd.concat([df, pd.get_dummies(df["Medal"])], axis=1)

    return df


if __name__ == "__main__":
    df = preprocess()
    print(df.head())
    print(df.columns.tolist())