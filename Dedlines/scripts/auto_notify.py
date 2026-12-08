#!/usr/bin/env python3
"""
Авто-уведомления о дедлайнах
Запускается по расписанию (cron) для напоминаний
"""

import os
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import platform

# Путь к файлу задач
TASKS_FILE = Path.home() / "Obsidian" / "Dedlines" / "tasks.json"
TODOS_FILE = Path.home() / "Obsidian" / "Dedlines" / "todos.md"

def get_today_date():
    return datetime.now().strftime("%Y-%m-%d")

def get_tomorrow_date():
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow.strftime("%Y-%m-%d")

def check_deadlines():
    """Проверить дедлайны и показать уведомления"""
    
    if not TASKS_FILE.exists():
        print("Файл задач не найден!")
        return
    
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        data = f.read()
    
    import json
    tasks = json.loads(data)
    
    today = get_today_date()
    tomorrow = get_tomorrow_date()
    
    # Проверка дедлайнов на сегодня
    print(f"\n🔍 Проверка дедлайнов на {today}...")
    
    for task in tasks.get("tasks", []):
        if task["date"] == today and not task.get("completed", False):
            title = task["title"]
            description = task.get("description", "")
            
            print(f"\n⚠️  ДЕДЛАЙН СЕГОДНЯ:")
            print(f"   📌 {title}")
            if description:
                print(f"   ℹ️  {description}")
            
            # Показать уведомление в macOS
            try:
                if platform.system() == "Darwin":
                    subprocess.run(["osascript", "-e", 
                        f'display notification "{title}: Не забудьте выполнить задание!" '
                        f'with title "⏰ Напоминание о дедлайне" sound effect "Subtle"'], 
                        check=True)
            except:
                pass
    
    # Проверка завтрашних задач
    print(f"\n📅 Завтра ({tomorrow}) у вас есть задачи:")
    
    for task in tasks.get("tasks", []):
        if task["date"] == tomorrow and not task.get("completed", False):
            title = task["title"]
            print(f"   ⏳ {title}")

def show_daily_summary():
    """Показать ежедневный свод"""
    
    if not TASKS_FILE.exists():
        print("Нет сохранённых задач!")
        return
    
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        import json
        tasks = json.loads(f.read())
    
    today = get_today_date()
    tomorrow = get_tomorrow_date()
    
    print("\n" + "="*50)
    print("📊 ЕЖЕДНЕВНЫЙ СВОД")
    print("="*50)
    
    # Задачи на сегодня
    today_tasks = [t for t in tasks.get("tasks", []) if t["date"] == today]
    completed_today = len([t for t in today_tasks if t.get("completed")])
    
    print(f"\n📅 Сегодня ({today}): {len(today_tasks)} задач")
    for task in today_tasks:
        status = "✅" if task.get("completed") else "⏳"
        print(f"   {status} {task['title']}")
    
    # Задачи на завтра
    tomorrow_tasks = [t for t in tasks.get("tasks", []) if t["date"] == tomorrow]
    print(f"\n📅 Завтра ({tomorrow}): {len(tomorrow_tasks)} задач")
    for task in tomorrow_tasks:
        status = "✅" if task.get("completed") else "⏳"
        print(f"   {status} {task['title']}")

def main():
    """Основная функция"""
    
    print("\n🎯 DEDLINE AUTO-NOTIFY")
    print("="*50)
    
    choice = input("1. Проверить дедлайны\n2. Показать свод\n3. Выйти\nВыбор: ").strip()
    
    if choice == "1":
        check_deadlines()
    elif choice == "2":
        show_daily_summary()
    else:
        print("До свидания!")

if __name__ == "__main__":
    main()