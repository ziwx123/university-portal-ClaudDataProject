# Université de Boumerdès (UMBB) - Flask + PostgreSQL

Projet Cloud Computing (données fictives).

## Lancer avec Docker (VM Ubuntu)
    cp .env.example .env      # puis modifier les mots de passe
    docker compose up -d --build
    curl http://localhost:8000/health
    # depuis le PC hôte : http://IP_VM:8000

## Vérifier la base
    docker compose exec db psql -U univ -d univ -c "SELECT * FROM announcements;"

## Test de persistance
    docker compose rm -sf db && docker compose up -d db
    # NE PAS faire "docker compose down -v" (supprime le volume)

## Render
Build: pip install -r requirements.txt
Start: gunicorn wsgi:app
Variables: DATABASE_URL (Internal URL Render), SECRET_KEY, ADMIN_USER, ADMIN_PASS
Health check: /health
