from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth.models import User
from .models import Book, Author, Publisher


class BookTests(APITestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='tester', password='password123')
        cls.author = Author.objects.create(name='Test Author')
        cls.publisher = Publisher.objects.create(name='Test Publisher')
        cls.book = Book.objects.create(title='Test Book 1', author=cls.author, publisher=cls.publisher)
        cls.book_data = {'title': 'New Test Book', 'author_id': cls.author.id, 'publisher_id': cls.publisher.id}
        cls.updated_book_data = {'title': 'Updated Test Book', 'author_id': cls.author.id,
                                 'publisher_id': cls.publisher.id}

    def setUp(self):
        self.client = APIClient()

    def test_get_book_list_anonymous(self):
        url = reverse('book-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_book_detail_anonymous(self):
        url = reverse('book-detail', kwargs={'pk': self.book.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], self.book.title)

    def test_get_non_existent_book_detail(self):
        url = reverse('book-detail', kwargs={'pk': 999})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_book_anonymous(self):
        url = reverse('book-list')
        response = self.client.post(url, self.book_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_book_authenticated(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-list')
        response = self.client.post(url, self.book_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 2)

    def test_create_book_invalid_data(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-list')
        invalid_data = self.book_data.copy()
        invalid_data.pop('title')
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_book_anonymous(self):
        url = reverse('book-detail', kwargs={'pk': self.book.pk})
        response = self.client.put(url, self.updated_book_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_book_authenticated(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-detail', kwargs={'pk': self.book.pk})
        response = self.client.put(url, self.updated_book_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, self.updated_book_data['title'])

    def test_update_non_existent_book(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-detail', kwargs={'pk': 999})
        response = self.client.put(url, self.updated_book_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_book_anonymous(self):
        url = reverse('book-detail', kwargs={'pk': self.book.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_book_authenticated(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-detail', kwargs={'pk': self.book.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Book.objects.count(), 0)

    def test_delete_non_existent_book(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('book-detail', kwargs={'pk': 999})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
