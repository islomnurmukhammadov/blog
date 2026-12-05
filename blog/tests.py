from django.test import TestCase,Client
from .serializers import PostSerializer,PostTitleSerializer
from .models import Post


# Create your tests here.

class TestPostSerilazier(TestCase):
    def setUp(self) -> None:
        self.post=Post.objects.create(title="Salom",body="Assalomu alaykum")

    def test_serializer(self):
        data=PostSerializer(self.post).data

        self.assertIsNotNone(data["id"])
        self.assertEqual(data["title"],"Salom")

class TestPostTitlesSerializer(TestCase):
    def setUp(self) -> None:
        self.post=Post.objects.create(title="Salom",body="Assalomu alaykum")
        self.post2=Post.objects.create(title="Salom 2",body="Assalomu alaykum!")
    def test_serializer(self):
        data=PostTitleSerializer([self.post,self.post2],many=True).data

        self.assertEqual(len(data),2)
        self.assertEqual(data[0]["title"],"Salom")
        self.assertEqual(data[1]["title"],"Salom 2")

class TestPostAPIView(TestCase):
    def setUp(self) -> None:
        self.post=Post.objects.create(title="Salom",body="Assalomu alaykum")
        self.client=Client()
    def test_api_view(self):
        response=self.client.get("/api/post/1/")
        data=response.json()
        self.assertEqual(len(data),4)
        self.assertEqual(data["title"],"Salom")

class TestPostTitlesAPIView(TestCase):
    def setUp(self) -> None:
        self.client=Client()
        self.post=Post.objects.create(title="Salom",body="Assalomu alaykum")
        self.post2=Post.objects.create(title="Salom 2",body="Assalomu alaykum!")
    def test_api_view(self):
        response=self.client.get("/api/titles/")
        data=response.json()
        self.assertEqual(len(data),2)
        self.assertEqual(data[0]["title"],"Salom")
        self.assertEqual(data[1]["title"],"Salom 2")