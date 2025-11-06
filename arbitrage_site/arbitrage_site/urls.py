from django.contrib import admin
from django.urls import path
from main.views import home  # ← Импортируем home вместо HomeView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # ← Используем home функцию
]