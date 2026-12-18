# 🐍 Python & Django — учебный репозиторий

> **Системное программирование** · 3 курс · специальность **09.02.07**

---

Репозиторий с материалами курса по изучению **Python** и **Django**: конспекты, домашние работы, учебные проекты и презентации. Всё, что я проходил и создавал в рамках дисциплины, собрано здесь.


---

## 🗂️ Структура репозитория

```text
python/
├── grouped_notes/          # Конспекты по темам курса (разбиты по разделам 1–5)
├── homeworks/              # Домашние задания
│   └── django_homework1/   # Первая домашняя работа по Django
├── projects/               # Учебные проекты
│   ├── blog_03/            # Блог на Django
│   ├── django_control_point_1/  # Контрольная точка №1
│   ├── holodilnik/         # Проект «Холодильник»
│   ├── the_snake/          # Игра «Змейка»
│   ├── tic-tac-toe/        # Крестики-нолики
│   └── transport-platforms/# Платформа транспортных компаний
├── kittygram/              # Final-проект курса: API для соцсети котов (KittyGram)
├── birthday_project_start/ # Полигон для изучения форм в Django (калькулятор дней рождения)
├── first-django-project/   # Первый знакомственный проект на Django (конкурс пломбиром)
├── api_presentations/      # Презентации по REST API и DRF
├── django_presentations/   # Презентации по Django
├── presentation/           # Лекционные материалы (алгоритмы на Python и др.)
└── django_reference_code.zip  # Справочный код из лекций
```

---

## 🚀 Как запустить любой Django-проект

Каждый проект содержит `manage.py` и `requirements.txt`. Общий алгоритм:

```bash
# 1. Перейдите в папку проекта
cd kittygram

# 2. Создайте и активируйте виртуальное окружение
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows

# 3. Установите зависимости
pip install -r requirements.txt

# 4. Примените миграции
python manage.py migrate

# 5. Запустите сервер
python manage.py runserver
```

После этого приложение будет доступно по адресу **http://127.0.0.1:8000/**.

---

## 🛠️ Требования к окружению

- **Python 3.9+**
- IDE: **VS Code**, **PyCharm** или любая другая

---

<p align="center">
  <i>Учебные материалы · Системное программирование · 09.02.07</i>
</p>