import pandas as pd
import numpy as np


def clean_price(val):
    """Nettoyer prix (enlever symbole ₹ et virgules)"""
    if pd.isna(val):
        return np.nan
    val = str(val).replace('₹', '').replace(',', '').strip()
    try:
        return float(val)
    except:
        return np.nan


def clean_discount(val):
    """Nettoyer pourcentage remise (enlever %)"""
    if pd.isna(val):
        return 0
    val = str(val).replace('%', '').strip()
    try:
        return int(val)
    except:
        return 0


def clean_count(val):
    """Nettoyer nombre avis (enlever virgules)"""
    if pd.isna(val):
        return 0
    val = str(val).replace(',', '').strip()
    try:
        return int(val)
    except:
        return 0


def tranche_prix(prix):
    """Créer tranche de prix"""
    if pd.isna(prix):
        return 'Inconnu'
    elif prix < 500:
        return 'Moins de 500'
    elif prix < 1000:
        return '500-1000'
    elif prix < 5000:
        return '1000-5000'
    elif prix < 10000:
        return '5000-10000'
    else:
        return 'Plus de 10000'


def niveau_rating(note):
    """Créer niveau rating"""
    if pd.isna(note):
        return 'Non noté'
    elif note < 3:
        return 'Mauvais'
    elif note < 4:
        return 'Moyen'
    elif note < 4.5:
        return 'Bon'
    else:
        return 'Excellent'


def tranche_remise(remise):
    """Créer tranche remise"""
    if remise < 20:
        return 'Faible (<20%)'
    elif remise < 40:
        return 'Moyenne (20-40%)'
    elif remise < 60:
        return 'Importante (40-60%)'
    else:
        return 'Très forte (>60%)'


def main():
    # Charger données
    df = pd.read_csv('dataset/amazon.csv')
    print(f'{len(df)} produits chargés')

    # Nettoyer prix
    df['prix_reduit'] = df['discounted_price'].apply(clean_price)
    df['prix_original'] = df['actual_price'].apply(clean_price)
    print('Prix nettoyés')

    # Nettoyer remises
    df['remise'] = df['discount_percentage'].apply(clean_discount)
    print('Remises nettoyées')

    # Nettoyer rating
    df['note'] = pd.to_numeric(df['rating'], errors='coerce')
    print('Notes nettoyées')

    # Nettoyer nombre avis
    df['nb_avis'] = df['rating_count'].apply(clean_count)
    print('Nombre avis nettoyé')

    # Extraire catégories
    df['categorie_principale'] = df['category'].str.split('|').str[0]
    df['sous_categorie'] = df['category'].str.split('|').str[1]
    print('Catégories extraites')

    # Extraire marque
    df['marque'] = df['product_name'].str.split().str[0]
    print('Marques extraites')

    # Créer dimensions dérivées
    df['tranche_prix'] = df['prix_reduit'].apply(tranche_prix)
    print('Tranches prix créées')

    df['niveau_rating'] = df['note'].apply(niveau_rating)
    print('Niveaux rating créés')

    df['tranche_remise'] = df['remise'].apply(tranche_remise)
    print('Tranches remise créées')

    # Remplir valeurs manquantes
    df['prix_reduit'] = df['prix_reduit'].fillna(df['prix_reduit'].median())
    df['prix_original'] = df['prix_original'].fillna(df['prix_original'].median())
    df['note'] = df['note'].fillna(df['note'].median())
    print('Valeurs manquantes remplies')

    # Supprimer les colonnes originales (remplacées par les colonnes nettoyées)
    colonnes_a_supprimer = [
        'discounted_price', 'actual_price', 'discount_percentage',
        'rating', 'rating_count', 'category'
    ]
    df = df.drop(columns=colonnes_a_supprimer)
    print('Colonnes originales supprimées')

    # Vérifier
    print('\nColonnes:', list(df.columns))
    print(df[['product_name', 'marque', 'prix_reduit', 'note', 'tranche_prix']].head())

    # Sauvegarder
    df.to_csv('dataset/amazon_clean.csv', index=False)
    print(f'\nSauvegardé: dataset/amazon_clean.csv')
    print(f'{len(df)} produits')


if __name__ == '__main__':
    main()
