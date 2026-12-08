# FastAPI Microservices

Проект состоит из двух независимых микросервисов на FastAPI:

- **ToDo** — создание, получение, обновление и удаление задач.
- **Short URL** — сокращение URL, перенаправление и получение информации о ссылках.

Для хранения данных используется SQLite.

## Локальный запуск

Для запуска необходим Python 3.12.

В корневой директории проекта создайте виртуальное окружение и установите зависимости:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r todo_app/requirements.txt
.\.venv\Scripts\python.exe -m pip install -r shorturl_app/requirements.txt
```

Запустите ToDo-сервис:

```powershell
.\.venv\Scripts\python.exe -m uvicorn todo_app.main:app --port 8000
```

В отдельном терминале запустите Short URL:

```powershell
.\.venv\Scripts\python.exe -m uvicorn shorturl_app.main:app --port 8001
```

## Запуск через Docker

Для запуска необходим Docker.

Создайте именованные тома:

```bash
docker volume create todo_data
docker volume create shorturl_data
```

Соберите Docker-образы:

```bash
docker build -t todo-service todo_app/
docker build -t shorturl-service shorturl_app/
```

Запустите контейнеры:

```bash
docker run -d --name todo -p 8000:80 -v todo_data:/app/data todo-service
docker run -d --name shorturl -p 8001:80 -v shorturl_data:/app/data shorturl-service
```

Для остановки контейнеров:

```bash
docker stop todo shorturl
```

Для повторного запуска:

```bash
docker start todo shorturl
```

Данные SQLite сохраняются в именованных Docker-томах.

## Документация API

После запуска сервисов документация Swagger UI доступна по адресам:

- ToDo: http://localhost:8000/docs
- Short URL: http://localhost:8001/docs

Локальный запуск и запуск через Docker используют одинаковые порты, поэтому одновременно запускать их не следует.
