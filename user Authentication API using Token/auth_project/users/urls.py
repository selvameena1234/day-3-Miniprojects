from django.urls import path
from .views import *

urlpatterns = [
    # API URLs
    path('register/', RegisterUserView.as_view()),
    path('login/', LoginView.as_view()),
    path('protected/', ProtectedView.as_view()),

    # Template URLs
    path('register-page/', register_page),
    path('login-page/', login_page),
    path('dashboard/', dashboard),
]
