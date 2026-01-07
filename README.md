# Projet Data Warehouse - E-Commerce Amazon

## Description
Entrepôt de données pour l'analyse des ventes de produits Amazon.

## Dataset
- Source: Kaggle (Amazon Sales Dataset)
- Fichier: `dataset/amazon.csv`
- ~1500 produits avec prix, catégories, notes et avis

## Structure
```
projet_hama/
├── dataset/
│   ├── amazon.csv          # Données source
│   └── amazon_clean.csv    # Données nettoyées
├── sql/
│   └── 01_creation_ecommerce_dw.sql
├── visualisation/          # Graphiques générés
├── rapport/
│   └── rapport.tex
├── 01_Exploration.ipynb
├── 02_Nettoyage.ipynb
├── 03_Visualisation.ipynb
└── 04_ETL.ipynb
```

## Base de données
- PostgreSQL
- Database: `ecommerce_dw`
- Schema: `ecommerce_dw`

## Schéma en étoile
- **Fait**: fait_ventes_produits (prix, remise, note, avis)
- **Dimensions**: dim_produit, dim_categorie, dim_prix, dim_rating, dim_remise

## Exécution
1. Créer la base: `psql -U postgres -f sql/01_creation_ecommerce_dw.sql`
2. Exécuter les notebooks dans l'ordre: 01 → 02 → 03 → 04
3. Modifier le mot de passe dans `04_ETL.ipynb` si nécessaire
