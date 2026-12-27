# egova-cli — Base Réglementaire TIC Cameroun

Outil CLI zero-dependency (Python stdlib) et base de données JSON structurée pour interroger rapidement **43 textes juridiques** et **836 articles** de la réglementation des télécommunications et du numérique au Cameroun.

## Installation

```bash
pip install -e .
```

## Utilisation

```bash
# Statistiques globales du corpus
egova --stats

# Lister tous les thèmes disponibles
egova --themes-list

# Recherche plein texte
egova --query "cybersécurité"

# Filtrer par thème ou type d'acte
egova --theme itinerance_nationale
egova --type Loi --detailed

# Rechercher dans les articles indexés
egova --article "Article 1" --query "interconnexion"
```

Pour la documentation détaillée du schéma JSON, consultez [README_BASE_DONNEES.md](README_BASE_DONNEES.md).

## Licence

MIT — © 2026 Juvenal SINENG KENGNI (`SKJUV`).
