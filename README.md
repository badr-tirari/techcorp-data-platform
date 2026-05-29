# TechCorp Data Platform — Projet 1

Pipeline de données complet pour une entreprise tech fictive.

## Stack technique
- Python 3.11
- PostgreSQL 16 (Docker)
- pandas, polars, DuckDB
- SQLAlchemy, matplotlib

## Structure
- generate_data.py — Génération des données synthétiques (80 employés, 20 projets, 300 tickets)
- load_to_postgres.py — Chargement CSV vers PostgreSQL via SQLAlchemy
- analyse.py — Analyses SQL avec DuckDB (masse salariale, budgets, tickets)
- visualisation.py — Dashboard 4 graphiques avec matplotlib

## Résultats clés
- Dépassement budgétaire détecté : Pipeline ML à 220%
- SLA support P1 non respecté : 41h au lieu de 4h cibles
- Concentration de charge identifiée : Camille André (9 tickets)
- DevOps = 28% de la masse salariale totale

## Formation
Etape 1 — Formation Data Engineer — Mai 2026
