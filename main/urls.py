from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('criminal-code/', views.criminal_code_detail, name='criminal_code'),
    path('constitution/', views.constitution_detail, name='constitution'),
    path('news/', views.news_list, name='news_list'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('symbols/', views.state_symbols, name='state_symbols'),
]