import duckdb
import pandas as pd
from sqlalchemy import create_engine

print("=== TECHCORP DATA ANALYSIS ===")
print()

# Connexion PostgreSQL -> pandas
engine = create_engine("postgresql://postgres:password@localhost:5432/postgres")
employes = pd.read_sql("SELECT * FROM employes", engine)
projets  = pd.read_sql("SELECT * FROM projets",  engine)
tickets  = pd.read_sql("SELECT * FROM tickets",   engine)

# DuckDB analyse en mémoire
db = duckdb.connect()
db.register("employes", employes)
db.register("projets",  projets)
db.register("tickets",  tickets)

# 1. Masse salariale par département
print("--- Salaires par département ---")
res = db.execute("""
    SELECT departement,
           COUNT(*)            AS nb_employes,
           ROUND(AVG(salaire)) AS salaire_moyen,
           SUM(salaire)        AS masse_salariale
    FROM employes
    WHERE actif = true
    GROUP BY departement
    ORDER BY masse_salariale DESC
""").df()
print(res.to_string(index=False))

print()

# 2. Budget vs dépenses par projet
print("--- Projets : budget vs dépenses ---")
res2 = db.execute("""
    SELECT nom_projet,
           statut,
           budget,
           depenses,
           ROUND(depenses * 100.0 / budget) AS pct_consomme
    FROM projets
    ORDER BY pct_consomme DESC
    LIMIT 5
""").df()
print(res2.to_string(index=False))

print()

# 3. Tickets par priorité et délai moyen
print("--- Tickets : délai moyen de résolution ---")
res3 = db.execute("""
    SELECT priorite,
           COUNT(*)                          AS nb_tickets,
           ROUND(AVG(delai_resolution_h), 1) AS delai_moyen_h,
           ROUND(AVG(satisfaction), 2)       AS satisfaction_moy
    FROM tickets
    WHERE delai_resolution_h IS NOT NULL
    GROUP BY priorite
    ORDER BY priorite
""").df()
print(res3.to_string(index=False))

print()

# 4. Employés les plus chargés en tickets
print("--- Top 5 employés les plus sollicités ---")
res4 = db.execute("""
    SELECT e.prenom || ' ' || e.nom AS employe,
           e.departement,
           COUNT(t.id_ticket)         AS nb_tickets
    FROM tickets t
    JOIN employes e ON t.id_employe_assigne = e.id_employe
    GROUP BY e.prenom, e.nom, e.departement
    ORDER BY nb_tickets DESC
    LIMIT 5
""").df()
print(res4.to_string(index=False))

print()
print("Analyse terminée !")
