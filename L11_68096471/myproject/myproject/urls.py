from django.contrib import admin
from django.urls import path
from feedback import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),

    path('delete/<int:person_id>/', views.delete_person, name='delete'),
    path('edit/<int:person_id>/', views.edit_person, name='edit'),
]