# 🏙️ Urban Catalog — REST API справочник организаций, зданий и видов деятельности

## 📖 Описание проекта

**Urban Catalog** — REST API приложение для управления справочником **Организаций**, **Зданий** и **Видов деятельности**.
Проект реализован с использованием **FastAPI**, **SQLAlchemy (async)**, **Alembic** и архитектуры **DDD (Domain-Driven Design)**.

API позволяет:

* управлять организациями и их видами деятельности;
* хранить иерархию видов деятельности (до 3 уровней вложенности);
* искать организации по названию, адресу, виду деятельности или геолокации.

---

## ⚙️ Технологический стек

* **Python 3.11+**
* **FastAPI**
* **SQLAlchemy 2.0**
* **Alembic**
* **PostgreSQL (+PostGIS)**
* **Docker / Docker Compose**


---

## 🧱 Архитектура проекта

```
src/urban_catalog/
├── domain/                     # Доменная модель
│   ├── entities/               # Activity, Building, Organisation
│   ├── repositories/           # Интерфейсы репозиториев
│   └── value_objects.py        # Объекты-значения (например, Coordinates)
│
├── application/                # Прикладной уровень (бизнес-логика)
│   └── services/               # ActivityService, OrganisationService
│
├── infrastructure/             # Инфраструктура
│   ├── database/sql/           # SQLAlchemy + Alembic + PostgreSQL
│   │   ├── models/             # ORM модели
│   │   ├── repositories/       # Реализация репозиториев
│   │   ├── core.py             # Подключение к БД
│   │   ├── mapper.py           # ORM ↔ Domain
│   │   └── alembic/versions/   # Миграции Alembic
│   └── config.py               # Настройки (.env)
│
└── presentation/               # Слой представления (API)
    └── api/
        ├── routes/             # FastAPI маршруты
        ├── schemas/            # Pydantic-схемы
        ├── db_depends.py       # Зависимости БД
        ├── security.py         # API-ключ
        └── app.py              # Точка входа FastAPI
```

---

## 🧩 Доменные сущности

### ⚙️ Activity

Классификация рода деятельности организаций.

* `value`: название (например, “Молочная продукция”)
* `parent_uid`: ссылка на родительскую деятельность
* `children`: дочерние активности

### 🏠 Building

* `address`: строка адреса
* `coordinates`: широта и долгота

### 🏢 Organisation

* `name`: название организации
* `telephone_numbers`: список телефонов
* `building`: объект Building
* `activities`: список Activity

---

## 🚀 Запуск проекта

### 1️⃣ Клонировать репозиторий

```bash
git clone https://github.com/arhipov-om/urban_catalog.git
cd urban_catalog
```

### 2️⃣ Создать `.env` файл

```bash
cp .env.example .env
```

Пример:

```
DB_TYPE=postgresql
DB_DRIVER=asyncpg
DB_HOST=pg
DB_PORT=5432
DB_USER=user
DB_PASS=password
DB_NAME=urban_catalog

X_API_KEY=my_static_api_key
```

### 3️⃣ Собрать и запустить проект

```bash
docker compose up --build
```

После сборки API будет доступно по адресу:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 📚 Документация API

* Swagger UI — [http://localhost:8000/docs](http://localhost:8000/docs)
* Redoc — [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🔑 Авторизация

Все запросы к API требуют заголовок:

```
X-API-Key: my_static_api_key
```

---

## 🧠 Основные эндпоинты

| Метод  | URL                       | Описание                           |
| ------ | ------------------------- | ---------------------------------- |
| `POST` | `/api/activities/`        | Создать новый вид деятельности     |
| `POST` | `/api/organisations/`     | Добавить организацию               |
| `GET`  | `/api/organisations/`     | Поиск организаций по фильтрам      |
| `GET`  | `/api/organisations/geo`  | Поиск организаций по геолокации    |

---

## 📦 Пример запроса

### Добавление организации

```http
POST /api/organisations/
X-API-Key: my_static_api_key
Content-Type: application/json

{
  "name": "ООО Рога и Копыта",
  "telephone_numbers": ["2-222-222", "8-923-666-13-13"],
  "building": {
    "address": "г. Москва, ул. Ленина, 1",
    "coordinates": {"latitude": 55.751244, "longitude": 37.618423}
  },
  "activities": [
    {
      "value": "Мясная продукция",
      "parent_value": "Еда"
    }
  ]
}
```

---

## 🧰 Миграции Alembic

Директория миграций:
`src/urban_catalog/infrastructure/database/sql/alembic/versions/`
Пример миграции:
`2025_10_26_1118-bd415c5491f2_init.py`
