# ProjektVisa

/docs
   konto_flow.png
   portfel_flow.png
     visa_direct_api
       __init__.py
       visa_direct.py
# visa_direct_api/visa_direct.py

class VisaDirect:
    """
    Class for handling Visa Direct API integration
    """
    def __init__(self):
        self.api_key = None
        self.api_url = None

    def set_credentials(self, api_key, api_url):
        """
        Set API credentials
        """
        self.api_key = api_key
        self.api_url = api_url

    def send_payment(self, amount, recipient):
        """
        Send payment via Visa Direct
        """
        pass

    def get_transaction_status(self, transaction_id):
        """
        Get status of a transaction
        """
        pass

# visa_direct_api/__init__.py

from .visa_direct import VisaDirect

__all__ = ['VisaDirect']