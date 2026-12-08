# 🛠️ Настройка авто-напоминаний

## 📋 Что нужно сделать

### 1. Первый запуск

```bash
cd ~/Obsidian/Dedlines
python3 dedline_manager.py
```

Выберите пункт `1` и добавьте первое задание!

### 2. Настроить автоматические уведомления (опционально)

#### Вариант А: Через cron (macOS/Linux)

Откройте Терминал и выполните:

```bash
# Добавить в crontab для проверки раз в час
crontab -e

# Добавить эту строку:
0 * * * * /usr/bin/python3 ~/Obsidian/Dedlines/scripts/auto_notify.py 2>/dev/null
```

#### Вариант Б: Через LaunchAgent (macOS)

Создайте файл `~/Library/LaunchAgents/com.dedline.notify.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
    <dict>
        <key>Label</key>
        <string>com.dedline.notify</string>
        <key>ProgramArguments</key>
        <array>
            <string>/usr/bin/python3</string>
            <string>~/Obsidian/Dedlines/scripts/auto_notify.py</string>
        </array>
        <key>StartInterval</key>
        <integer>3600</integer> <!-- раз в час -->
    </dict>
</plist>
```

Затем запустите:

```bash
launchctl load ~/Library/LaunchAgents/com.dedline.notify.plist
```

### 3. Настроить уведомления в macOS

1. **Системные настройки** → **Уведомления**
2. Найдите Python и разрешите уведомления
3. Или используйте **Конфиденциальность и безопасность** → **Уведомления**

## 📱 Быстрые команды для добавления заданий

Вы можете создать алиасы в терминале:

```bash
# Добавить задание на сегодня
alias add-today='python3 ~/Obsidian/Dedlines/dedline_manager.py <<EOF
1
Математика - параграф 5-7
Решить упражнения 10, 12, 14
EOF'

# Или просто использовать скрипт интерактивно
```

## 🎯 Интеграция с Obsidian

### Подключение папки в Obsidian:

1. Откройте Obsidian
2. **Настройки** → **Папка заметок** → **Подключить локальную папку**
3. Выберите `~/Obsidian/Dedlines`

Теперь все ваши задания будут видны в Obsidian!

### Коммит изменений:

После добавления заданий используйте пункт `6` в меню скрипта, чтобы подготовить изменения для синхронизации с другими устройствами.

## 🔔 Примеры уведомлений

Приложение покажет системные уведомления macOS при:
- Проверке дедлайнов на сегодня
- Ежедневном сводном сообщении

Убедитесь, что Python разрешён в настройках конфиденциальности!
