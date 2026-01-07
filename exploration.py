import pandas as pd
import numpy as np


def main():
    # Chargement
    df = pd.read_csv('dataset/amazon.csv')
    print(f'{len(df)} produits')
    print(df.head())

    # Colonnes
    print('\nColonnes:')
    print(list(df.columns))

    # Info
    print('\nInfo:')
    df.info()

    # Valeurs manquantes
    print('\nValeurs manquantes:')
    print(df.isnull().sum())

    # Apercu categories
    print('\nExemples de categories:')
    print(df['category'].head(10))

    # Apercu prix
    print('\nExemples de prix:')
    print(df[['discounted_price', 'actual_price', 'discount_percentage']].head(10))

    # Apercu ratings
    print('\nRatings:')
    print(df['rating'].describe())


if __name__ == '__main__':
    main()
