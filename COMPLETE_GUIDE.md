# Virtual Mock Server - Complete Documentation

## 📦 Project Overview

This project provides a **Virtual Mock API Server Generator** that automatically creates REST API endpoints from a Postman collection JSON file. It's perfect for development, testing, and prototyping without needing the actual backend.

## 🎯 What You Get

A complete mock server solution that includes:
- ✅ Automatic endpoint generation from Postman collection
- ✅ Realistic mock response data
- ✅ HTTP authentication support
- ✅ All HTTP methods supported (GET, POST, PUT, PATCH, DELETE)
- ✅ Easy-to-use startup scripts
- ✅ Comprehensive test suite
- ✅ Complete documentation

## 📁 Project Structure

```
GENAI/
├── mock_server.py                 # Main mock server application
├── requirements.txt               # Python dependencies
├── postman_collection.quickstreamapi.json  # Postman API collection
├── run_server.bat                 # Windows batch startup script
├── run_server.ps1                 # PowerShell startup script
├── test_server.py                 # Endpoint testing script
├── README.md                      # Full documentation
├── QUICK_START.md                 # Quick start guide
└── COMPLETE_GUIDE.md              # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- Windows, macOS, or Linux

### Installation (5 minutes)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server:**
   
   **Windows (Easiest):**
   ```bash
   run_server.bat
   ```
   
   **PowerShell:**
   ```bash
   .\run_server.ps1
   ```
   
   **Command Line:**
   ```bash
   python mock_server.py
   ```

3. **Access the API:**
   - Homepage: http://127.0.0.1:5000/
   - Health: http://127.0.0.1:5000/health

## 🔧 Configuration

### Command Line Options

```
usage: mock_server.py [-h] [--collection COLLECTION] 
                      [--host HOST] [--port PORT] [--debug]

optional arguments:
  -h, --help            Show help message
  --collection FILE     Path to Postman collection (default: postman_collection.quickstreamapi.json)
  --host HOST           Server host (default: 127.0.0.1)
  --port PORT           Server port (default: 5000)
  --debug               Enable debug mode with auto-reload
```

### Examples

```bash
# Default (127.0.0.1:5000)
python mock_server.py

# Custom port
python mock_server.py --port 8080

# Listen on all interfaces
python mock_server.py --host 0.0.0.0

# Debug mode with auto-reload
python mock_server.py --debug

# Custom collection
python mock_server.py --collection /path/to/custom/collection.json
```

## 📡 Available Endpoints

The mock server generates endpoints for all major API categories:

### API Keys
- `GET /rest/v1/api-keys/latest` - Get latest API key

### Accounts
- `GET /rest/v1/customers/{customerId}/accounts` - List customer accounts
- `POST /rest/v1/customers/{customerId}/accounts` - Register account
- `GET /rest/v1/accounts/{accountToken}` - Get account
- `PATCH /rest/v1/accounts/{accountToken}` - Update account
- `DELETE /rest/v1/accounts/{accountToken}` - Disable account

### Businesses
- `GET /rest/v1/businesses` - List businesses
- `GET /rest/v1/businesses/{businessCode}` - Get business
- `GET /rest/v1/businesses/{businessCode}/accepted-cards` - Get accepted cards
- `GET /rest/v1/businesses/{businessCode}/card-surcharges` - Get card surcharges

### Credit Cards
- `GET /rest/v1/credit-cards/card-schemes/{cardNumber}` - Get card scheme

### Customers
- `GET /rest/v1/customers` - Search customers
- `GET /rest/v1/customers/{customerId}` - Get customer
- `POST /rest/v1/customers` - Create customer
- `PUT /rest/v1/customers/{customerId}` - Update customer
- `PATCH /rest/v1/customers/{customerId}` - Update customer status

### Transactions
- `GET /rest/v1/transactions` - List recent transactions
- `GET /rest/v1/transactions/{receiptNumber}` - Get transaction
- `POST /rest/v1/transactions` - Take payment/transaction
- `POST /rest/v1/transactions/{receiptNumber}/void` - Void transaction
- `GET /rest/v1/transactions/for-account-token` - List by account token
- `GET /rest/v1/transactions/csv` - Download CSV report

### Recurring Payments
- `GET /rest/v1/recurring-payments/{paymentScheduleId}` - Get recurring payment
- `POST /rest/v1/recurring-payments` - Create recurring payment
- `PUT /rest/v1/recurring-payments/{paymentScheduleId}` - Update recurring payment
- `PATCH /rest/v1/recurring-payments/{paymentScheduleId}` - Update status

### Single Use Tokens
- `POST /rest/v1/single-use-tokens` - Create token
- `POST /rest/v1/single-use-tokens/{singleUseTokenId}/three-ds2-authentication` - 3DS authentication

### Payment Files
- `GET /rest/v1/payment-files` - List payment files
- `POST /rest/v1/payment-files` - Upload payment file
- `GET /rest/v1/payment-files/{paymentFileId}` - Get payment file
- `GET /rest/v1/payment-files/{paymentFileId}/errors` - List errors

### PayTo Agreements
- `POST /rest/v1/payto-agreements` - Create PayTo agreement
- `GET /rest/v1/payto-agreements/{agreementToken}` - Get PayTo agreement
- `PATCH /rest/v1/payto-agreements/{agreementToken}` - Update PayTo agreement

### PayID
- `POST /rest/v1/payids` - Register PayID
- `GET /rest/v1/payids/{payIdId}` - Get PayID
- `PATCH /rest/v1/payids/{payIdId}` - Update PayID

## 🧪 Testing

### Using the Test Suite

```bash
python test_server.py
```

This runs comprehensive tests on all endpoint categories.

### Using cURL

```bash
# Health check
curl http://127.0.0.1:5000/health

