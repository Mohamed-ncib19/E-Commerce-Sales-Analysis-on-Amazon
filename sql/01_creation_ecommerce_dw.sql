-- ============================================================
-- CRÉATION DE L'ENTREPÔT DE DONNÉES - E-COMMERCE AMAZON
-- Projet Data Warehouse - Université de Sousse
-- ============================================================

BEGIN;

DROP SCHEMA IF EXISTS "ecommerce_dw" CASCADE;
CREATE SCHEMA "ecommerce_dw" AUTHORIZATION postgres;
SET search_path TO "ecommerce_dw";

-- ============================================================
-- DIMENSIONS
-- ============================================================

-- Dimension Produit
CREATE TABLE dim_produit (
    id_produit SERIAL PRIMARY KEY,
    product_id VARCHAR(20) UNIQUE NOT NULL,
    nom_produit VARCHAR(500),
    marque VARCHAR(100)
);

-- Dimension Catégorie
CREATE TABLE dim_categorie (
    id_categorie SERIAL PRIMARY KEY,
    categorie_principale VARCHAR(100),
    sous_categorie VARCHAR(100),
    UNIQUE(categorie_principale, sous_categorie)
);

-- Dimension Prix
CREATE TABLE dim_prix (
    id_prix SERIAL PRIMARY KEY,
    tranche_prix VARCHAR(50) UNIQUE NOT NULL
);

-- Dimension Rating
CREATE TABLE dim_rating (
    id_rating SERIAL PRIMARY KEY,
    niveau_rating VARCHAR(30) UNIQUE NOT NULL
);

-- Dimension Remise
CREATE TABLE dim_remise (
    id_remise SERIAL PRIMARY KEY,
    tranche_remise VARCHAR(50) UNIQUE NOT NULL
);

-- ============================================================
-- TABLE DE FAITS
-- ============================================================

CREATE TABLE fait_ventes_produits (
    id_vente SERIAL PRIMARY KEY,
    id_produit INT REFERENCES dim_produit(id_produit),
    id_categorie INT REFERENCES dim_categorie(id_categorie),
    id_prix INT REFERENCES dim_prix(id_prix),
    id_rating INT REFERENCES dim_rating(id_rating),
    id_remise INT REFERENCES dim_remise(id_remise),
    -- Mesures
    prix_reduit DECIMAL(12,2),
    prix_original DECIMAL(12,2),
    pourcentage_remise INT,
    note DECIMAL(3,1),
    nombre_avis INT
);

-- ============================================================
-- INDEX
-- ============================================================

CREATE INDEX idx_fait_produit ON fait_ventes_produits(id_produit);
CREATE INDEX idx_fait_categorie ON fait_ventes_produits(id_categorie);
CREATE INDEX idx_fait_rating ON fait_ventes_produits(id_rating);

COMMIT;

SELECT 'Entrepôt de données E-Commerce créé avec succès!' AS message;
