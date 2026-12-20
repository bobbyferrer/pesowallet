# wallet/admin.py
from django.contrib import admin

from .models import Contact, Transaction, Wallet


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ["owner", "mobile", "balance"]


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ["name", "mobile"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "mobile"]


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["created_at", "kind", "amount", "contact", "note"]
    list_filter = ["kind"]
