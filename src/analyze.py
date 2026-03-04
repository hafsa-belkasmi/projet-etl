import pandas as pd

# chemin du dataset
path = "data/raw/jeux_de_données.csv"

# lire les données
try:
    df = pd.read_csv(path)
except FileNotFoundError:
    print("Erreur : le fichier est introuvable.")
    exit()
except Exception as e:
    print("Une erreur est survenue :", e)
    exit()

print("=== Dimensions du dataset ===")
print(df.shape)

print("\n=== Colonnes ===")
print(df.columns)

print("\n=== Types des colonnes ===")
print(df.dtypes)

print("\n=== Aperçu des données ===")
print(df.head())

print("\n=== Valeurs manquantes ===")
print(df.isnull().sum())

print("\n=== Doublons ===")
print(df.duplicated().sum())



# === NETTOYAGE DES VALEURS MANQUANTES ===
# suppression des doublons
df = df.drop_duplicates()

print("\n=== Nombre de lignes après suppression des doublons ===")
print(len(df))

# remplacer les noms de produit manquants
df["Nom_produit"].fillna("Inconnu", inplace=True)

# remplacer quantité manquante par la moyenne
df["Quantite_vendue"].fillna(df["Quantite_vendue"].mean(), inplace=True)

# remplacer prix manquant par la médiane
df["Prix_unitaire"].fillna(df["Prix_unitaire"].median(), inplace=True)

print("\n=== Valeurs manquantes après nettoyage ===")
print(df.isnull().sum())

# === TRANSFORMATION DES DONNEES ===

# créer la colonne chiffre d'affaires
df["Chiffre_affaires"] = df["Quantite_vendue"] * df["Prix_unitaire"]

print("\n=== Aperçu avec chiffre d'affaires ===")
print(df.head())

# === AGREGATION DES VENTES PAR PRODUIT ===

vente_produit = df.groupby("Nom_produit")["Chiffre_affaires"].sum()

print("\n=== Chiffre d'affaires par produit ===")
print(vente_produit)

# === EXPORT DES DONNEES NETTOYEES ===

df.to_csv("data/processed/donnees_nettoyees.csv", index=False)

print("\nFichier nettoyé sauvegardé dans data/processed/")

# === DETECTION DES VALEURS ABERRANTES ===

outliers = df[(df["Quantite_vendue"] < 0) | (df["Prix_unitaire"] < 0)]

print("\n=== Valeurs aberrantes ===")
print(outliers)

# === VALIDATION FINALE DES DONNEES ===

print("\n=== Validation finale ===")
print("Nombre total de lignes :", len(df))
print("Nombre de colonnes :", len(df.columns))
print("Valeurs manquantes restantes :", df.isnull().sum().sum())

print("\n=== Aperçu final du dataset ===")
print(df.head())

# === TEST DU PIPELINE ETL ===

import os

tests = [
    ["Dataset chargé", df is not None],
    ["Nombre de lignes > 0", len(df) > 0],
    ["Pas de valeurs manquantes", df.isnull().sum().sum() == 0],
    ["Colonne Chiffre_affaires créée", "Chiffre_affaires" in df.columns],
    ["Pas de doublons", df.duplicated().sum() == 0],
    ["Pas de valeurs aberrantes", outliers.empty],
    ["Fichier exporté", os.path.exists("data/processed/donnees_nettoyees.csv")]
]

test_df = pd.DataFrame(tests, columns=["Test", "Résultat"])

# transformer True / False en PASS / FAIL
test_df["Résultat"] = test_df["Résultat"].apply(lambda x: "PASS" if x else "FAIL")

print("\n=== TABLEAU DE TEST DU PIPELINE ETL ===")
print(test_df)