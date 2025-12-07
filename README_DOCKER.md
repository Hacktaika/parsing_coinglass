# Инструкция по деплою через Docker

## Требования

- Docker и Docker Compose установлены на сервере
- Файл `.env` с необходимыми переменными окружения
- Файл `cred.json` с учетными данными Google API

## Подготовка

1. **Создайте файл `.env`** в корне проекта со следующим содержимым:
```env
BOT_TOKEN=your_telegram_bot_token
CHAT_ID=your_telegram_chat_id
SPREAD_SHEET_NAME=your_google_sheet_id
HEADLESS=true
```

2. **Убедитесь, что файл `cred.json`** находится в корне проекта

## Сборка и запуск

### Вариант 1: Использование Docker Compose (рекомендуется)

```bash
# Сборка образа
docker-compose build

# Запуск контейнера
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Остановка контейнера
docker-compose down

docker build -t parsing-cripto .
docker run -d --name parsing-cripto --env-file .env -v ${PWD}/logs:/app/logs -v ${PWD}/thresholds.json:/app/thresholds.json parsing-cripto


docker build -t parsing-cripto . && docker stop parsing-cripto 2>/dev/null; docker rm parsing-cripto 2>/dev/null; docker run -d --name parsing-cripto --env-file .env -v ${PWD}/logs:/app/logs -v ${PWD}/thresholds.json:/app/thresholds.json:ro parsing-cripto
```

### Вариант 2: Использование Docker напрямую

```bash
# Сборка образа
docker build -t parsing-cripto .

# Запуск контейнера
docker run -d \
  --name parsing-cripto \
  --restart unless-stopped \
  --env-file .env \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/thresholds.json:/app/thresholds.json \
  parsing-cripto

# Просмотр логов
docker logs -f parsing-cripto

# Остановка контейнера
docker stop parsing-cripto
docker rm parsing-cripto
```

## Управление контейнером

```bash
# Перезапуск контейнера
docker-compose restart

# Остановка контейнера
docker-compose stop

# Просмотр статуса
docker-compose ps

# Просмотр логов в реальном времени
docker-compose logs -f parsing-cripto

# Вход в контейнер (для отладки)
docker-compose exec parsing-cripto /bin/bash
```

## Мониторинг

Логи сохраняются в:
- Контейнер: `/app/logs/app.log`
- Хост: `./logs/app.log` (если смонтирован volume)

Просмотр логов на хосте:
```bash
tail -f logs/app.log
```

## Обновление

```bash
# Остановить контейнер
docker-compose down

# Обновить код (git pull или копирование файлов)

# Пересобрать образ
docker-compose build

# Запустить снова
docker-compose up -d
```

## Переменные окружения

- `HEADLESS` - режим браузера (true/false, по умолчанию true)
- `BOT_TOKEN` - токен Telegram бота (обязательно)
- `CHAT_ID` - ID чата Telegram (обязательно)
- `SPREAD_SHEET_NAME` - ID Google таблицы (обязательно)

## Решение проблем

### Контейнер не запускается

```bash
# Проверьте логи
docker-compose logs parsing-cripto

# Проверьте, что .env файл существует и содержит все необходимые переменные
cat .env
```

### Браузер не запускается

```bash
# Войдите в контейнер и проверьте установку Playwright
docker-compose exec parsing-cripto bash
playwright install chromium
playwright install-deps chromium
```

### Проблемы с правами доступа

```bash
# Убедитесь, что директория logs существует и доступна для записи
mkdir -p logs
chmod 777 logs
```

## Автозапуск при перезагрузке сервера

Docker Compose с `restart: unless-stopped` автоматически перезапустит контейнер при перезагрузке сервера.

Для дополнительной надежности можно использовать systemd:

Создайте файл `/etc/systemd/system/parsing-cripto.service`:

```ini
[Unit]
Description=Parsing Cripto Docker Container
Requires=docker.service
After=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/path/to/parsing_cripto
ExecStart=/usr/bin/docker-compose up -d
ExecStop=/usr/bin/docker-compose down
TimeoutStartSec=0

[Install]
WantedBy=multi-user.target
```

Затем:
```bash
sudo systemctl enable parsing-cripto.service
sudo systemctl start parsing-cripto.service
```

