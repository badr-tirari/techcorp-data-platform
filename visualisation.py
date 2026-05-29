import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:password@localhost:5432/postgres")
employes = pd.read_sql("SELECT * FROM employes", engine)
projets  = pd.read_sql("SELECT * FROM projets",  engine)
tickets  = pd.read_sql("SELECT * FROM tickets",   engine)

db = duckdb.connect()
db.register("employes", employes)
db.register("projets",  projets)
db.register("tickets",  tickets)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("TechCorp — Dashboard Data", fontsize=16, fontweight="bold", y=1.01)

# 1. Masse salariale par département
df1 = db.execute("""
    SELECT departement, SUM(salaire) AS masse
    FROM employes WHERE actif = true
    GROUP BY departement ORDER BY masse DESC
""").df()
colors = ["#2E75B6","#1F9E75","#C55A11","#7B5EA7","#E05555","#F0A500"]
axes[0,0].barh(df1["departement"], df1["masse"], color=colors)
axes[0,0].set_title("Masse salariale par département", fontweight="bold")
axes[0,0].set_xlabel("Salaire total (€)")
for i, v in enumerate(df1["masse"]):
    axes[0,0].text(v + 5000, i, f"{v/1000:.0f}k€", va="center", fontsize=9)

# 2. Budget vs dépenses projets
df2 = db.execute("""
    SELECT nom_projet, budget, depenses, statut
    FROM projets ORDER BY budget DESC LIMIT 8
""").df()
x = range(len(df2))
w = 0.35
axes[0,1].bar([i - w/2 for i in x], df2["budget"],   width=w, label="Budget",   color="#2E75B6", alpha=0.85)
axes[0,1].bar([i + w/2 for i in x], df2["depenses"], width=w, label="Dépenses", color="#E05555", alpha=0.85)
axes[0,1].set_xticks(list(x))
axes[0,1].set_xticklabels([n[:18] for n in df2["nom_projet"]], rotation=35, ha="right", fontsize=8)
axes[0,1].set_title("Budget vs Dépenses (top 8 projets)", fontweight="bold")
axes[0,1].legend()
axes[0,1].set_ylabel("Montant (€)")

# 3. Tickets par catégorie
df3 = db.execute("""
    SELECT categorie, COUNT(*) AS nb
    FROM tickets GROUP BY categorie ORDER BY nb DESC
""").df()
wedge_colors = ["#2E75B6","#1F9E75","#C55A11","#7B5EA7","#E05555","#F0A500"]
axes[1,0].pie(df3["nb"], labels=df3["categorie"], autopct="%1.0f%%",
              colors=wedge_colors, startangle=140, textprops={"fontsize": 9})
axes[1,0].set_title("Répartition des tickets par catégorie", fontweight="bold")

# 4. Délai moyen résolution par priorité
df4 = db.execute("""
    SELECT priorite, ROUND(AVG(delai_resolution_h),1) AS delai
    FROM tickets WHERE delai_resolution_h IS NOT NULL
    GROUP BY priorite ORDER BY priorite
""").df()
bar_colors = ["#E05555","#C55A11","#2E75B6","#1F9E75"]
bars = axes[1,1].bar(df4["priorite"], df4["delai"], color=bar_colors, width=0.5)
axes[1,1].set_title("Délai moyen de résolution par priorité", fontweight="bold")
axes[1,1].set_ylabel("Heures")
axes[1,1].set_xlabel("Priorité")
for bar, val in zip(bars, df4["delai"]):
    axes[1,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                   f"{val}h", ha="center", fontsize=10, fontweight="bold")

plt.tight_layout()
plt.savefig("dashboard_techcorp.png", dpi=150, bbox_inches="tight")
print("Dashboard sauvegardé : dashboard_techcorp.png")
