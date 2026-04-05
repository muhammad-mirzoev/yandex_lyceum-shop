# Lyceum Django Project

[![pipeline status](https://gitlab.crja72.ru/django/2026/spring/course/students/377833-nervozid406-gmail.com-course-1585/badges/main/pipeline.svg)](https://gitlab.crja72.ru/django/2026/spring/course/students/377833-nervozid406-gmail.com-course-1585/-/commits/main)

### Описание проекта

**Учебный Django-проект:**

Основные приложения:
- homepage — главная страница
- catalog — работа с маршрутами
- about — информационная страница сайта
- lyceum — главная папка всего проекта (cd lyceum)

---

## Запуск проекта

### Предварительные требования:

Перед запуском убедитесь, что у вас установлены:

- Python **3.12.+**
- И сам Git для клонирования

Проверить версии можно командами:

```bash
python3 --version
git --version
```

### Клонирование проекта:

**Клонировать через SSH**
```bash
git clone git@gitlab.crja72.ru:django/2026/spring/course/students/377833-nervozid406-gmail.com-course-1585.git
```

**Клонировать через HTTPS**
```bash
git clone https://gitlab.crja72.ru/django/2026/spring/course/students/377833-nervozid406-gmail.com-course-1585.git
```

### Перейдите в корневую директорию проекта:

```bash
cd 377833-nervozid406-gmail.com-course-1585
```

### Создание виртуального окружения:
```bash
python3 -m venv venv
```

### Активация виртуального окружения:

macOS / Linux:
```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Настройка переменных окружения:

```bash
cp template.env .env
```

---

### Установка зависимостей (dev):

```bash
pip3 install -r requirements/dev.txt
```

### Применение миграций:

```bash
python manage.py migrate
```

### Установка зависимостей (prod):
Для prod-разработки:
```
pip3 install -r requirements/prod.txt
```
**дополнительные необходимости:**

- отключить DEBUG
- настроить ALLOWED_HOSTS

### Установка зависимостей (test):

Для test-разработки:
```
pip3 install -r requirements/test.txt
```

## Запуск сервера:

```bash
python3 manage.py runserver
```


# Таблица - База Данных 

![ER diagram](ER.jpg)