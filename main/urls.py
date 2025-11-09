from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('list_author/', views.list_author, name='list_author'),
    path('detail_author/<int:id>/', views.detail_author, name='detail_author'),

    path('list_book/', views.list_book, name='list_book'),
    path('detail_book/<int:id>/', views.detail_book, name='detail_book'),

    path('list_article/', views.list_article, name='list_article'),
    path('detail_article/<int:id>/', views.detail_article, name='detail_article'),
]