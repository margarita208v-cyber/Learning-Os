#!/usr/bin/env python3
"""
Dedline Manager - Напоминалка для дз и дедлайнов с интеграцией в Obsidian
"""

import os
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import json
import platform

# Путь к папке с напоминаниями (Learning-Os)
OBSIDIAN_DEDLINES_DIR = Path.home() / "Learning-Os" / "Dedlines"
SCRIPTS_DIR = OBSIDIAN_DEDLINES_DIR / "scripts"
TODOS_FILE = SCRIPTS_DIR / "todos.md"
TASKS_FILE = SCRIPTS_DIR / "tasks.json"

def get_today_date():
    """Получить сегодняшнюю дату в формате YYYY-MM-DD"""
    return datetime.now().strftime("%Y-%m-%d")

def get_tomorrow_date():
    """Получить завтрашнюю дату"""
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow.strftime("%Y-%m-%d")

def create_todo_entry(title, description="", deadline=None, priority="medium"):
    """Создать запись в todos.md"""
    today = get_today_date()
    
    if not TODOS_FILE.exists():
        write_todos_file(today)
    
    # Добавить новую запись
    new_line = f"- [{priority}] {title} ({today})\n  - {description}\n"
    
    with open(TODOS_FILE, "a", encoding="utf-8") as f:
        f.write(new_line)

def write_todos_file(today):
    """Записать файл todos.md с сегодняшней датой"""
    content = f"# Задачи на {today}\n\n"
    
    # Добавить раздел для задач
    content += "## 📚 Домашние задания и дедлайны\n\n"
    content += "### Сегодня\n\n"
    
    if TODOS_FILE.exists():
        with open(TODOS_FILE, "r", encoding="utf-8") as f:
            content += f.read()
    
    # Добавить раздел для завтрашних задач
    tomorrow = get_tomorrow_date()
    content += f"\n### Завтра ({tomorrow})\n\n"
    
    if TASKS_FILE.exists():
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)
            for task in tasks.get("tasks", []):
                if task["date"] == tomorrow:
                    status = "✅" if task.get("completed", False) else "⏳"
                    content += f"{status} {task['title']}\n"
    
    with open(TODOS_FILE, "w", encoding="utf-8") as f:
        f.write(content)

def add_task(title, description="", date=None):
    """Добавить задачу в tasks.json"""
    if not TASKS_FILE.exists():
        write_tasks_file()
    
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    task = {
        "title": title,
        "description": description,
        "date": date or get_today_date(),
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    
    if "tasks" not in data:
        data["tasks"] = []
    
    data["tasks"].append(task)
    
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def write_tasks_file():
    """Записать файл tasks.json"""
    if not TASKS_FILE.exists():
        return
    
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    today = get_today_date()
    tomorrow = get_tomorrow_date()
    
    content = {
        "tasks": [],
        "today": [],
        "tomorrow": []
    }
    
    for task in data.get("tasks", []):
        if task["date"] == today:
            content["today"].append(task)
        elif task["date"] == tomorrow:
            content["tomorrow"].append(task)
    
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(content, f, indent=2, ensure_ascii=False)

def mark_task_completed(title):
    """Отметить задачу как выполненную"""
    if not TASKS_FILE.exists():
        return
    
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    for task in data.get("tasks", []):
        if task["title"] == title and not task.get("completed", False):
            task["completed"] = True
    
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def show_notification(title, message):
    """Показать уведомление в macOS"""
    try:
        # Проверка платформы
        if platform.system() == "Darwin":  # macOS
            subprocess.run(["osascript", "-e", 
                f'display notification "{message}" with title "{title}" '
                f'sound effect "Subtle"'], check=True)
        else:
            print(f"[Уведомление] {title}: {message}")
    except Exception as e:
        print(f"Ошибка уведомления: {e}")

def commit_to_obsidian():
    """Коммитить изменения в Obsidian (если настроен git)"""
    try:
        # Проверка, есть ли git репозиторий
        if OBSIDIAN_DEDLINES_DIR.exists():
            result = subprocess.run(
                ["git", "status"],
                cwd=OBSIDIAN_DEDLINES_DIR,
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                print("Изменения в папке Obsidian/Dedlines готовы к коммиту!")
                print(f"Путь: {OBSIDIAN_DEDLINES_DIR}")
                
                # Показать статус изменений
                print("\nСтатус git:")
                print(result.stdout)
                
            else:
                print("Git репозиторий не найден или нет изменений")
                
    except Exception as e:
        print(f"Ошибка при проверке git: {e}")

def main_menu():
    """Основное меню"""
    while True:
        print("\n" + "="*50)
        print("📅 DEDLINE MANAGER - Напоминалка")
        print("="*50)
        print("1. Добавить домашнее задание/дедлайн")
        print("2. Показать задачи на сегодня")
        print("3. Показать задачи на завтра")
        print("4. Отметить задачу выполненной")
        print("5. Показать все задачи")
        print("6. Коммитить изменения в Obsidian")
        print("7. Выйти")
        
        choice = input("\nВыберите действие (1-7): ").strip()
        
        if choice == "1":
            title = input("Название задания/дедлайна: ").strip()
            description = input("Описание (опционально): ").strip()
            deadline = input("Дата дедлайна (YYYY-MM-DD, оставить пустым для сегодня): ").strip()
            
            if not deadline:
                deadline = get_today_date()
            
            create_todo_entry(title, description, deadline)
            add_task(title, description, deadline)
            print(f"✅ Добавлено: {title}")
            
        elif choice == "2":
            write_todos_file(get_today_date())
            if TODOS_FILE.exists():
                with open(TODOS_FILE, "r", encoding="utf-8") as f:
                    content = f.read()
                print(content)
                
                # Открыть файл в редакторе (если это macOS)
                try:
                    subprocess.run(["open", str(TODOS_FILE)])
                except Exception as e:
                    print(f"Не удалось открыть файл: {e}")
                    
        elif choice == "3":
            tomorrow = get_tomorrow_date()
            write_tasks_file()
            if TASKS_FILE.exists():
                with open(TASKS_FILE, "r", encoding="utf-8") as f:
                    content = json.load(f)
                
                print("📅 Задачи на завтра:")
                for task in content.get("tomorrow", []):
                    status = "✅" if task.get("completed", False) else "⏳"
                    print(f"{status} {task['title']}")
                    
        elif choice == "4":
            title = input("Название выполненной задачи: ").strip()
            mark_task_completed(title)
            write_tasks_file()
            print(f"✅ Задача '{title}' отмечена как выполненная!")
            
        elif choice == "5":
            if TASKS_FILE.exists():
                with open(TASKS_FILE, "r", encoding="utf-8") as f:
                    content = json.load(f)
                
                print("\n📋 ВСЕ ЗАДАЧИ:")
                for task in content.get("tasks", []):
                    status = "✅" if task.get("completed", False) else "⏳"
                    date_str = task["date"]
                    title = task['title']
                    desc = task.get('description', '')
                    print(f"\n{status} [{date_str}] {title}")
                    if desc:
                        print(f"   ℹ️  {desc}")
            else:
                print("Нет сохранённых задач")
                
        elif choice == "6":
            commit_to_obsidian()
            
        elif choice == "7":
            print("👋 До встречи!")
            break
        
        input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main_menu()