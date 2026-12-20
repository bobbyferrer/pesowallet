# wallet/forms.py
from django import forms

from .models import Transaction


class CashInForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["amount", "note"]
        labels = {"note": "Source (optional)"}

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount < 100:
            raise forms.ValidationError("The smallest cash in is ₱100.")
        return amount


class SendMoneyForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["contact", "amount", "note"]
        labels = {"contact": "Send to", "note": "Message (optional)"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["contact"].required = True

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Amount must be more than ₱0.")
        return amount

    def clean_note(self):
        return self.cleaned_data["note"].strip()
