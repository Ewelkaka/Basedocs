# VisaDirectProject

## Opis projektu

Projekt implementacji systemu płatności wykorzystującego Visa Direct API do realizacji transferów pieniężnych w czasie rzeczywistym.

## Funkcjonalności

- Płatności P2P (person-to-person)
- Wypłaty B2C (business-to-consumer)
- Walidacja kart Visa
- Sprawdzanie statusu transakcji

## Struktura projektu

```
VisaDirectProject/
├── README.md
├── VisaDirectProject.pdf
└── docs/
    ├── konto_flow.png
    └── portfel_flow.png
```

## Technologie

- Python
- Visa Direct API
- Requests library

## Instalacja

```bash
pip install requests
```

## Użycie

```python
from visa_direct import VisaDirect

client = VisaDirect(api_key="your_key", api_secret="your_secret")
result = client.send_p2p_payment(sender_card, recipient_card, amount, currency)
```