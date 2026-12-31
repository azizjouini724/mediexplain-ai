# MediExplain AI

## Description

**MediExplain AI** est une application web expérimentale basée sur l'intelligence artificielle générative (Generative AI), conçue pour aider les utilisateurs à comprendre des documents médicaux et des informations de santé rédigés dans un langage technique.

L'application utilise un modèle de langage (LLM) accessible via une API distante afin de reformuler et d'expliquer les termes médicaux de manière simple, claire et accessible.

Le projet intégrera progressivement une architecture **RAG (Retrieval-Augmented Generation)** permettant de rechercher des informations pertinentes dans des documents de référence médicaux, puis de les utiliser comme contexte pour générer des réponses mieux contextualisées et accompagnées de sources.

MediExplain AI est avant tout un projet d'apprentissage pratique visant à découvrir les concepts fondamentaux de la Generative AI à travers le développement d'une application réelle.

## Objectifs d'apprentissage

Ce projet a pour objectif de développer des compétences pratiques dans les domaines suivants :

- Comprendre les principes fondamentaux de l'intelligence artificielle générative et des LLM.
- Comprendre le fonctionnement des API d'intelligence artificielle et leur intégration dans une application.
- Maîtriser les bases du Prompt Engineering.
- Comprendre les Embeddings et la recherche sémantique.
- Apprendre à construire un système RAG (Retrieval-Augmented Generation).
- Découvrir le traitement et l'extraction de texte depuis des fichiers PDF.
- Comprendre le rôle d'une base de données vectorielle avec ChromaDB.
- Apprendre à limiter les hallucinations en utilisant des sources documentaires.
- Appliquer une architecture logicielle organisée et maintenable.
- Développer, tester et documenter une application complète avec Git et GitHub.

## Fonctionnalités du MVP

La première version (MVP) de MediExplain AI sera développée progressivement autour des fonctionnalités suivantes :

- **Interaction avec l'IA :** permettre à l'utilisateur de poser des questions sur des informations médicales.
- **Explication simplifiée :** reformuler les termes et passages médicaux dans un langage facile à comprendre.
- **Intégration d'un LLM distant :** communiquer avec un modèle d'intelligence artificielle via une API.
- **Interface web :** proposer une interface simple, claire et responsive.
- **Gestion des erreurs :** gérer les problèmes de connexion, les réponses invalides et les limites des API.
- **Support multilingue :** privilégier le français et explorer la prise en charge de l'arabe selon les capacités du modèle.
- **RAG :** extraire le contenu de documents PDF, le découper en fragments (chunks), générer des embeddings et stocker les vecteurs dans ChromaDB.
- **Recherche sémantique :** retrouver les passages les plus pertinents pour répondre à une question.
- **Réponses contextualisées :** utiliser les passages récupérés pour générer des explications fondées sur les documents disponibles.
- **Références documentaires :** présenter les sources utilisées dans les réponses.
- **Gestion de l'incertitude :** éviter de générer une réponse lorsque les documents disponibles ne fournissent pas suffisamment d'informations.

## Limites médicales

MediExplain AI est un prototype éducatif destiné à l'explication et à la compréhension d'informations médicales. Il ne constitue pas un dispositif médical et ne remplace pas l'avis d'un professionnel de santé.

L'application respecte les limites suivantes :

- Elle ne fournit aucun diagnostic médical.
- Elle ne recommande aucun traitement ni médicament.
- Elle ne propose aucune posologie.
- Elle ne remplace jamais une consultation médicale.
- Elle ne traite pas les situations d'urgence médicale.
- Elle doit signaler ses limites lorsque les informations disponibles sont insuffisantes.
- Les décisions concernant la santé doivent toujours être prises avec l'aide d'un professionnel de santé.
- Les tests doivent utiliser uniquement des documents publics, fictifs ou anonymisés. Aucun véritable dossier médical contenant des données personnelles ne doit être utilisé.

**Avertissement :** les réponses générées par l'intelligence artificielle peuvent contenir des erreurs. Les informations fournies par MediExplain AI doivent toujours être vérifiées auprès d'un professionnel de santé.
## Installation (Windows, PowerShell)

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Créer `backend/.env` avec sa propre clé Google AI Studio :

```
GEMINI_API_KEY=votre_cle
```

## Lancement

```powershell
uvicorn app.main:app --reload
```

Documentation interactive : http://127.0.0.1:8000/docs

## État actuel

Le backend répond via Gemini. L'interface web et le RAG ne sont pas encore développés. Au niveau gratuit, ne saisir que des données fictives.