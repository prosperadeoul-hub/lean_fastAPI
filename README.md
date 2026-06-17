# Projet: Pour apprendre FastApi j'ai décidé de mettre une api de gestion de tache

## Modèle de données:
Une tache est composée des champs suivants
 - Un id
 - Un titre
 - Une description
 - Un statut(en cours, terminé ou annulé)
 - Une date d'échéance
 - Une date de création
 - Une date de dernière mise à jour

## Fonctionnalités à implémenter
 * Pour tout le monde
  - Lister toutes les taches (GET/taches)

 * Pour un utilisateur connecté
  - Créer une tache (POST/taches)
  - Consulter le détail d'une tache (GET/taches/{id})
  - Modifier une tache (PUT/taches/{id})
  - Supprimer une tache (DELETE/taches/{id})

### Elements techniques
 - Framework API: FastAPI
 - Serveur: uvicorn
 - Base de données: POSTEGRE
 - ORM: SQLAlchemy
 - Gestion des migrations de la base: Alembic
 - Vaalidation des données entre le client et le serveur: Pydantic, intégré à FastAPI

### Critères de qualité
 - Validation stricte du format des données entrantes
 - Gestion appropriée des erreurs
 - Code organisé et modulaire