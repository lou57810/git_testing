from django.urls import path
from rest_framework import settings
from django.conf.urls.static import static
from .views import home
from authentication.views import signup_page



urlpatterns = [
    # path("", home_redirect, name="home"),
    path("home/", home, name="home"),
    path('signup/', signup_page, name='signup'),
]

# if settings.DEBUG:
    # urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)