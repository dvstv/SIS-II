"""Заполняет базу демо-данными: python manage.py seed_books"""
import io

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from books.models import Author, Book, Category

BOOKS = [
    ("Мастер и Маргарита", "Михаил Булгаков", ["Роман", "Классика"],
     "Роман о визите дьявола в Москву 1930-х и о вечной любви Мастера и Маргариты.", (59, 91, 219)),
    ("Преступление и наказание", "Фёдор Достоевский", ["Роман", "Классика"],
     "История студента Раскольникова, совершившего убийство, и его нравственных мучений.", (134, 46, 156)),
    ("Война и мир", "Лев Толстой", ["Роман", "Историческая проза"],
     "Эпопея о русском обществе в эпоху наполеоновских войн.", (47, 158, 68)),
    ("Абай жолы", "Мухтар Ауэзов", ["Роман", "Историческая проза"],
     "Роман-эпопея о жизни великого казахского поэта и мыслителя Абая Кунанбаева.", (230, 119, 0)),
    ("Евгений Онегин", "Александр Пушкин", ["Поэзия", "Классика"],
     "Роман в стихах о судьбе столичного дворянина и его неразделённой любви.", (214, 51, 108)),
]


def make_cover(title, color):
    """Простая декоративная обложка без текста (название выводится на сайте)."""
    img = Image.new("RGB", (400, 560), color)
    draw = ImageDraw.Draw(img)
    light = tuple(min(255, c + 70) for c in color)
    draw.rectangle((20, 20, 380, 540), outline=(255, 255, 255), width=4)
    draw.ellipse((100, 130, 300, 330), fill=light)
    for i in range(5):
        y = 380 + i * 24
        draw.line((70, y, 330, y), fill=(255, 255, 255), width=3)
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return ContentFile(buf.getvalue())


class Command(BaseCommand):
    help = "Создаёт демо-книги, авторов и категории"

    def handle(self, *args, **options):
        for title, author, cats, desc, color in BOOKS:
            if Book.objects.filter(title=title).exists():
                continue
            a, _ = Author.objects.get_or_create(name=author)
            book = Book.objects.create(title=title, author=a, description=desc)
            for c in cats:
                cat, _ = Category.objects.get_or_create(name=c)
                book.categories.add(cat)
            book.cover.save(f"seed_{book.pk}.png", make_cover(title, color))
        self.stdout.write(self.style.SUCCESS(f"Книг в базе: {Book.objects.count()}"))
