import pandas as pd
import psycopg2
import pygrametl
from pygrametl.tables import Dimension, FactTable

# Configuration PostgreSQL
DB_HOST = 'localhost'
DB_NAME = 'ecommerce_dw'
DB_USER = 'postgres'
DB_PASS = 'password'
DB_SCHEMA = 'ecommerce_dw'


def create_dimensions(connection):
    """Créer les objets dimension"""
    dim_produit = Dimension(
        name='dim_produit',
        key='id_produit',
        attributes=['product_id', 'nom_produit', 'marque'],
        lookupatts=['product_id']
    )

    dim_categorie = Dimension(
        name='dim_categorie',
        key='id_categorie',
        attributes=['categorie_principale', 'sous_categorie'],
        lookupatts=['categorie_principale', 'sous_categorie']
    )

    dim_prix = Dimension(
        name='dim_prix',
        key='id_prix',
        attributes=['tranche_prix'],
        lookupatts=['tranche_prix']
    )

    dim_rating = Dimension(
        name='dim_rating',
        key='id_rating',
        attributes=['niveau_rating'],
        lookupatts=['niveau_rating']
    )

    dim_remise = Dimension(
        name='dim_remise',
        key='id_remise',
        attributes=['tranche_remise'],
        lookupatts=['tranche_remise']
    )

    return dim_produit, dim_categorie, dim_prix, dim_rating, dim_remise


def create_fact_table():
    """Créer la table de faits"""
    return FactTable(
        name='fait_ventes_produits',
        keyrefs=['id_produit', 'id_categorie', 'id_prix', 'id_rating', 'id_remise'],
        measures=['prix_reduit', 'prix_original', 'pourcentage_remise', 'note', 'nombre_avis']
    )


def load_data(df, dimensions, fait_ventes):
    """Charger les données dans le data warehouse"""
    dim_produit, dim_categorie, dim_prix, dim_rating, dim_remise = dimensions

    count = 0
    for idx, row in df.iterrows():
        ligne = {
            'product_id': row['product_id'],
            'nom_produit': str(row['product_name'])[:500] if pd.notna(row['product_name']) else 'Inconnu',
            'marque': row['marque'] if pd.notna(row['marque']) else 'Inconnu',
            'categorie_principale': row['categorie_principale'] if pd.notna(row['categorie_principale']) else 'Autre',
            'sous_categorie': row['sous_categorie'] if pd.notna(row['sous_categorie']) else 'Autre',
            'tranche_prix': row['tranche_prix'],
            'niveau_rating': row['niveau_rating'],
            'tranche_remise': row['tranche_remise'],
            'prix_reduit': float(row['prix_reduit']) if pd.notna(row['prix_reduit']) else 0,
            'prix_original': float(row['prix_original']) if pd.notna(row['prix_original']) else 0,
            'pourcentage_remise': int(row['remise']) if pd.notna(row['remise']) else 0,
            'note': float(row['note']) if pd.notna(row['note']) else 0,
            'nombre_avis': int(row['nb_avis']) if pd.notna(row['nb_avis']) else 0
        }

        ligne['id_produit'] = dim_produit.ensure(ligne)
        ligne['id_categorie'] = dim_categorie.ensure(ligne)
        ligne['id_prix'] = dim_prix.ensure(ligne)
        ligne['id_rating'] = dim_rating.ensure(ligne)
        ligne['id_remise'] = dim_remise.ensure(ligne)

        fait_ventes.insert(ligne)
        count += 1

        if count % 200 == 0:
            print(f'{count} lignes...')

    return count


def verify_load():
    """Vérifier le chargement"""
    conn = psycopg2.connect(
        f"host={DB_HOST} dbname={DB_NAME} user={DB_USER} password={DB_PASS} options=-csearch_path={DB_SCHEMA}"
    )
    cur = conn.cursor()

    tables = ['dim_produit', 'dim_categorie', 'dim_prix', 'dim_rating', 'dim_remise', 'fait_ventes_produits']
    print('\nVérification:')
    for t in tables:
        cur.execute(f'SELECT COUNT(*) FROM {t}')
        print(f'  {t}: {cur.fetchone()[0]} lignes')

    cur.close()
    conn.close()


def main():
    # Charger données nettoyées
    df = pd.read_csv('dataset/amazon_clean.csv')
    print(f'{len(df)} produits à charger')

    # Connexion PostgreSQL
    conn_string = f"host={DB_HOST} dbname={DB_NAME} user={DB_USER} password={DB_PASS} options=-csearch_path={DB_SCHEMA}"
    conn = psycopg2.connect(conn_string)
    conn.autocommit = False
    connection = pygrametl.ConnectionWrapper(conn)
    print('Connexion OK')

    # Créer dimensions et table de faits
    dimensions = create_dimensions(connection)
    fait_ventes = create_fact_table()
    print('Dimensions et table de faits OK')

    # Charger données
    count = load_data(df, dimensions, fait_ventes)
    print(f'{count} faits chargés')

    # Commit et fermer
    connection.commit()
    connection.close()
    print('ETL terminé!')

    # Vérification
    verify_load()


if __name__ == '__main__':
    main()
