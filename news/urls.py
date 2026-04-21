from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

   
    path('news/', views.home, name='news_list'),

    path('news/<int:id>/', views.detail, name='detail'),

    path('category/<int:id>/', views.category_view, name='category'),
    path('search/', views.search_view, name='search'),
    path('like/<int:id>/', views.like_news, name='like'),
    path('comment/<int:id>/', views.add_comment, name='add_comment'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
]