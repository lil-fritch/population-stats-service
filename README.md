# Population Stats Service

Асинхронний сервіс для збору, збереження та аналізу даних про населення країн.
Проєкт розроблено в рамках тестового завдання.

## 🚀 Швидкий старт (Quick Start)

Проєкт налаштований для запуску "з коробки". Вам потрібен лише встановлений **Docker** та **Docker Compose**.

1.  **Клонуйте репозиторій:**

    ```bash
    git clone https://github.com/lil-fritch/population-stats-service
    cd population-stats-service
    ```

2.  **Зберіть дані (Scrape & Save):**
    Ця команда завантажує дані з джерела (за замовчуванням Wikipedia), парсить їх і зберігає в PostgreSQL.

    ```bash
    docker-compose up --build get_data
    ```

3.  **Виведіть звіт (Aggregated Report):**
    Ця команда виконує складний SQL-запит для агрегації даних і виводить статистику по регіонах у консоль.

    ```bash
    docker-compose up print_data
    ```

-----

## ⚙️ Налаштування (Configuration)

За замовчуванням сервіс використовує вбудовані налаштування. Створення файлу `.env` **не є обов'язковим** для запуску, але дозволяє змінити джерело даних або параметри бази даних.

Щоб змінити налаштування, створіть файл `.env` у корені проєкту:

```env
# Вибір джерела даних (один з перелічених нижче)
SOURCE_URL=https://statisticstimes.com/demographics/countries-by-population.php

# Налаштування бази даних (якщо хочете змінити стандартні)
POSTGRES_USER=custom_user
POSTGRES_PASSWORD=custom_password
POSTGRES_DB=population_db
POSTGRES_PORT=5433
```

### Підтримувані джерела (`SOURCE_URL`):

1.  **Wikipedia (Default)**

      * URL: `https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959`

2.  **StatisticsTimes**

      * URL: `https://statisticstimes.com/demographics/countries-by-population.php`

3.  **Worldometers**

      * URL: `https://www.worldometers.info/world-population/population-by-country/`
      * *Особливості:* Джерело не містить інформації про регіони. Сервіс автоматично підтягує регіони з локальної бази даних (якщо ви попередньо завантажили дані з Wiki або StatisticsTimes).

-----

## 🛠 Технологічний стек

  * **Python 3.11**
  * **Docker & Docker Compose** — оркестрація та ізоляція.
  * **SQLAlchemy (Async)** — ORM для роботи з базою даних.
  * **asyncpg** — швидкий асинхронний драйвер для PostgreSQL.
  * **aiohttp** — асинхронні HTTP запити.
  * **BeautifulSoup4** — парсинг HTML.
  * **Pydantic Settings** — управління конфігурацією.

## 📂 Особливості реалізації

  * **OOP & Patterns:** Використано патерни *Strategy* (для парсерів) та *Manager/Repository* (для роботи з даними).
  * **Clean SQL:** Агрегація даних (суми, пошук min/max країни в регіоні) виконується **одним SQL запитом** з використанням віконних функцій (`Window Functions`).
  * **Raw Data Storage:** Дані зберігаються в базі неагрегованими (окремі записи для кожної країни).
  * **Smart Region Filling:** Реалізовано логіку автоматичного заповнення регіонів для джерел, де ця інформація відсутня.

## 🗂 Структура проєкту

```text
.
├── app/
│   ├── scrapers/      # Логіка парсингу різних сайтів
│   ├── config.py      # Налаштування (Pydantic)
│   ├── db.py          # Підключення до БД
│   ├── main.py        # Точка входу (CLI)
│   ├── manager.py     # Бізнес-логіка та SQL запити
│   └── models.py      # SQLAlchemy моделі
├── docker-compose.yml # Конфігурація сервісів
├── Dockerfile         # Опис образу Python
└── requirements.txt   # Залежності
```
