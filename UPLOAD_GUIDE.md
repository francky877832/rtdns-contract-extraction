# Guide de dépôt GitHub (pour les auteurs)

1. Créer un dépôt privé nommé par exemple `rtdns-contract-extraction`.
2. Décompresser le ZIP reçu et ouvrir le dossier RTDNS-reproducibility. Importer **le contenu de ce dossier** (README.md, notebooks/, configs/, results/, provenance/, scripts/, etc.), plutôt que l'archive ZIP externe elle-même. Conserver l'arborescence. Le ZIP interne original_numeric_artifacts.zip fait partie du dépôt.
3. Avec GitHub Desktop, ajouter le dossier local, créer le premier commit, puis publier en mode privé. Ou utiliser Git dans ce dossier : `git init`, `git add .`, `git commit -m "Add RTDNS reproducibility materials"`, puis suivre les instructions du dépôt GitHub pour le remote. Ne pas exécuter la commande de création à nouveau si un dépôt existe déjà.
4. Vérifier la page README et exécuter `python scripts/verify_results.py` et `python scripts/reproduce_tables.py` (sans GPU).
5. Ne pas ajouter de contrats bruts, clés API, caches, checkpoints ou fichiers de plus grande taille sans examen des droits et du stockage. Les sauvegardes Kaggle sont distinctes du dépôt de code.
6. Confirmer les licences et l'accord des coauteurs, puis déposer les éléments manquants disponibles, publier une release (par exemple v1.0.0), idéalement lui attribuer un DOI via une archive pérenne.
7. Communiquer l'URL du dépôt/release pour compléter le Data Availability Statement du manuscrit.

Le dépôt privé peut être préparé immédiatement. La validation de la redistribution avant passage en public, et la finalisation de la déclaration de disponibilité, restent nécessaires.
