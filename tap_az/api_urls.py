from rest_framework.routers import DefaultRouter
from.views import SubCategoryViewSet, CommentViewSet, LocationViewSet, ElanViewSet
from django.urls import path, include

router = DefaultRouter()

router.register(r'subcategories',  SubCategoryViewSet)
router.register(r'comments',  CommentViewSet)
router.register(r'locations',  LocationViewSet)
router.register(r'elanlar',  ElanViewSet)

urlpatterns = [
    path("api/",  include(router.urls)),
]