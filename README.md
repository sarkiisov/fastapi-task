# 📘 Glossary API

1. Создание виртуальной среды virtualenv

```
python -m venv venv
```

2. Активация окружения

```
# Linux / macOS
source venv/bin/activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

3. Установка зависимостей

```
pip install -r requirements.txt
```

4. Создание файла базы данных glossary.db в корне проекта

```
touch glossary.db           # Linux / macOS
type nul > glossary.db      # Windows
```

5. Запуск с помощью Docker Compose

```
docker compose up -d
# http://localhost:8000/docs
```
