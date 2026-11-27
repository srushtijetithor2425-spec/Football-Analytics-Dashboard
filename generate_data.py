
import pandas as pd

# New sample football player dataset
# Statistics are illustrative, not verified real-world data.

data = {
    "Player": [
        "Lionel Messi",
        "Cristiano Ronaldo",
        "Neymar Jr",
        "Lamine Yamal",
        "Pedri",
        "Rodrygo",
        "Raphinha",
        "Federico Valverde",
        "Jamal Musiala",
        "Florian Wirtz",
        "Victor Osimhen",
        "Cole Palmer",
        "Martin Odegaard",
        "Alexander Isak",
        "Khvicha Kvaratskhelia"
    ],

    "Team": [
        "Inter Miami",
        "Al Nassr",
        "Santos",
        "Barcelona",
        "Barcelona",
        "Real Madrid",
        "Barcelona",
        "Real Madrid",
        "Bayern Munich",
        "Liverpool",
        "Galatasaray",
        "Chelsea",
        "Arsenal",
        "Liverpool",
        "Paris Saint-Germain"
    ],

    "Position": [
        "Forward", "Forward", "Forward", "Forward", "Midfielder",
        "Forward", "Forward", "Midfielder", "Midfielder",
        "Midfielder", "Forward", "Midfielder", "Midfielder",
        "Forward", "Forward"
    ],

    "Matches": [
        28, 25, 22, 30, 27, 29, 28, 31, 26, 30,
        24, 29, 27, 25, 28
    ],

    "Goals": [
        22, 20, 12, 15, 5, 13, 18, 8, 14, 16,
        17, 21, 7, 19, 11
    ],

    "Assists": [
        14, 5, 9, 12, 10, 8, 10, 7, 9, 11,
        3, 10, 12, 4, 8
    ],

    "Pass_Accuracy": [
        85, 78, 82, 84, 91, 86, 80, 89, 88, 87,
        72, 83, 90, 74, 81
    ],

    "Rating": [
        8.9, 8.2, 8.1, 8.7, 8.4, 8.2, 8.5, 8.3,
        8.6, 8.5, 8.0, 8.8, 8.4, 8.1, 8.2
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Generate CSV file
df.to_csv("football_players.csv", index=False)

print("New football dataset generated successfully!")
print("\nPlayer Dataset:")
print(df.to_string(index=False))

print("\nTotal Players:", len(df))
print("Total Goals:", df["Goals"].sum())
print("Total Assists:", df["Assists"].sum())
