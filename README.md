# Два микросервиса FastAPI

ToDo — CRUD задач. Short URL — создание коротких ссылок, редирект и JSON-информация. Каждый сервис использует отдельную SQLite-базу, таблицы создаются при старте.

## Локальный запуск без Docker (Python 3.12)
Из корня проекта в PowerShell:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r todo_app/requirements.txt
.\.venv\Scripts\python.exe -m uvicorn todo_app.main:app --port 8000
```
В другом терминале из корня:
```powershell
.\.venv\Scripts\python.exe -m uvicorn shorturl_app.main:app --port 8001
```

## Docker
Запустите Docker Desktop. Из корня проекта:
```sh
docker volume create todo_data
docker volume create shorturl_data
docker build -t todo-service:latest todo_app/
docker build -t shorturl-service:latest shorturl_app/
docker run -d --name todo -p 8000:80 -v todo_data:/app/data todo-service:latest
docker run -d --name shorturl -p 8001:80 -v shorturl_data:/app/data shorturl-service:latest
```
Перед запуском Docker остановите локальные Uvicorn, если они занимают порты.

## Проверка через Swagger
- http://localhost:8000/docs — POST /items с телом `{"title":"Учеба","completed":false}`, GET /items, GET /items/{item_id}, PUT /items/{item_id}, DELETE /items/{item_id}.
- http://localhost:8001/docs — POST /shorten с телом `{"url":"https://example.com/"}`, GET /stats/{short_id}. Откройте возвращённый short_url в браузере для проверки редиректа.
- Создайте задачу и ссылку, запомните ID. Выполните `docker restart todo shorturl` и повторите GET-запросы. Для более строгой проверки удалите контейнеры командой `docker rm -f todo shorturl`, повторите обе команды docker run и проверьте данные. Не удаляйте тома.

## Автоматические тесты
```powershell
.\.venv\Scripts\python.exe -m pip install httpx
.\.venv\Scripts\python.exe -m unittest -v test_services
```
Тесты используют временную SQLite-базу и повторный запуск lifespan, не Docker.

## GitHub
Создайте пустой публичный репозиторий my-fastapi-project без README. Замените YOUR_GITHUB на свой логин:
```sh
git init
git add .
git commit -m "Implement FastAPI microservices"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB/my-fastapi-project.git
git push -u origin main
```

## Docker Hub
Создайте публичные репозитории todo-service и shorturl-service. Замените YOUR_HUB на свой логин (нижний регистр):
```sh
docker login
docker build -t YOUR_HUB/todo-service:latest todo_app/
docker build -t YOUR_HUB/shorturl-service:latest shorturl_app/
docker push YOUR_HUB/todo-service:latest
docker push YOUR_HUB/shorturl-service:latest
```
Для запуска опубликованных образов используйте те же команды docker run, заменив имена образов на YOUR_HUB/todo-service:latest и YOUR_HUB/shorturl-service:latest. На новом хосте предварительно создайте тома.

## Ссылки для отчёта (заполнить после публикации)
- https://github.com/YOUR_GITHUB/my-fastapi-project
- https://hub.docker.com/r/YOUR_HUB/todo-service
- https://hub.docker.com/r/YOUR_HUB/shorturl-service
