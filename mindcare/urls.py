from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("assessment/", views.assessment, name="assessment"),
    path("results/", views.results, name="results"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("mood/", views.mood, name="mood"),
    path("journal/", views.journal, name="journal"),
    path("resources/", views.resources, name="resources"),
    path("profile/", views.profile, name="profile"),
]
