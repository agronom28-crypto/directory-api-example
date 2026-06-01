# Directory API — Django DRF + PostgreSQL + Docker

Фрагмент бэкенда справочника/каталога. Стек:

- **Backend:** Django 4.2, Django REST Framework
- **Database:** PostgreSQL 15
- **Infrastructure:** Docker, Nginx, imgproxy, S3
- **Auth:** JWT (SimpleJWT)

## Структура

```
backend/
  entries/
    models.py        — Category, Entry
    serializers.py   — list / detail / create
    views.py         — GenericAPIView с фильтрами, поиском
docker-compose.yml   — db, backend, frontend, nginx, imgproxy
```

## API эндпоинты

| Method | URL | Описание |
|--------|-----|----------|
| GET | `/api/categories/` | Дерево категорий |
| GET | `/api/entries/` | Список карточек (фильтр, поиск) |
| GET | `/api/entries/<slug>/` | Детальная карточка |
| POST | `/api/entries/` | Создать карточку (auth) |

## Запуск

```bash
cp .env.example .env
docker compose up -d --build
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py createsuperuser
```
