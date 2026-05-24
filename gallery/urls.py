from django.urls import path

from .views import (
    GalleryListView,
    RecipeCreateView,
    RecipeUpdateView,
    RecipeDeleteView,
)

urlpatterns = [
    path('', GalleryListView.as_view(), name='gallery_home'),

    path('create/', RecipeCreateView.as_view(), name='create_recipe'),

    path('edit/<int:pk>/', RecipeUpdateView.as_view(), name='edit_recipe'),

    path('delete/<int:pk>/', RecipeDeleteView.as_view(), name='delete_recipe'),
]