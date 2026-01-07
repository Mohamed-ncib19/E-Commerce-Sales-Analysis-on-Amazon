import pandas as pd
import matplotlib.pyplot as plt


def plot_categories(df):
    """Distribution des catégories principales"""
    plt.figure(figsize=(12, 6))
    df['categorie_principale'].value_counts().plot(kind='bar', color='steelblue')
    plt.title('Distribution des catégories principales')
    plt.xlabel('Catégorie')
    plt.ylabel('Nombre de produits')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('visualisation/01_categories.png', dpi=150)
    plt.close()
    print('01_categories.png créé')


def plot_prix(df):
    """Distribution des prix"""
    plt.figure(figsize=(10, 6))
    df['prix_reduit'].hist(bins=50, color='green', alpha=0.7)
    plt.title('Distribution des prix réduits')
    plt.xlabel('Prix (₹)')
    plt.ylabel('Fréquence')
    plt.tight_layout()
    plt.savefig('visualisation/02_prix.png', dpi=150)
    plt.close()
    print('02_prix.png créé')


def plot_notes(df):
    """Distribution des notes"""
    plt.figure(figsize=(8, 6))
    df['note'].hist(bins=20, color='orange', alpha=0.7)
    plt.title('Distribution des notes')
    plt.xlabel('Note')
    plt.ylabel('Fréquence')
    plt.tight_layout()
    plt.savefig('visualisation/03_notes.png', dpi=150)
    plt.close()
    print('03_notes.png créé')


def plot_tranches_prix(df):
    """Répartition par tranches de prix"""
    plt.figure(figsize=(8, 6))
    ordre = ['Moins de 500', '500-1000', '1000-5000', '5000-10000', 'Plus de 10000']
    counts = df['tranche_prix'].value_counts().reindex(ordre)
    counts.plot(kind='bar', color='purple', alpha=0.7)
    plt.title('Répartition par tranches de prix')
    plt.xlabel('Tranche de prix')
    plt.ylabel('Nombre de produits')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('visualisation/04_tranches_prix.png', dpi=150)
    plt.close()
    print('04_tranches_prix.png créé')


def plot_ratings(df):
    """Répartition par niveau de rating"""
    plt.figure(figsize=(8, 6))
    ordre = ['Mauvais', 'Moyen', 'Bon', 'Excellent']
    counts = df['niveau_rating'].value_counts().reindex(ordre)
    counts.plot(kind='pie', autopct='%1.1f%%', colors=['red', 'orange', 'lightgreen', 'green'])
    plt.title('Répartition par niveau de rating')
    plt.ylabel('')
    plt.tight_layout()
    plt.savefig('visualisation/05_ratings.png', dpi=150)
    plt.close()
    print('05_ratings.png créé')


def plot_marques(df):
    """Top 10 marques"""
    plt.figure(figsize=(10, 6))
    df['marque'].value_counts().head(10).plot(kind='barh', color='teal')
    plt.title('Top 10 marques')
    plt.xlabel('Nombre de produits')
    plt.ylabel('Marque')
    plt.tight_layout()
    plt.savefig('visualisation/06_marques.png', dpi=150)
    plt.close()
    print('06_marques.png créé')


def plot_remises(df):
    """Répartition par tranches de remise"""
    plt.figure(figsize=(8, 6))
    ordre = ['Faible (<20%)', 'Moyenne (20-40%)', 'Importante (40-60%)', 'Très forte (>60%)']
    counts = df['tranche_remise'].value_counts().reindex(ordre)
    counts.plot(kind='bar', color='crimson', alpha=0.7)
    plt.title('Répartition par tranches de remise')
    plt.xlabel('Tranche de remise')
    plt.ylabel('Nombre de produits')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('visualisation/07_remises.png', dpi=150)
    plt.close()
    print('07_remises.png créé')


def plot_prix_categorie(df):
    """Prix moyen par catégorie"""
    plt.figure(figsize=(12, 6))
    df.groupby('categorie_principale')['prix_reduit'].mean().sort_values(ascending=False).plot(kind='bar', color='navy')
    plt.title('Prix moyen par catégorie')
    plt.xlabel('Catégorie')
    plt.ylabel('Prix moyen (₹)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('visualisation/08_prix_categorie.png', dpi=150)
    plt.close()
    print('08_prix_categorie.png créé')


def plot_dashboard(df):
    """Dashboard récapitulatif"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Catégories
    df['categorie_principale'].value_counts().head(5).plot(kind='bar', ax=axes[0, 0], color='steelblue')
    axes[0, 0].set_title('Top 5 catégories')
    axes[0, 0].tick_params(axis='x', rotation=45)

    # Prix
    df['prix_reduit'].hist(bins=30, ax=axes[0, 1], color='green', alpha=0.7)
    axes[0, 1].set_title('Distribution des prix')

    # Ratings
    ordre = ['Mauvais', 'Moyen', 'Bon', 'Excellent']
    counts = df['niveau_rating'].value_counts().reindex(ordre)
    counts.plot(kind='pie', ax=axes[1, 0], autopct='%1.1f%%', colors=['red', 'orange', 'lightgreen', 'green'])
    axes[1, 0].set_title('Niveaux de rating')
    axes[1, 0].set_ylabel('')

    # Remises
    ordre_remise = ['Faible (<20%)', 'Moyenne (20-40%)', 'Importante (40-60%)', 'Très forte (>60%)']
    counts_remise = df['tranche_remise'].value_counts().reindex(ordre_remise)
    counts_remise.plot(kind='bar', ax=axes[1, 1], color='crimson', alpha=0.7)
    axes[1, 1].set_title('Tranches de remise')
    axes[1, 1].tick_params(axis='x', rotation=45)

    plt.suptitle('Dashboard - Analyse des ventes Amazon', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('visualisation/09_dashboard.png', dpi=150)
    plt.close()
    print('09_dashboard.png créé')


def main():
    # Charger données nettoyées
    df = pd.read_csv('dataset/amazon_clean.csv')
    print(f'{len(df)} produits')

    # Générer toutes les visualisations
    plot_categories(df)
    plot_prix(df)
    plot_notes(df)
    plot_tranches_prix(df)
    plot_ratings(df)
    plot_marques(df)
    plot_remises(df)
    plot_prix_categorie(df)
    plot_dashboard(df)

    print('\nToutes les visualisations ont été générées!')


if __name__ == '__main__':
    main()
