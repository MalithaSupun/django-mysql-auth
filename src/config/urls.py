from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("dashboard.urls", namespace="dashboard")),  # home/dashboard
    path("accounts/", include("accounts.urls")),                 # signup
    path("accounts/", include("django.contrib.auth.urls")),      # login/logout/password views
]