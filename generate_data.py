import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

# --- EMPLOYES ---
departements = ['Engineering', 'Data', 'Product', 'DevOps', 'Support', 'Marketing']
postes = {
    'Engineering': ['Développeur Backend', 'Développeur Frontend', 'Tech Lead', 'Architecte'],
    'Data': ['Data Engineer', 'Data Scientist', 'Data Analyst', 'ML Engineer'],
    'Product': ['Product Manager', 'Product Owner', 'UX Designer'],
    'DevOps': ['DevOps Engineer', 'SRE', 'Cloud Architect'],
    'Support': ['Support N1', 'Support N2', 'Support N3'],
    'Marketing': ['Growth Hacker', 'SEO Manager', 'Content Manager']
}
prenoms = ['Alice','Bruno','Camille','David','Emma','Fatima','Gabriel','Hana',
           'Ibrahim','Julie','Karim','Laura','Mohamed','Nina','Omar','Paula',
           'Rania','Samir','Théo','Yasmine','Zoé','Axel','Brice','Clara']
noms = ['Martin','Bernard','Dubois','Thomas','Robert','Richard','Petit','Durand',
        'Leroy','Moreau','Simon','Laurent','Lefebvre','Michel','Garcia','David',
        'Bertrand','Roux','Vincent','Fournier','Morel','Girard','André','Blanc']

employes = []
for i in range(1, 81):
    dept = random.choice(departements)
    poste = random.choice(postes[dept])
    anciennete = random.randint(1, 120)
    date_embauche = datetime.now() - timedelta(days=anciennete * 30)
    salaire_base = {
        'Engineering': random.randint(42000, 85000),
        'Data': random.randint(40000, 80000),
        'Product': random.randint(38000, 72000),
        'DevOps': random.randint(44000, 88000),
        'Support': random.randint(28000, 48000),
        'Marketing': random.randint(32000, 58000),
    }[dept]
    employes.append({
        'id_employe': i,
        'prenom': random.choice(prenoms),
        'nom': random.choice(noms),
        'departement': dept,
        'poste': poste,
        'salaire': salaire_base,
        'date_embauche': date_embauche.strftime('%Y-%m-%d'),
        'anciennete_mois': anciennete,
        'actif': random.choices([True, False], weights=[90, 10])[0]
    })

df_employes = pd.DataFrame(employes)

# --- PROJETS ---
noms_projets = [
    'Migration Cloud AWS', 'Refonte API v3', 'Data Lake Phase 1',
    'Dashboard Analytics', 'Pipeline ML Recommandation', 'Sécurité Zero Trust',
    'Appli Mobile v2', 'Monitoring Temps Réel', 'Chatbot Support IA',
    'Optimisation BDD', 'CI/CD Automatisation', 'Data Warehouse Snowflake',
    'Intégration Salesforce', 'Microservices Auth', 'Plateforme MLOps',
    'Reporting Finance', 'Infrastructure Kubernetes', 'Portail Client',
    'Alerting Grafana', 'ETL Données Partenaires'
]
statuts = ['En cours', 'Terminé', 'En pause', 'Planifié', 'Annulé']
projets = []
for i in range(1, 21):
    debut = datetime.now() - timedelta(days=random.randint(30, 500))
    duree = random.randint(30, 365)
    statut = random.choices(statuts, weights=[35, 30, 10, 15, 10])[0]
    projets.append({
        'id_projet': i,
        'nom_projet': noms_projets[i-1],
        'departement': random.choice(departements),
        'statut': statut,
        'budget': random.randint(15000, 250000),
        'depenses': random.randint(5000, 200000),
        'date_debut': debut.strftime('%Y-%m-%d'),
        'date_fin_prevue': (debut + timedelta(days=duree)).strftime('%Y-%m-%d'),
        'nb_employes': random.randint(2, 12),
        'priorite': random.choice(['Haute', 'Moyenne', 'Basse'])
    })

df_projets = pd.DataFrame(projets)

# --- TICKETS SUPPORT ---
categories = ['Bug critique', 'Demande feature', 'Incident infra', 'Performance', 'Sécurité', 'Question usage']
tickets = []
for i in range(1, 301):
    created = datetime.now() - timedelta(days=random.randint(1, 180))
    resolu = random.choice([True, False])
    delai = random.randint(1, 72) if resolu else None
    tickets.append({
        'id_ticket': i,
        'titre': f'Ticket #{i:04d}',
        'categorie': random.choice(categories),
        'priorite': random.choices(['P1','P2','P3','P4'], weights=[10,25,40,25])[0],
        'statut': random.choices(['Ouvert','En cours','Résolu','Fermé'], weights=[20,25,35,20])[0],
        'id_employe_assigné': random.randint(1, 80),
        'date_creation': created.strftime('%Y-%m-%d %H:%M:%S'),
        'delai_resolution_h': delai,
        'satisfaction': random.randint(1, 5) if resolu else None
    })

df_tickets = pd.DataFrame(tickets)

# Sauvegarde CSV
df_employes.to_csv('employes.csv', index=False)
df_projets.to_csv('projets.csv', index=False)
df_tickets.to_csv('tickets.csv', index=False)

print(f"Employés générés   : {len(df_employes)}")
print(f"Projets générés    : {len(df_projets)}")
print(f"Tickets générés    : {len(df_tickets)}")
print("Fichiers CSV créés !")
