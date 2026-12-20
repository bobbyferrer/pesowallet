# wallet/views.py
import logging

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import DetailView, ListView, TemplateView

from .exceptions import InsufficientBalanceError, LimitExceededError
from .forms import CashInForm, SendMoneyForm
from .models import Contact, Transaction, Wallet

logger = logging.getLogger(__name__)


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context


class TransactionListView(ListView):
    model = Transaction
    template_name = "wallet/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related("contact")
        kind = self.request.GET.get("kind")
        if kind in Transaction.Kind.values:
            queryset = queryset.filter(kind=kind)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["kind"] = self.request.GET.get("kind", "")
        return context


class TransactionDetailView(DetailView):
    model = Transaction
    template_name = "wallet/transaction_detail.html"
    context_object_name = "transaction"


class ContactDetailView(DetailView):
    model = Contact
    template_name = "wallet/contact_detail.html"
    context_object_name = "contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["transactions"] = self.object.transactions.all()
        return context


def cash_in(request):
    wallet = Wallet.get_main()
    form = CashInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        amount = form.cleaned_data["amount"]
        try:
            wallet.top_up(amount)
        except LimitExceededError as e:
            form.add_error("amount", str(e))
        else:
            form.instance.kind = Transaction.Kind.CASH_IN
            saved = form.save()
            messages.success(request, f"Cash in of ₱{amount:,.2f} received.")
            return redirect(saved)
        finally:
            logger.info("Cash in attempt: ₱%s", amount)
    return render(request, "wallet/cash_in.html",
                  {"form": form, "wallet": wallet})


def send_money(request):
    wallet = Wallet.get_main()
    initial = {"contact": Contact.objects.filter(
        slug=request.GET.get("to")).first()}
    form = SendMoneyForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        amount = form.cleaned_data["amount"]
        contact = form.cleaned_data["contact"]
        try:
            wallet.pay(amount)
        except InsufficientBalanceError as e:
            form.add_error("amount", f"{e} Short by ₱{e.short_by:,.2f}.")
        else:
            form.instance.kind = Transaction.Kind.SEND
            saved = form.save()
            messages.success(request, f"₱{amount:,.2f} sent to {contact}.")
            return redirect(saved)
        finally:
            logger.info("Send attempt: ₱%s to %s", amount, contact)
    return render(request, "wallet/send_money.html",
                  {"form": form, "wallet": wallet})
