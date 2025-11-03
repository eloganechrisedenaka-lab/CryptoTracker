import sqlite3
# Lit le fichier schema.sql
with open('schema.sql', 'r') as f :
    schema = f.read()
# Exécute ce SQL
conn = sqlite3.connect('cryptotracker.db')
cur = conn.cursor()

cur.executescript(schema)

conn.commit()
conn.close()

print("✅ Base de données créée avec succès !") # Exécute tout d'un coup