# List customers (with auth)
curl -H "Authorization: Bearer test-key" \
     http://127.0.0.1:5000/rest/v1/customers

# Create transaction
curl -X POST \
     -H "Authorization: Bearer test-key" \
     -H "Content-Type: application/json" \
     -d '{"principalAmount": 100, "currency": "AUD"}' \
     http://127.0.0.1:5000/rest/v1/transactions
```

### Using Postman

1. Import the collection: `postman_collection.quickstreamapi.json`
2. Update variables:
   - `urlPrefix` = `http://127.0.0.1:5000/rest/v1/`
   - `secretKey` = Any value (e.g., `test-secret`)
3. Execute requests

### Using Python

```python
import requests

headers = {"Authorization": "Bearer test-key"}
response = requests.get("http://127.0.0.1:5000/rest/v1/customers", 
                       headers=headers)
print(response.json())
```

## 📊 Response Examples

### Success Response (Customer Created)
```json
{
  "customerId": "550e8400-e29b-41d4-a716-446655440000",
  "customerNumber": "TEST_CUSTOMER_ABC1",
  "customerName": "New Customer",
  "status": "ACTIVE"
}
```

### List Response (Customers)
```json
{
  "customers": [
    {
      "customerId": "CUST001",
      "customerNumber": "TEST_CUSTOMER_1111",
      "customerName": "Test Customer"
    }
  ]
}
```

### Error Response (Missing Auth)
```json
{
  "error": "Authorization header required"
}
```

## 🛠️ Customization

### Modifying Mock Responses

Edit `mock_server.py` and modify the `generate_mock_response()` function:

```python
def generate_mock_response(endpoint):
    """Generate mock response based on endpoint"""
    
    if "your-endpoint" in endpoint["path"].lower():
        return {
            "field1": "value1",
            "field2": "value2"
        }
    
    # ... rest of function
```

### Adding New Response Patterns

```python
elif "new-feature" in endpoint["path"].lower():
    if endpoint["method"] == "GET":
        return {"data": [{"id": 1, "name": "Sample"}]}
    elif endpoint["method"] == "POST":
        return {"id": str(uuid.uuid4()), "status": "created"}
```

### Custom Route Handlers

You can add custom endpoints before running the server:

```python
@app.route('/custom', methods=['GET'])
def custom_endpoint():
    return jsonify({"message": "Custom response"})
```

## 🔐 Authentication

All endpoints except `/health` and `/` require an `Authorization` header:

```bash
curl -H "Authorization: Bearer your-secret-key" \
     http://127.0.0.1:5000/rest/v1/customers
```

The server accepts any value in the Authorization header for testing purposes.

## 📋 HTTP Status Codes

The mock server returns appropriate status codes:

- `200 OK` - Successful GET, PUT, PATCH
- `201 Created` - Successful POST
- `204 No Content` - Successful DELETE
- `401 Unauthorized` - Missing/invalid auth header
- `400 Bad Request` - Invalid input

## 🐛 Troubleshooting

### Issue: Server won't start

**Solution:** Check if port is in use
```bash
python mock_server.py --port 8080
```

### Issue: "Module not found" error

**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Collection file not found

**Solution:** Verify file path
```bash
python mock_server.py --collection ./postman_collection.quickstreamapi.json
```

### Issue: Python not found

**Solution:** Install Python from https://www.python.org/ and add to PATH

### Issue: "Address already in use" error

**Solution:** Change port
```bash
python mock_server.py --port 9000
```

### Issue: Cannot run .ps1 script

**Solution:** Update execution policy (as administrator)
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📈 Performance

The mock server is designed for development and testing:
- Handles multiple concurrent requests
- Lightweight and fast responses
- Minimal memory footprint
- Can be scaled with multiple instances on different ports

## 🔄 Integration Examples

### Flask Integration
```python
import requests

API_BASE = "http://127.0.0.1:5000"
AUTH = {"Authorization": "Bearer test"}

# Get customers
response = requests.get(f"{API_BASE}/rest/v1/customers", headers=AUTH)
customers = response.json()
```

### Django Integration
```python
import requests

class MockAPIClient:
    def __init__(self, base_url="http://127.0.0.1:5000"):
        self.base_url = base_url
        self.auth_header = {"Authorization": "Bearer test"}
    
    def get_customers(self):
        return requests.get(
            f"{self.base_url}/rest/v1/customers",
            headers=self.auth_header
        ).json()
```

## 📝 Logging

For detailed request logging, enable debug mode:

```bash
python mock_server.py --debug
```

This will:
- Show all incoming requests
- Display Flask debug information
- Enable auto-reload on code changes
- Show detailed error traces

## 🎓 Use Cases

1. **Frontend Development** - Develop UI without backend
2. **API Testing** - Test API clients before backend ready
3. **Integration Testing** - Mock external APIs
4. **CI/CD Pipelines** - Mock dependencies in tests
5. **Documentation** - Show API behavior with mock data
6. **Prototyping** - Quick API prototyping

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Postman Documentation](https://learning.postman.com/)
- [REST API Best Practices](https://restfulapi.net/)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)

## 📝 License

MIT License - Feel free to use and modify

## 🤝 Contributing

To extend this mock server:

1. Modify `generate_mock_response()` for custom responses
2. Add new route handlers for custom endpoints
3. Update tests in `test_server.py`
4. Document changes in README.md

## 💬 Support

For issues or questions:
1. Check troubleshooting section
2. Review QUICK_START.md
3. Examine mock_server.py comments
4. Test with provided test_server.py

---

**Created:** January 2026
**Version:** 1.0
**Python:** 3.7+
**Framework:** Flask 2.3.3+
