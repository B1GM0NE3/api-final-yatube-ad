from django.shortcuts import get_object_or_404
from rest_framework import filters, mixins, viewsets
from rest_framework.permissions import IsAuthenticated

from posts.models import Follow, Group, Post

from .pagination import OptionalLimitOffsetPagination
from .permissions import IsAuthorOrReadOnly, ReadOnlyOrAuthenticated
from .serializers import (
    CommentSerializer,
    FollowSerializer,
    GroupSerializer,
    PostSerializer,
)


class BaseViewSet(viewsets.ModelViewSet):
    """Базовый вьюсет: чтение — всем, изменение — авторам объектов."""

    permission_classes = (ReadOnlyOrAuthenticated, IsAuthorOrReadOnly)


class PostViewSet(BaseViewSet):
    """Публикации: список, детали, создание, правка и удаление."""

    queryset = Post.objects.select_related('author', 'group')
    serializer_class = PostSerializer
    pagination_class = OptionalLimitOffsetPagination

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Сообщества: только чтение, создание — через админ-панель."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = (ReadOnlyOrAuthenticated,)


class CommentViewSet(BaseViewSet):
    """Комментарии к конкретной публикации."""

    serializer_class = CommentSerializer

    def get_post(self):
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        return self.get_post().comments.select_related('author')

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            post=self.get_post(),
        )


class FollowViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    """Подписки пользователя, сделавшего запрос.

    Доступен только аутентифицированным пользователям:
    анонимный запрос получает ответ `401 Unauthorized`.
    """

    serializer_class = FollowSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('following__username',)

    def get_queryset(self):
        return Follow.objects.filter(user=self.request.user).select_related(
            'user', 'following'
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
