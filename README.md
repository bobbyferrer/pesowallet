# PesoWallet

A simple e-wallet website built with Python and Django. It is the class project for
**Modules 5 and 6** of the *Advanced Python Programming* course.

![PesoWallet home page](screenshots/dashboard.png)

PesoWallet is a practice app. It uses no real money.

## What you build

The project comes in two parts, one per module. Each folder is a complete, working
copy of the project at the end of that part, so you can compare it with your own code.

| Folder | Module | What works at the end |
|---|---|---|
| [`part-1/`](part-1) | Module 5 | Home page with the balance card, contacts and recent activity, read from the database. Wallets, contacts (with photos) and transactions are managed in the Django admin. |
| [`part-2/`](part-2) | Module 6 | Transaction history with filters and pages, a receipt page, a contact page, **Cash in** and **Send money** forms with validation, error messages and success messages. |

## Requirements

- Python 3.12 or 3.13
- Django 5.2 LTS, Pillow (installed from `requirements.txt`)
- SQLite (comes with Python)

## Run a part

Open a terminal in `part-1` or `part-2`, then:

**Windows**
```
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
```

**Both**
```
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_wallet
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ for the admin.

Run the tests with `python manage.py test wallet`.

The `sample-photos/` folder has three contact photos you can upload in the admin.

## Where the Modules 1–4 ideas appear

| Idea | Where |
|---|---|
| Classes, `__str__`, attributes | `wallet/models.py` |
| `@property`, `@classmethod` | `Contact.initials`, `Transaction.display_amount`, `Wallet.get_main()`, `Transaction.recent()` |
| Inheritance and overriding | `TimeStampedModel` (abstract) → `Wallet`, `Contact`, `Transaction`; views override `get_queryset()` and `get_context_data()` |
| Custom exceptions | `wallet/exceptions.py`: `WalletError`, `InsufficientBalanceError`, `LimitExceededError` (Part 2) |
| `try` / `except` / `else` / `finally` | `cash_in()` and `send_money()` in `wallet/views.py` (Part 2) |
| Raising `ValidationError` | `clean_amount()` in `wallet/forms.py` (Part 2) |

## Project layout (Part 2)

```
part-2/
├── manage.py
├── requirements.txt
├── wallet_site/          # project settings and main urls.py
└── wallet/               # the app
    ├── models.py         # TimeStampedModel, Wallet, Contact, Transaction
    ├── exceptions.py     # custom wallet errors
    ├── forms.py          # CashInForm, SendMoneyForm
    ├── views.py          # class-based and function views
    ├── urls.py
    ├── admin.py
    ├── tests.py
    ├── fixtures/sample_wallet.json
    ├── static/wallet/css/style.css
    └── templates/wallet/ # base.html and one template per page
```
