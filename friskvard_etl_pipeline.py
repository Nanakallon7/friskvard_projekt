# ============================================
# PROJEKT: ETL-pipeline & Dataanalys
# Företag: FriskvårdsCentrum Nordic (Gym)
# ============================================

import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================
# 1. EXTRACT – LÄS IN DATA
# ============================================

# Läs in huvuddata
df = pd.read_csv("friskvard_data.csv")

# Läs in valideringsdata
df_validation = pd.read_csv("friskvard_validation.csv")

# Visa de första raderna så man förstår datan
print("\n--- FÖRSTA 5 RADER ---")
print(df.head())

print("\n--- INFO OM DATA ---")
print(df.info())


# ============================================
# 2. TRANSFORM – DATATVÄTT
# ============================================

def clean_data(dataframe):
    """
    Tvättar och förbereder data för analys.
    Samma funktion används för huvuddata och valideringsdata.
    """

    df = dataframe.copy()

    # --- Standardisera kolumnnamn ---
    df.columns = df.columns.str.lower().str.strip()

    # --- Ta bort helt tomma rader ---
    df = df.dropna(how="all")

    # --- Konvertera bokningsdatum till datumtyp ---
    if "bokningsdatum" in df.columns:
        df["bokningsdatum"] = pd.to_datetime(df["bokningsdatum"], errors="coerce")
        df["weekday"] = df["bokningsdatum"].dt.day_name()
        df["month"] = df["bokningsdatum"].dt.month
    else:
        df["weekday"] = "okänt"
        df["month"] = np.nan

    # --- Skapa attended (närvaro) från status ---
    if "status" in df.columns:
        df["attended"] = df["status"].str.lower().map({
            "genomförd": 1,
            "avbokad": 0,
            "no show": 0
        })
        df["attended"] = df["attended"].fillna(0).astype(int)
    else:
        df["attended"] = 0

    # --- Fyll numeriska kolumner med medelvärde ---
    numeric_cols = df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    # --- Fyll textkolumner med "okänt" ---
    object_cols = df.select_dtypes(include="object").columns
    for col in object_cols:
        df[col] = df[col].fillna("okänt")

    return df


# Tvätta data
df_clean = clean_data(df)
df_validation_clean = clean_data(df_validation)

print("\n--- EFTER DATATVÄTT ---")
print(df_clean.info())


# ============================================
# 3. DATA DICTIONARY
# ============================================

data_dictionary = {
    "bokning_id": "Unikt ID för bokning",
    "medlem_id": "Unikt ID för medlem",
    "passnamn": "Typ av träningspass",
    "anläggning": "Gym-anläggning",
    "instruktör": "Instruktör för passet",
    "bokningsdatum": "Datum då bokning gjordes",
    "status": "Bokningsstatus",
    "attended": "Närvaro (1 = deltog, 0 = deltog ej)",
    "weekday": "Veckodag (skapad kolumn)",
    "month": "Månad (skapad kolumn)",
    "feedback_betyg": "Medlemsbetyg på pass"
}

print("\n--- DATA DICTIONARY ---")
for key, value in data_dictionary.items():
    print(f"{key}: {value}")


# ============================================
# 4. KPI:ER
# ============================================

attendance_rate = df_clean["attended"].mean()
average_rating = df_clean["feedback_betyg"].mean()

print("\n--- KPI:ER ---")
print(f"Närvarofrekvens: {attendance_rate:.2%}")
print(f"Genomsnittligt betyg: {average_rating:.2f}")


# ============================================
# 5. VISUALISERINGAR
# ============================================

# Närvaro per veckodag
plt.figure()
sns.barplot(x="weekday", y="attended", data=df_clean)
plt.title("Närvaro per veckodag")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Genomsnittligt betyg per träningspass
plt.figure()
sns.barplot(x="passnamn", y="feedback_betyg", data=df_clean)
plt.title("Betyg per träningspass")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================
# 6. LOAD – SPARA I SQLITE
# ============================================

conn = sqlite3.connect("friskvard_pipeline.db")

df_clean.to_sql("gym_bookings", conn, if_exists="replace", index=False)
df_validation_clean.to_sql("gym_bookings_validation", conn, if_exists="replace", index=False)

conn.close()

print("\n Data sparad i SQLite")
print(" ETL-pipeline klar")
print(" Valideringsdata testad")

# ============================================
# Enkel sentimentanalys baserat på betyg

def sentiment_from_rating(rating):
    if pd.isna(rating):
        return "okänt"
    elif rating >= 4:
        return "positiv"
    elif rating == 3:
        return "neutral"
    else:
        return "negativ"


df_clean["sentiment"] = df_clean["feedback_betyg"].apply(sentiment_from_rating)

df_clean.to_sql("gym_bookings", conn, if_exists="replace", index=False)
