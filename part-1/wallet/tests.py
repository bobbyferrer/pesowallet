# wallet/tests.py
from django.test import TestCase
from django.urls import reverse

from .models import Contact, Transaction, Wallet


class PartOneTests(TestCase):
    fixtures = ["sample_wallet"]

    def test_model_helpers(self):
        self.assertEqual(str(Wallet.get_main()), "Juan dela Cruz (₱13,650.00)")
        self.assertEqual(Contact.objects.get(slug="mark-villanueva").initials, "MV")
        tx = Transaction.objects.get(pk=2)
        self.assertEqual(str(tx), "-₱500.00 Sent to Maria Santos")
        self.assertEqual(tx.reference, "PW-000002")
        self.assertEqual(len(Transaction.recent()), 5)

    def test_dashboard(self):
        response = self.client.get(reverse("wallet:dashboard"))
        self.assertContains(response, "₱13,650.00")
        self.assertContains(response, "Grace Lim")
