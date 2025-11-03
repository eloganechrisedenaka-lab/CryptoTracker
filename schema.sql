CREATE TABLE IF NOT EXISTS cryptos(
    nom TEXT NOT NULL UNIQUE,
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symbole TEXT NOT NULL UNIQUE,
    id_coingecko TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS historique_prix(id INTEGER PRIMARY KEY AUTOINCREMENT,
    cryptos_id INTEGER,
    timestamp DATETIME NOT NULL,
    prix_actuel REAL,
    market_cap REAL,
    variation_24h REAL,
    variation_7d REAL,
    volume_24h REAL,
    prix_max_24h REAL,
    prix_min_24h REAL,

    FOREIGN KEY(cryptos_id) REFERENCES cryptos(id)


);