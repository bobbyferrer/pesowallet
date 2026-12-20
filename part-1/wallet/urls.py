# wallet/urls.py
from django.urls import path

from . import views

app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
]
