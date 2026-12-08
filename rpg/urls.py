from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import home, creer_personnage, liste_personnage, combat
from authentication.views import signup_page



urlpatterns = [
    # path("", home_redirect, name="home"),
    path("", home, name="home"),
    path("create_personnage", creer_personnage, name="create-personnage"),
    path("liste_personnage", liste_personnage, name="liste-personnage"),
    path("page_combat", combat, name="page-combat"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
