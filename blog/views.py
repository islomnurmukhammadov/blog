from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import PostSerializer, PostTitleSerializer
from .models import Post
class PostAPIView(APIView):
    def get(self, request,pk):
        post=get_object_or_404(Post,pk=pk)
        serializer=PostSerializer(post)

        return Response(serializer.data)


class PostTitleAPIView(APIView):
    def get(self,request):
        model=Post.objects.all()
        serializer=PostTitleSerializer(model, many=True)
        return Response(serializer.data)