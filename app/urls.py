from django.urls import path
from .import views 

urlpatterns = [
    path("", views.home, name="home"),
    path("page-about", views.about, name="about"),
    path("page-portfolio", views.portfolio, name="portfolio"),
    path("page-archive", views.archive, name="archive"),
    path("page-sidebar/<int:article_id>/", views.sidebar, name="sidebar"),
    path("page-contact", views.contact, name="contact"),
    path("page-login", views.login, name="login"),
    path("page-signup", views.signup, name="signup"),
]
