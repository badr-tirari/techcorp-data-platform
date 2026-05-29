import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("postgresql://postgres:password@localhost:5432/postgres")

df_employes = pd.read_csv("employes.csv")
df_projets  = pd.read_csv("projets.csv")
df_tickets  = pd.read_csv("tickets.csv")
df_tickets  = df_tickets.rename(columns={"id_employe_assigné": "id_employe_assigne"})

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS tickets CASCADE"))
    conn.execute(text("DROP TABLE IF EXISTS projets CASCADE"))
    conn.execute(text("DROP TABLE IF EXISTS employes CASCADE"))
    conn.commit()
    conn.execute(text("""
        CREATE TABLE employes (
            id_employe INTEGER PRIMARY KEY, prenom VARCHAR(50), nom VARCHAR(50),
            departement VARCHAR(50), poste VARCHAR(80), salaire INTEGER,
            date_embauche DATE, anciennete_mois INTEGER, actif BOOLEAN)"""))
    conn.execute(text("""
        CREATE TABLE projets (
            id_projet INTEGER PRIMARY KEY, nom_projet VARCHAR(100), departement VARCHAR(50),
            statut VARCHAR(30), budget INTEGER, depenses INTEGER, date_debut DATE,
            date_fin_prevue DATE, nb_employes INTEGER, priorite VARCHAR(20))"""))
    conn.execute(text("""
        CREATE TABLE tickets (
            id_ticket INTEGER PRIMARY KEY, titre VARCHAR(50), categorie VARCHAR(50),
            priorite VARCHAR(5), statut VARCHAR(20), id_employe_assigne INTEGER,
            date_creation TIMESTAMP, delai_resolution_h FLOAT, satisfaction FLOAT)"""))
    conn.commit()

df_employes.to_sql("employes", engine, if_exists="append", index=False)
df_projets.to_sql("projets",  engine, if_exists="append", index=False)
df_tickets.to_sql("tickets",  engine, if_exists="append", index=False)

with engine.connect() as conn:
    for table in ["employes", "projets", "tickets"]:
        count = conn.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar()
        print(f"Table {table:10s} : {count} lignes chargées")
print("Base de données prête !")
