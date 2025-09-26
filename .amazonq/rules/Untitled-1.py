import requests
from requests.auth import HTTPBasicAuth

url = "https://sandbox.api.visa.com/visadirect/fundstransfer/v1/pushfundstransactions"
headers = {
   "Content-Type": "application/json",
   "Accept": "application/json"
}
# Function to validate Visa Direct API response
def validate_visa_response(response):
   if response.status_code == 200:
      return True, response.json()
   else:
      try:
         error_details = response.json()
      except:
         error_details = response.text
      return False, {
         "error": f"API call failed with status code: {response.status_code}",
         "details": error_details
      }

# Function to make Visa Direct push funds transfer
def push_funds_transfer(amount, sender_account, recipient_account, sender_details):
   url = "https://sandbox.api.visa.com/visadirect/fundstransfer/v1/pushfundstransactions"

   headers = {
      "Content-Type": "application/json",
      "Accept": "application/json"
   }

   payload = {
      "amount": str(amount),
      "senderAccountNumber": sender_account,
      "recipientAccountNumber": recipient_account,
      "transactionCurrencyCode": "USD",
      "retrievalReferenceNumber": "330000550000",
      "systemsTraceAuditNumber": "451001",
      "businessApplicationId": "AA",
      "acquirerCountryCode": "840",
      "senderName": sender_details.get("name"),
      "senderAddress": sender_details.get("address"),
      "senderCity": sender_details.get("city"),
      "senderStateCode": sender_details.get("state"),
      "senderCountryCode": sender_details.get("country"),
      "senderZipCode": sender_details.get("zip")
   }

   try:
      response = requests.post(
            url,
            json=payload,
            headers=headers,
            auth=HTTPBasicAuth('YOUR_API_KEY', 'YOUR_API_SECRET'),
            cert=(requests.certs.where(), 'path/to/key.pem')
      )

      success, result = validate_visa_response(response)
      return success, result

   except Exception as e:
      return False, {"error": str(e)}


# Example Visa Direct API call
sample_sender_details = {
   "name": "John Doe",
   "address": "123 Main Street",
   "city": "Foster City",
   "state": "CA",
   "country": "US",
   "zip": "94404"
}

success, result = push_funds_transfer(
   amount="100.00",
   sender_account="4111111111111111",
   recipient_account="4005520000011126",
   sender_details=sample_sender_details
)

if success:
   print("Visa Direct API call successful: - Untitled-1.py:83", result)
else:
   print("Visa Direct API call failed: - Untitled-1.py:85", result)