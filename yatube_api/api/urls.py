from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

from .views import CommentViewSet, FollowViewSet, GroupViewSet, PostViewSet

API_PREFIX = 'v1'

router = DefaultRouter()
router.register('posts', PostViewSet, basename='post')
router.register('groups', GroupViewSet, basename='group')
router.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comment',
)
router.register('follow', FollowViewSet, basename='follow')

urlpatterns = [
    path(f'{API_PREFIX}/', include(router.urls)),
    path(
        f'{API_PREFIX}/jwt/create/',
        TokenObtainPairView.as_view(),
        name='jwt-create',
    ),
    path(
        f'{API_PREFIX}/jwt/refresh/',
        TokenRefreshView.as_view(),
        name='jwt-refresh',
    ),
    path(
        f'{API_PREFIX}/jwt/verify/',
        TokenVerifyView.as_view(),
        name='jwt-verify',
    ),
]
