```shell
blog_on_simple_clean_architecture/
├── app/ # Основная директория приложения
│   ├── __init__.py
│   ├── main.py # Главный файл FastAPI приложения, инициализация роутеров
│   │
│   ├── presentation/ # Презентационный слой: Обработка HTTP-запросов и ответов
│   │   ├── __init__.py
│   │   ├── dependencies.py # (Новый) Зависимости, специфичные для роутеров (например, получение сервисов), для ясности
│   │   └── routers/ # FastAPI APIRouters, определяющие API endpoints
│   │       ├── __init__.py
│   │       ├── categories.py # API-маршруты для категорий. Используют CategoryService.
│   │       └── posts.py # API-маршруты для постов. Используют PostService.
│   │
│   ├── application/ # Слой приложения: Сценарии использования и DTO. Координирует доменную логику.
│   │   ├── __init__.py
│   │   ├── services/ # Сервисы приложения (Use Cases), реализующие конкретные бизнес-операции
│   │   │   ├── __init__.py
│   │   │   ├── categories.py # Сервис для операций с категориями (например, create_category, get_category_by_id)
│   │   │   └── posts.py # Сервис для операций с постами (например, create_post, get_all_posts)
│   │   └── schemas/ # Pydantic схемы (DTO - Data Transfer Objects). Используются для валидации ввода и форматирования вывода API.
│   │       ├── __init__.py
│   │       ├── category.py # Pydantic схемы для Category (CategoryCreate, CategoryResponse)
│   │       └── post.py # Pydantic схемы для Post (PostCreate, PostResponse)
│   │
│   ├── domain/ # Доменный слой: Ядро приложения, чистые бизнес-правила и модели
│   │   ├── __init__.py
│   │   ├── models/ # Чистые доменные сущности (Python-классы/dataclasses), НЕ зависящие от ORM или БД.
│   │   │   ├── __init__.py
│   │   │   ├── category.py # Чистая доменная сущность "Категория"
│   │   │   └── post.py # Чистая доменная сущность "Пост"
│   │   └── repositories/ # Абстрактные интерфейсы репозиториев (Порты). Определяют контракты для доступа к данным.
│   │       ├── __init__.py
│   │       ├── categories.py # Интерфейс ICategoryRepository (например, абстрактный класс)
│   │       └── posts.py # Интерфейс IPostRepository (например, абстрактный класс)
│   │
│   ├── infrastructure/ # Инфраструктурный слой: Детали реализации (БД, внешние API, конкретные репозитории).
│   │   ├── __init__.py
│   │   ├── persistence/ # Реализации механизмов постоянного хранения данных
│   │   │   ├── __init__.py
│   │   │   └── sqlalchemy/ # Конкретная реализация ORM с использованием SQLAlchemy
│   │   │       ├── __init__.py
│   │   │       ├── models.py # SQLAlchemy ORM-модели (НЕ доменные сущности)
│   │   │       ├── category_repository.py # Реализация ICategoryRepository для SQLAlchemy. Ответственность: преобразование ORM-моделей в доменные сущности и обратно.
│   │   │       └── post_repository.py # Реализация IPostRepository для SQLAlchemy. Ответственность: преобразование ORM-моделей в доменные сущности и обратно.
│   │   └── database/ # Настройка подключения к БД и общие зависимости
│   │       ├── __init__.py
│   │       ├── dependencies.py # Функции-зависимости FastAPI (get_db_session, get_category_repo_impl и т.д.)
│   │       └── connection.py # Настройка движка БД и фабрики сессий SQLAlchemy
└── requirements.txt # Список зависимостей проекта
```
