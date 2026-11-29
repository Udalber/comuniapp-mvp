from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("glosario/", views.glossary, name="glossary"),
]
