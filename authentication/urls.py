from django.urls import path
from .views import signup_page, login_page, logout_user




urlpatterns = [
    path('signup/', signup_page, name='signup'),
    path('login/', login_page, name='login'),
    path('logout/', logout_user, name='logout'),
    ]