from django.urls import path
from . import views
urlpatterns = [
path('', views.home, name='home'),
path('add_task/', views.add_task, name='add_task'),
path('mark_completed/<int:id>/', views.mark_completed, name='mark_completed'),
path('delete_task/<int:id>/', views.delete_task, name='delete_task'),
]