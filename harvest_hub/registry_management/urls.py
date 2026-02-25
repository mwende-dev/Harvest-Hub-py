from django.urls import path
from . import views

app_name = 'registry_management'

urlpatterns = [
    path('registration/', views.farmer_registration, name='farmer_registration'),
    path('', views.member_list, name='member_list'),
    path('<int:pk>/', views.member_detail, name='member_detail'),
    path('create/', views.member_create, name='member_create'),
    path('<int:pk>/update/', views.member_update, name='member_update'),
    path('<int:pk>/delete/', views.member_delete, name='member_delete'),
]