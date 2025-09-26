# Copilot Instructions for This Codebase

## Architektura i główne komponenty

- Projekt dotyczy integracji z Visa Direct – usługą do natychmiastowych przelewów na karty Visa.
- Dokumentacja i przykłady kodu znajdują się w `.amazonq/rules/VisaDirect.md.
- Przepływy kont i integracje API są opisane w plikach Markdown w `.amazonq/rules/.

## Kluczowe pliki i katalogi

# Example Visa Direct API client in Python

class VisaDirectClient:
def **init**(self, api_key: str, cert_path: str):
"""Initialize Visa Direct client with API credentials"""
self.api_key = api_key
self.cert_path = cert_path

    def validate_card(self, card_number: str) -> bool:
        """Validate if card number is valid Visa card"""
        # Visa card validation logic
        pass

    def send_payment(self, source_card: str, dest_card: str, amount: float) -> dict:
        """Send payment from source card to destination card"""
        # Payment API call logic
        pass

    def check_status(self, transaction_id: str) -> dict:
        """Check status of transaction by ID"""
        # Status check API call
        pass

# Example usage:

client = VisaDirectClient(
api_key="your_api_key",
cert_path="/path/to/cert.pem"
)

# Validate card

is_valid = client.validate_card("4111111111111111")

# Send payment

result = client.send_payment
source_card="4111111111111111",
dest_card="4222222222222222",
amount=100.00
def validate_luhn(card_number: str) -> bool:
"""
Implements Luhn algorithm for validating Visa card numbers
"""
if not card_number.isdigit():
return False

    digits = [int(d) for d in card_number]
    checksum = 0

    for i in range(len(digits)-1, -1, -1):
        d = digits[i]
        if i % 2 == len(digits) % 2:  # odd length: even positions, even length: odd positions
            d *= 2
            if d > 9:
                d -= 9
        checksum += d

    return checksum % 10 == 0

def validate_card(self, card_number: str) -> bool:
"""
Validate if card number is valid Visa card
""" # Remove any spaces or dashes
card_number = card_number.replace(" ", "").replace("-", "")

    # Check if it's a Visa card (starts with 4)
    if not card_number.startswith("4"):
        return False

    # Check length (13, 16 or 19 digits)
    if len(card_number) not in [13, 16, 19]:
        return False

    # Validate using Luhn algorithm
    return validate_luhn(card_number)

# Check status

def validate_luhn(card_number: str) -> bool:
"""
Implements Luhn algorithm for validating Visa card numbers
"""
if not card_number.isdigit():
return False

    digits = [int(d) for d in card_number]
    checksum = 0

    for i in range(len(digits)-1, -1, -1):
        d = digits[i]
        if i % 2 == len(digits) % 2:  # odd length: even positions, even length: odd positions
        d *= 2
        if d > 9:
        d -= 9
        checksum += d

    return checksum % 10 == 0

def validate_card(self, card_number: str) -> bool:
"""
Validate if card number is valid Visa card
""" # Remove any spaces or dashes
card_number = card_number.replace(" ", "").replace("-", "")

    # Check if it's a Visa card (starts with 4)
    if not card_number.startswith("4"):
        return False

    # Check length (13, 16 or 19 digits)
    if len(card_number) not in [13, 16, 19]:
        return False

    # Validate using Luhn algorithm
    return validate_luhn(card_number)- Brak pliku README.md – ogólne informacje o projekcie znajdują się w powyższych plikach.

## Praca z kodem i testowanie

def validate_luhn(card_number: str) -> bool:
"""
Implements Luhn algorithm for validating Visa card numbers
"""
if not card_number.isdigit():
return False

    digits = [int(d) for d in card_number]
    checksum = 0

    for i in range(len(digits)-1, -1, -1):
        d = digits[i]
        if i % 2 == len(digits) % 2:  # odd length: even positions, even length: odd positions
            d *= 2
            if d > 9:
                d -= 9
        checksum += d

    return checksum % 10 == 0- Testowanie integracji z API Visa Direct odbywa się przez środowisko sandbox (opis i przykładowy kod w Markdown).

- Do testów sandbox wymagane są klucze API i certyfikaty z Visa Developer Center.

## Konwencje i wzorce

- Dokumentacja techniczna i przykłady kodu umieszczane są w plikach Markdown w `.amazonq/rules/`.
- Przykłady kodu Python są formatowane jako bloki kodu z docstringami i typami argumentów.
- Przepływy kont i integracje opisane są tekstowo oraz (opcjonalnie) graficznie (`konto_flow.png`, `portfel_flow.png` w `/docs`).

## Wskazówki dla AI

- Szukaj wiedzy domenowej w `.amazonq/rules/VisaDirect.md` – to główne źródło prawidłowych wzorców integracji.
- Jeśli pojawią się nowe przepływy lub zmiany w API, aktualizuj najpierw pliki w `.amazonq/rules/VisaDirect.md`.
- Przestrzegaj konwencji dokumentowania kodu i przepływów w stylu już obecnym w repozytorium.
- Jeśli generujesz kod testowy, korzystaj z przykładowych payloadów i endpointów sandbox opisanych w dokumentacji.

## Przykład

- Przykład walidacji karty Visa oraz wywołania API sandbox znajdziesz w `.amazonq/rules/VisaDirect.md` (sekcja z kodem Python).
def validate_card_number(card_number: str) -> bool:
"""
Validate if a given card number is a valid Visa card number
""" # Remove any spaces or dashes
card_number = card_number.replace(" ", "").replace("-", "")

    # Check if it's a Visa card (starts with 4)
    if not card_number.startswith("4"):
        return False

# Check length (13, 16 or 19 digits)
    if len(card_number) not in [13, 16, 19]:
        return False

    # Validate using Luhn algorithm
    if not card_number.isdigit():
    return False

    digits = [int(d) for d in card_number]
    checksum = 0

    for i in range(len(digits)-1, -1, -1):
        d = digits[i]
if i % 2 == len(digits) % 2:  # odd length: even positions, even length: odd positions
              d *= 2
            if d > 9:
                d -= 9
checksum += d

return checksum % 10 == 0

---

Jeśli coś jest niejasne lub wymaga doprecyzowania, skonsultuj się z właścicielem repozytorium lub sprawdź najnowsze pliki w `.amazonq/rules/`.
