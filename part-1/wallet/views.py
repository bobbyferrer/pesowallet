# wallet/views.py
from django.views.generic import TemplateView

from .models import Contact, Transaction, Wallet


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context
