# wallet/urls.py
from django.urls import path

from . import views

app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
    path("history/", views.TransactionListView.as_view(), name="history"),
    path("history/<int:pk>/", views.TransactionDetailView.as_view(),
         name="transaction_detail"),
    path("contacts/<slug:slug>/", views.ContactDetailView.as_view(),
         name="contact_detail"),
    path("cash-in/", views.cash_in, name="cash_in"),
    path("send/", views.send_money, name="send_money"),
]
