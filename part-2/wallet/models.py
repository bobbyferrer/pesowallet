# wallet/models.py
from decimal import Decimal

from django.db import models
from django.urls import reverse

from .exceptions import InsufficientBalanceError, LimitExceededError


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Wallet(TimeStampedModel):
    LIMIT = Decimal("100000.00")            # sample wallet limit

    owner = models.CharField(max_length=100)
    mobile = models.CharField(max_length=11)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.owner} (₱{self.balance:,.2f})"

    @classmethod
    def get_main(cls):
        """The one wallet this site shows. Made on first use."""
        wallet, created = cls.objects.get_or_create(
            pk=1, defaults={"owner": "Juan dela Cruz", "mobile": "09171234567"})
        return wallet

    def top_up(self, amount):
        if self.balance + amount > Wallet.LIMIT:
            raise LimitExceededError(f"Wallet limit is ₱{Wallet.LIMIT:,.2f}.")
        self.balance = self.balance + amount
        self.save()

    def pay(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance = self.balance - amount
        self.save()


class Contact(TimeStampedModel):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    mobile = models.CharField(max_length=11)
    photo = models.ImageField(upload_to="contacts/", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def initials(self):
        return "".join(word[0] for word in self.name.split()[:2]).upper()

    def get_absolute_url(self):
        return reverse("wallet:contact_detail", args=[self.slug])


class Transaction(TimeStampedModel):
    class Kind(models.TextChoices):
        CASH_IN = "IN", "Cash in"
        SEND = "OUT", "Send money"

    kind = models.CharField(max_length=3, choices=Kind.choices)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.ForeignKey(Contact, on_delete=models.PROTECT, null=True,
                                blank=True, related_name="transactions")
    note = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.display_amount} {self.title}"

    @property
    def is_cash_in(self):
        return self.kind == Transaction.Kind.CASH_IN

    @property
    def title(self):
        if self.is_cash_in:
            return "Cash in"
        return f"Sent to {self.contact}"

    @property
    def display_amount(self):
        sign = "+" if self.is_cash_in else "-"
        return f"{sign}₱{self.amount:,.2f}"

    @property
    def reference(self):
        return f"PW-{self.pk:06d}"

    @classmethod
    def recent(cls, count=5):
        return cls.objects.select_related("contact")[:count]

    def get_absolute_url(self):
        return reverse("wallet:transaction_detail", args=[self.pk])
