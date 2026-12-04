from django.db import models
class Author(models.Model):
    name = models.CharField("Имя", max_length=150)

    class Meta:
        ordering = ["name"]
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    def __str__(self):
        return self.name
class Category(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name
class Book(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    cover = models.ImageField("Обложка", upload_to="covers/", blank=True, null=True)
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, related_name="books", verbose_name="Автор"
    )
    categories = models.ManyToManyField(
        Category, related_name="books", blank=True, verbose_name="Категории"
    )
    created_at = models.DateTimeField("Добавлена", auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
    def __str__(self):
        return self.title
