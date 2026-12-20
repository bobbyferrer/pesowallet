# wallet/tests.py
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .exceptions import InsufficientBalanceError, LimitExceededError
from .models import Contact, Transaction, Wallet


class WalletModelTests(TestCase):
    def setUp(self):
        self.wallet = Wallet.get_main()

    def test_top_up_and_pay(self):
        self.wallet.top_up(Decimal("1000"))
        self.wallet.pay(Decimal("250"))
        self.assertEqual(Wallet.get_main().balance, Decimal("750.00"))

    def test_pay_more_than_balance_raises(self):
        with self.assertRaises(InsufficientBalanceError) as caught:
            self.wallet.pay(Decimal("500"))
        self.assertEqual(caught.exception.short_by, Decimal("500"))

    def test_limit(self):
        with self.assertRaises(LimitExceededError):
            self.wallet.top_up(Decimal("100000.01"))


class PageTests(TestCase):
    fixtures = ["sample_wallet"]

    def test_pages_load(self):
        tx = Transaction.objects.get(pk=2)
        for url in [reverse("wallet:dashboard"), reverse("wallet:history"),
                    reverse("wallet:history") + "?kind=OUT",
                    tx.get_absolute_url(),
                    Contact.objects.get(slug="maria-santos").get_absolute_url(),
                    reverse("wallet:cash_in"), reverse("wallet:send_money")]:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertContains(self.client.get(reverse("wallet:dashboard")), "₱13,650.00")

    def test_unknown_contact_is_404(self):
        response = self.client.get("/contacts/nobody/")
        self.assertEqual(response.status_code, 404)

    def test_send_money_success(self):
        response = self.client.post(reverse("wallet:send_money"),
                                    {"contact": 1, "amount": "650", "note": "Merienda"},
                                    follow=True)
        self.assertContains(response, "₱650.00 sent to Maria Santos.")
        self.assertEqual(Wallet.get_main().balance, Decimal("13000.00"))

    def test_send_too_much_shows_error(self):
        response = self.client.post(reverse("wallet:send_money"),
                                    {"contact": 1, "amount": "20000"})
        self.assertContains(response, "Short by ₱6,350.00.")
        self.assertEqual(Transaction.objects.count(), 7)

    def test_cash_in_rules(self):
        response = self.client.post(reverse("wallet:cash_in"), {"amount": "50"})
        self.assertContains(response, "The smallest cash in is ₱100.")
        response = self.client.post(reverse("wallet:cash_in"), {"amount": "90000"})
        self.assertContains(response, "Wallet limit is ₱100,000.00.")
        response = self.client.post(reverse("wallet:cash_in"), {"amount": "1000"})
        self.assertRedirects(response, Transaction.objects.first().get_absolute_url())
