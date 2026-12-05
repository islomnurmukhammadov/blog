from django.db import models

class Post(models.Model):
    title=models.CharField(max_length=150, blank=False, null=False)
    body=models.TextField(max_length=10000, blank=False, null=False)
    datetime=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
