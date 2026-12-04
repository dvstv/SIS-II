# 📚 Онлайн-библиотека (Django)

Учебный веб-проект на Django: каталог книг с авторами и категориями, регистрация и вход пользователей, личный кабинет, CRUD для книг, админ-панель и JSON API.

Проект выполнен по заданиям **СРС I** и **СРС II** и запускается локально (инструкция ниже рассчитана на **macOS + Visual Studio Code**).

---

## Содержание

1. [Возможности](#возможности)
2. [Технологии](#технологии)
3. [Структура проекта](#структура-проекта)
4. [Установка и запуск (macOS + VS Code)](#установка-и-запуск-macos--vs-code)
5. [Как работает проект](#как-работает-проект)
   - [Маршруты](#маршруты-urls)
   - [Модели и связи](#модели-и-связи)
   - [Шаблоны](#шаблоны-django-templates)
   - [Frontend: HTML, CSS, JS](#frontend-html-css-js)
   - [Статика и медиа](#статика-и-медиа)
   - [Пользователи и формы](#пользователи-и-формы)
   - [CRUD книг](#crud-книг-через-orm)
   - [Админ-панель](#админ-панель-django-admin)
   - [JSON API](#json-api)
6. [Чек-лист соответствия заданиям](#чек-лист-соответствия-заданиям)
7. [Частые проблемы](#частые-проблемы)

---

## Возможности

- Главная страница со списком книг (карточки с обложками), адаптивная верстка.
- Детальная страница книги: обложка, автор, категории, описание.
- Регистрация, вход и выход; после входа в шапке выводится имя пользователя.
- Личный кабинет (приветствие и данные пользователя).
- Добавление, редактирование и удаление книг (для авторизованных пользователей).
- Загрузка обложек книг (`media/`).
- Django Admin с настроенными списками, поиском и фильтрами.
- API: `/api/books/` и `/api/books/<id>/` в формате JSON.

## Технологии

| Слой | Что используется |
|------|------------------|
| Backend | Python 3.10+, Django 4.2+ / 5.x |
| База данных | SQLite (по умолчанию, файл `db.sqlite3`) |
| Frontend | HTML5, CSS3 (анимации, media queries), JavaScript (ES6) |
| Изображения | Pillow (нужен для `ImageField`) |
| Редактор | Visual Studio Code |

## Структура проекта

```
online_library/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3                  # создаётся после migrate
├── config/                     # настройки проекта
│   ├── settings.py
│   ├── urls.py                 # корневые маршруты
│   ├── wsgi.py
│   └── asgi.py
├── books/                      # приложение 1: каталог
│   ├── models.py               # Book, Author, Category
│   ├── views.py                # список, детали, CRUD, API
│   ├── urls.py
│   ├── forms.py                # BookForm
│   ├── admin.py                # настройка админки
│   ├── management/commands/seed_books.py  # демо-данные
│   ├── tests.py                # автотесты (python manage.py test)
│   └── templates/books/
│       ├── book_list.html
│       ├── book_detail.html
│       ├── book_form.html
│       └── book_confirm_delete.html
├── users/                      # приложение 2: пользователи
│   ├── views.py                # register, login, logout, profile
│   ├── urls.py
│   ├── forms.py
│   └── templates/users/
│       ├── register.html
│       ├── login.html
│       └── profile.html
├── templates/
│   └── base.html               # общий layout (header + footer)
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── img/
└── media/
    └── covers/                 # загруженные обложки книг
```

---

## Установка и запуск (macOS + VS Code)

### 1. Подготовка

1. Установите [Visual Studio Code](https://code.visualstudio.com/).
2. Проверьте Python в Терминале (на macOS команда — `python3`):
   ```bash
   python3 --version
   ```
   Если Python нет, установите его через [Homebrew](https://brew.sh): `brew install python`.
3. В VS Code установите расширения (`⇧⌘X`):
   - **Python** (Microsoft) и **Pylance**;
   - **Django** (Baptiste Darthenay) — подсветка шаблонов `{% %}`;
   - по желанию: **SQLite Viewer** — просмотр `db.sqlite3`.

### 2. Открытие проекта

```bash
cd путь/к/online_library
code .
```
Если команда `code` не найдена: в VS Code нажмите `⇧⌘P` → **Shell Command: Install 'code' command in PATH**.

### 3. Виртуальное окружение

Откройте встроенный терминал VS Code (``⌃` ``) и выполните:

```bash
python3 -m venv venv
source venv/bin/activate
```
В начале строки появится `(venv)`. Затем выберите интерпретатор: `⇧⌘P` → **Python: Select Interpreter** → `./venv/bin/python`.

### 4. Зависимости

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Содержимое `requirements.txt`:
```
Django>=4.2
Pillow>=10.0
```

### 5. База данных

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Демо-данные (необязательно)

```bash
python manage.py seed_books
```
Создаст 5 книг с авторами, категориями и обложками.

### 7. Суперпользователь (для админки)

```bash
python manage.py createsuperuser
```

### 8. Запуск

```bash
python manage.py runserver
```

Откройте в браузере:

| Адрес | Что там |
|-------|---------|
| http://127.0.0.1:8000/ | главная страница |
| http://127.0.0.1:8000/admin/ | админ-панель |
| http://127.0.0.1:8000/api/books/ | API |

Остановить сервер: `⌃C`.

### 9. Запуск через кнопку «Run» в VS Code (необязательно)

Создайте `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Django: runserver",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/manage.py",
      "args": ["runserver"],
      "django": true
    }
  ]
}
```
Запуск и отладка — `F5`.

---

## Как работает проект

Запрос проходит так: **браузер → `config/urls.py` → `urls.py` приложения → view → модель (ORM) → шаблон → HTML-ответ**.

### Маршруты (URLs)

Корневой `config/urls.py` подключает админку, приложения и раздачу медиа-файлов:

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("books.urls")),
    path("users/", include("users.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

| URL | View | Доступ | Описание |
|-----|------|--------|----------|
| `/` | `book_list` | все | список книг |
| `/books/<id>/` | `book_detail` | все | детальная страница |
| `/books/add/` | `book_create` | вход | добавить книгу |
| `/books/<id>/edit/` | `book_update` | вход | редактировать |
| `/books/<id>/delete/` | `book_delete` | вход | удалить (с подтверждением) |
| `/users/register/` | `register` | все | регистрация |
| `/users/login/` | `login_view` | все | вход |
| `/users/logout/` | `logout_view` | вход | выход |
| `/users/profile/` | `profile` | вход | личный кабинет |
| `/api/books/` | `api_book_list` | все | JSON-список книг |
| `/api/books/<id>/` | `api_book_detail` | все | JSON-детали книги |
| `/admin/` | Django Admin | staff | админ-панель |

### Модели и связи

`books/models.py`:

```python
from django.db import models

class Author(models.Model):
    name = models.CharField("Имя", max_length=150)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    cover = models.ImageField("Обложка", upload_to="covers/", blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    categories = models.ManyToManyField(Category, related_name="books", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
```

Связи:
- **Author → Book** — один ко многим (`ForeignKey`): у автора много книг.
- **Book ↔ Category** — многие ко многим (`ManyToManyField`): книга может быть в нескольких категориях.

После изменения моделей всегда выполняйте `makemigrations` и `migrate`.

### Шаблоны (Django Templates)

- **Наследование.** `templates/base.html` содержит `<header>`, `<footer>` и блоки `{% block content %}`; остальные страницы начинаются с `{% extends "base.html" %}`.
- **Циклы и условия.** Список книг выводится через `{% for book in books %}` с `{% empty %}` на случай пустого каталога; обложка — только если она есть (`{% if book.cover %}`).
- **Список книг** — `book_list.html`: сетка карточек (обложка, название, автор, ссылка на детали).
- **Детальная страница** — `book_detail.html`: полная информация о книге, кнопки «Редактировать» и «Удалить» для авторизованных.
- **Имя пользователя** — в шапке `base.html`:
  ```django
  {% if user.is_authenticated %}
    Привет, {{ user.username }}!
    <form method="post" action="{% url 'logout' %}">{% csrf_token %}<button>Выйти</button></form>
  {% else %}
    <a href="{% url 'login' %}">Войти</a> <a href="{% url 'register' %}">Регистрация</a>
  {% endif %}
  ```

### Frontend: HTML, CSS, JS

- **HTML5** — семантические теги (`header`, `nav`, `main`, `section`, `footer`).
- **CSS** (`static/css/style.css`):
  - классы и общий стиль сайта;
  - **анимация/эффект**: плавное увеличение и тень карточки книги при наведении (`transition` + `transform: scale(1.03)`), плавное появление страницы (`@keyframes fadeIn`);
  - **адаптивность**: сетка карточек на `grid` с `repeat(auto-fill, minmax(220px, 1fr))` и `@media (max-width: 768px)` для мобильной версии (меню в столбик, одна колонка карточек). Проверка: DevTools браузера → режим устройства (`⌥⌘I`, затем `⇧⌘M`).
- **JavaScript** (`static/js/main.js`): клиентская валидация форм регистрации/входа (пустые поля, совпадение паролей, минимальная длина) с выводом сообщений об ошибках без перезагрузки страницы.

### Статика и медиа

`config/settings.py`:

```python
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

TEMPLATES[0]["DIRS"] = [BASE_DIR / "templates"]
```

- Подключение статики в шаблоне: `{% load static %}` → `<link rel="stylesheet" href="{% static 'css/style.css' %}">`.
- Обложки загружаются через форму книги или админку и сохраняются в `media/covers/`; выводятся через `{{ book.cover.url }}`.
- Формы с файлами используют `enctype="multipart/form-data"`.
- В режиме разработки `media/` раздаётся через `static(...)` в `urls.py` (см. выше).

### Пользователи и формы

- **Регистрация** (`/users/register/`): GET — пустая форма; POST — проверка данных (`UserCreationForm`), создание пользователя, автоматический вход и редирект в личный кабинет.
- **Вход** (`/users/login/`): GET — форма; POST — `AuthenticationForm` + `login()`; при ошибке показывается сообщение.
- **Личный кабинет** (`/users/profile/`): приветствие, имя, e-mail, дата регистрации. Защищён `@login_required`.
- **Выход** — POST-запрос (кнопка в шапке, как требует Django 5+), `logout()` и редирект на главную.
- Во всех формах — `{% csrf_token %}`.

В `settings.py`:
```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "profile"
LOGOUT_REDIRECT_URL = "book_list"
```

### CRUD книг через ORM

| Операция | Как реализовано |
|----------|-----------------|
| Create | `BookForm` (ModelForm) → `form.save()` на `/books/add/` |
| Read | `Book.objects.select_related("author").prefetch_related("categories")` |
| Update | `BookForm(instance=book)` на `/books/<id>/edit/` |
| Delete | страница подтверждения, затем `book.delete()` (только POST) |

Создание, редактирование и удаление доступны только авторизованным пользователям (`@login_required`).

### Админ-панель (Django Admin)

`books/admin.py`:

```python
from django.contrib import admin
from .models import Book, Author, Category

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at")
    list_filter = ("author", "categories", "created_at")
    search_fields = ("title", "author__name")

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
```

В админке (`/admin/`, войти под суперпользователем) можно создавать и удалять книги, авторов, категории и пользователей. Список книг поддерживает фильтры справа и поиск сверху.

### JSON API

Реализован на `JsonResponse` (без сторонних библиотек).

**`GET /api/books/`** — список книг:
```json
[
  {
    "id": 1,
    "title": "Мастер и Маргарита",
    "author": "Михаил Булгаков",
    "categories": ["Роман", "Классика"],
    "cover": "/media/covers/master.jpg"
  }
]
```

**`GET /api/books/<id>/`** — детали книги:
```json
{
  "id": 1,
  "title": "Мастер и Маргарита",
  "description": "…",
  "author": "Михаил Булгаков",
  "categories": ["Роман", "Классика"],
  "cover": "/media/covers/master.jpg",
  "created_at": "2026-12-04T10:00:00Z"
}
```
Если книги с таким `id` нет, возвращается `404` с `{"error": "Book not found"}`.

Проверка из терминала:
```bash
curl http://127.0.0.1:8000/api/books/
curl http://127.0.0.1:8000/api/books/1/
```

---

## Чек-лист соответствия заданиям

### СРС I

- [x] Django-проект запускается локально
- [x] Минимум 2 приложения: `books`, `users`
- [x] Настроены `urls.py` и шаблоны, работает `base.html` с header/footer
- [x] Главная страница на HTML5 + CSS, есть CSS-анимация
- [x] JS-скрипт (валидация форм)
- [x] Адаптивная верстка
- [x] Статика из `static/`, загрузка изображений в `media/`
- [x] Наследование шаблонов, циклы/условия, список и детальная страница книги
- [x] Имя пользователя в шапке после входа

### СРС II

- [x] Регистрация и логин (GET/POST), личный кабинет после входа
- [x] Модели `Book`, `Author`, `Category` со связями (FK / M2M)
- [x] CRUD книг через ORM
- [x] Админка: модели зарегистрированы, `list_display`, фильтры, создание/удаление книг и пользователей
- [x] API: `/api/books/` и `/api/books/<id>/`

---

## Частые проблемы

| Проблема | Решение |
|----------|---------|
| `command not found: python` | на macOS используйте `python3` (внутри активированного `venv` работает и `python`) |
| `command not found: code` | `⇧⌘P` → *Shell Command: Install 'code' command in PATH* |
| `ModuleNotFoundError: No module named 'django'` | не активирован `venv` или не выбран интерпретатор: `source venv/bin/activate`, затем *Python: Select Interpreter* |
| `Cannot use ImageField because Pillow is not installed` | `pip install Pillow` |
| Не отображается CSS/JS | проверьте `STATICFILES_DIRS` и `{% load static %}` в шаблоне, обновите страницу с `⇧⌘R` |
| Обложки не загружаются / 404 на `/media/…` | проверьте `MEDIA_URL`, `MEDIA_ROOT` и `static(...)` в `config/urls.py` |
| `Error: That port is already in use` | `python manage.py runserver 8001` |
| Изменили модели, но таблицы не обновились | `python manage.py makemigrations && python manage.py migrate` |

---

## Лицензия

Учебный проект. Используйте и изменяйте свободно.
