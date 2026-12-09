from django.urls import path, include
from .views import home, computers, profile, edit, test


urlpatterns = [
    path('', home),
    path('computers', computers),
    path('profile/<str:username>/', profile),
    path('edit/<int:id>/', edit),
    path('test', test)
]