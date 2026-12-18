"""Analyse de données simple avec Pandas.

Même code que le notebook, sous forme de script.
Lancer avec : python analyse_donnees.py
"""

# %% [markdown]
# # Analyse de données simple avec Pandas
#
# Ce notebook fait cinq choses :
#
# 1. créer un petit jeu de données artificiel (des étudiants fictifs) ;
# 2. l'afficher pour vérifier qu'il est correct ;
# 3. calculer des statistiques descriptives ;
# 4. dessiner un graphique ;
# 5. sauvegarder les résultats.
#
# Exécutez les cellules **dans l'ordre**, avec `Maj + Entrée` (ou le bouton ▶).

# %% [markdown]
# ## 1. Importer les bibliothèques
#
# - `pandas` : pour manipuler des tableaux de données ;
# - `numpy` : pour les calculs et les nombres aléatoires ;
# - `matplotlib` : pour dessiner des graphiques.
#
# Ces trois bibliothèques sont gratuites et déjà installées dans Google Colab.
#
# La « graine » (`seed`) fixe le hasard : vous obtiendrez les mêmes données à chaque exécution.

# %%
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Graine aléatoire : mêmes résultats à chaque exécution
np.random.seed(42)

# %% [markdown]
# ## 2. Créer un dataset artificiel
#
# On imagine 100 étudiants. Pour chacun, on a :
#
# - `etudiant_id` : un numéro ;
# - `groupe` : A, B ou C ;
# - `age` : entre 18 et 25 ans ;
# - `heures_etude` : heures de travail par semaine ;
# - `note` : note à l'examen, sur 20.
#
# La note dépend un peu des heures d'étude, avec une part de hasard. Ainsi, le graphique montrera une vraie tendance.

# %%
nb_etudiants = 100

# Heures d'étude : en moyenne 10 h par semaine, entre 0 et 20
heures_etude = np.random.normal(loc=10, scale=3, size=nb_etudiants).clip(0, 20)

# Note = base + effet des heures d'étude + un peu de hasard (entre 0 et 20)
hasard = np.random.normal(loc=0, scale=1.5, size=nb_etudiants)
note = (6 + 0.8 * heures_etude + hasard).clip(0, 20)

# Construction du tableau (DataFrame)
df = pd.DataFrame({
    "etudiant_id": range(1, nb_etudiants + 1),
    "groupe": np.random.choice(["A", "B", "C"], size=nb_etudiants),
    "age": np.random.randint(18, 26, size=nb_etudiants),
    "heures_etude": heures_etude.round(1),
    "note": note.round(1),
})

print("Dataset créé :", df.shape[0], "lignes et", df.shape[1], "colonnes")

# %% [markdown]
# ## 3. Regarder les données
#
# Avant de calculer quoi que ce soit, on vérifie que le tableau est correct :
#
# - `head()` affiche les 5 premières lignes ;
# - `info()` donne le type de chaque colonne et indique s'il manque des valeurs.

# %%
print("Les 5 premières lignes :")
print(df.head())

print("\nInformations sur le tableau :")
df.info()

# %% [markdown]
# ## 4. Statistiques descriptives
#
# Les statistiques descriptives résument les données en quelques chiffres :
#
# - **moyenne** : la valeur « typique » ;
# - **médiane** : la valeur du milieu, moins sensible aux valeurs extrêmes ;
# - **écart-type** : à quel point les valeurs sont dispersées autour de la moyenne ;
# - **corrélation** : mesure le lien entre deux colonnes (proche de 1 = elles évoluent ensemble).

# %%
# Résumé général des colonnes numériques
print("Résumé général :")
print(df[["age", "heures_etude", "note"]].describe().round(2))

# Quelques statistiques sur les notes
print("\nNotes :")
print("  Moyenne    :", round(df["note"].mean(), 2))
print("  Médiane    :", round(df["note"].median(), 2))
print("  Écart-type :", round(df["note"].std(), 2))
print("  Minimum    :", df["note"].min())
print("  Maximum    :", df["note"].max())

# Comparaison entre les groupes A, B et C
print("\nNotes par groupe :")
print(df.groupby("groupe")["note"].agg(["count", "mean", "median"]).round(2))

# Lien entre les heures d'étude et la note
print("\nCorrélation heures d'étude / note :")
print(round(df["heures_etude"].corr(df["note"]), 2))

# %% [markdown]
# ## 5. Générer un graphique
#
# Deux graphiques côte à côte :
#
# - **à gauche** : un histogramme, qui montre comment les notes se répartissent ;
# - **à droite** : un nuage de points (heures d'étude contre note), avec une droite de tendance.
#
# Le graphique est aussi enregistré dans un fichier image (`outputs/graphique_notes.png`).

# %%
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

# Graphique de gauche : répartition des notes
axes[0].hist(df["note"], bins=10, color="steelblue", edgecolor="white")
axes[0].set_title("Répartition des notes")
axes[0].set_xlabel("Note (sur 20)")
axes[0].set_ylabel("Nombre d'étudiants")

# Graphique de droite : heures d'étude et note
axes[1].scatter(df["heures_etude"], df["note"], alpha=0.7, color="darkorange")

# Droite de tendance (régression linéaire simple)
pente, ordonnee = np.polyfit(df["heures_etude"], df["note"], 1)
x = np.linspace(df["heures_etude"].min(), df["heures_etude"].max(), 100)
axes[1].plot(x, pente * x + ordonnee, color="black", linestyle="--", label="Tendance")

axes[1].set_title("Heures d'étude et note")
axes[1].set_xlabel("Heures d'étude par semaine")
axes[1].set_ylabel("Note (sur 20)")
axes[1].legend()

plt.tight_layout()

# Enregistrer l'image, puis l'afficher
os.makedirs("outputs", exist_ok=True)
plt.savefig("outputs/graphique_notes.png", dpi=150)
plt.show()

# %% [markdown]
# ## 6. Sauvegarder les données
#
# On enregistre le tableau dans un fichier CSV.
#
# ⚠️ **Attention dans Colab gratuit** : les fichiers créés ici disparaissent quand la session se termine. Pour les garder, téléchargez-les depuis le panneau de fichiers (icône 📁 à gauche) ou envoyez-les sur GitHub.

# %%
os.makedirs("data", exist_ok=True)
df.to_csv("data/etudiants.csv", index=False)

print("Fichiers enregistrés :")
print("  - data/etudiants.csv")
print("  - outputs/graphique_notes.png")
