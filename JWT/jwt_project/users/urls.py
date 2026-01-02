from django.urls import path
from .views import UserAPIView, AdminAPIView, login_page, dashboard

urlpatterns = [
    # API
    path('user-api/', UserAPIView.as_view()),
    path('admin-api/', AdminAPIView.as_view()),

    # Templates
    path('login/', login_page),
    path('dashboard/', dashboard),
]
