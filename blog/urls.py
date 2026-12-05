from django.urls import path

from .views import PostAPIView, PostTitleAPIView


urlpatterns=[
    path("titles/",PostTitleAPIView.as_view()),
    path("post/<int:pk>/", PostAPIView.as_view())
]