# Analyse de données simple avec Pandas

Petit projet pour tester un workflow collaboratif : **Claude → GitHub → Google Colab** (avec ChatGPT en relecture).

Le programme crée un dataset artificiel de 100 étudiants, calcule des statistiques descriptives et génère un graphique.

## Ouvrir dans Google Colab

Remplacez `VOTRE-NOM` par votre nom d'utilisateur GitHub, puis cliquez :

[![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/VOTRE-NOM/analyse-donnees-colab/blob/main/analyse_donnees.ipynb)

## Structure du projet

```
analyse-donnees-colab/
├── README.md               ← ce fichier
├── requirements.txt        ← bibliothèques utilisées (toutes gratuites)
├── .gitignore              ← fichiers que Git doit ignorer
├── analyse_donnees.ipynb   ← version notebook (pour Colab)
└── analyse_donnees.py      ← même code, version script
```

Deux dossiers sont créés automatiquement quand on exécute le code :

- `data/etudiants.csv` : le dataset généré ;
- `outputs/graphique_notes.png` : le graphique.

## Utilisation

**Dans Colab (notebook)** : ouvrez `analyse_donnees.ipynb` et exécutez les cellules dans l'ordre.

**Dans Colab (script)** : dans une cellule, lancez

```python
!git clone https://github.com/VOTRE-NOM/analyse-donnees-colab.git
%cd analyse-donnees-colab
!python analyse_donnees.py
```

**Sur votre ordinateur** :

```
pip install -r requirements.txt
python analyse_donnees.py
```

## Remarque

Dans Colab gratuit, les fichiers créés pendant la session disparaissent à la fin. Téléchargez-les ou envoyez-les sur GitHub si vous voulez les garder.
