import shutil
import tempfile

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Author, Book, Category

TMP_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TMP_MEDIA)
class LibraryTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(TMP_MEDIA, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.author = Author.objects.create(name="Автор")
        self.cat = Category.objects.create(name="Роман")
        self.book = Book.objects.create(title="Книга", author=self.author, description="Описание")
        self.book.categories.add(self.cat)
        self.user = User.objects.create_user("alice", password="pass12345")

    def test_list_and_detail(self):
        r = self.client.get(reverse("book_list"))
        self.assertContains(r, "Книга")
        r = self.client.get(reverse("book_detail", args=[self.book.pk]))
        self.assertContains(r, "Описание")

    def test_username_in_header_after_login(self):
        self.client.login(username="alice", password="pass12345")
        self.assertContains(self.client.get(reverse("book_list")), "Привет, alice!")

    def test_register_and_login_forms(self):
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)
        r = self.client.post(reverse("register"), {
            "username": "bob", "email": "b@x.kz",
            "password1": "StrongPass123", "password2": "StrongPass123"})
        self.assertRedirects(r, reverse("profile"))
        self.client.logout()
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)
        r = self.client.post(reverse("login"), {"username": "bob", "password": "StrongPass123"})
        self.assertRedirects(r, reverse("profile"))

    def test_crud_requires_login(self):
        r = self.client.get(reverse("book_create"))
        self.assertEqual(r.status_code, 302)

    def test_crud(self):
        self.client.login(username="alice", password="pass12345")
        r = self.client.post(reverse("book_create"), {
            "title": "Новая", "author": self.author.pk, "categories": [self.cat.pk], "description": "x"})
        new = Book.objects.get(title="Новая")
        self.assertRedirects(r, reverse("book_detail", args=[new.pk]))
        self.client.post(reverse("book_update", args=[new.pk]), {
            "title": "Изменённая", "author": self.author.pk, "categories": [self.cat.pk]})
        new.refresh_from_db()
        self.assertEqual(new.title, "Изменённая")
        self.client.post(reverse("book_delete", args=[new.pk]))
        self.assertFalse(Book.objects.filter(pk=new.pk).exists())

    def test_api(self):
        r = self.client.get("/api/books/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()[0]["author"], "Автор")
        r = self.client.get(f"/api/books/{self.book.pk}/")
        self.assertEqual(r.json()["categories"], ["Роман"])
        self.assertEqual(self.client.get("/api/books/9999/").status_code, 404)

    def test_admin_registered(self):
        admin_user = User.objects.create_superuser("root", "r@x.kz", "pass12345")
        self.client.force_login(admin_user)
        for m in ("book", "author", "category"):
            self.assertEqual(self.client.get(f"/admin/books/{m}/").status_code, 200)
        self.assertEqual(self.client.get("/admin/auth/user/").status_code, 200)
