# wallet/exceptions.py
class WalletError(Exception):
    """Parent of every e-wallet error."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance


class LimitExceededError(WalletError):
    """The balance would go over the wallet limit."""
