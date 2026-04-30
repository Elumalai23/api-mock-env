# Virtual Mock Environment - Complete Setup & Usage Guide

## 🎯 Overview

This is a **complete virtual mock API environment** for the Quickstream REST API. It uses Python, Flask, and your Postman collection to automatically generate 89 realistic API endpoints that respond with mock data.

### Key Features
- ✅ **89 API endpoints** automatically generated from Postman collection
- ✅ **Realistic mock responses** with UUIDs, timestamps, and proper formatting
- ✅ **Basic Authentication** support (mirroring production security model)
- ✅ **HTTP method support** (GET, POST, PUT, PATCH, DELETE)
- ✅ **Proper status codes** (200, 201, 204, 401, 404)
- ✅ **Easy deployment** - Single Python command to start
- ✅ **No database required** - All-in-memory mock data
- ✅ **Customizable** - Simple Python-based response generation

---

## 📋 What's Included

### Core Files
```
mock_server.py                    - Main Flask application server
postman_collection.*.json         - Your API definition with all endpoints
requirements.txt                  - Python dependencies
```

### Testing & Validation
```
test_server.py                    - Basic test suite
test_api_client.py               - Advanced testing with auth
validate_setup.py                - Setup verification script
```

### Startup Scripts
```
run_server.bat                    - Windows batch launcher
run_server.ps1                    - Windows PowerShell launcher
```

### Documentation
```
README.md                         - Quick reference
SETUP_SUMMARY.txt                - 2-minute overview
QUICK_START.md                   - Getting started guide
COMPLETE_GUIDE.md                - Detailed reference
INDEX.md                         - File navigation
```

---

## 🚀 Quick Start (30 seconds)

### Step 1: Ensure Python 3.7+ is installed
```bash
python --version
```

### Step 2: Install dependencies (one-time only)
```bash
pip install -r requirements.txt
```

### Step 3: Start the mock server
```bash
python mock_server.py
```

**Expected Output:**
```
Loading Postman collection from: postman_collection.quickstreamapi.json
Found 89 endpoints
  ✓ GET    /api-keys/latest
  ✓ GET    /customers/<customerId>/accounts
  [... 87 more endpoints ...]

✓ Mock server setup complete with 89 endpoints

🚀 Starting mock server on http://127.0.0.1:5000
📚 API Documentation: http://127.0.0.1:5000/
💚 Health Check: http://127.0.0.1:5000/health
```

### Step 4: Server is ready!
- **Base URL:** `http://127.0.0.1:5000`
- **Health Check:** `http://127.0.0.1:5000/health`
- **Stop:** Press `CTRL+C` in terminal

---

## 🔐 Authentication

The mock server uses **HTTP Basic Authentication** to match production behavior.

### Authentication Format
```
Authorization: Basic <base64-encoded-credentials>
```

### Example with curl
```bash
# Using test:test credentials
curl -H "Authorization: Basic dGVzdDp0ZXN0" http://localhost:5000/customers/

# Using custom credentials
curl -H "Authorization: Basic $(echo -n 'username:password' | base64)" \
  http://localhost:5000/customers/
```

### Without Authentication
- Health check endpoint: `http://localhost:5000/health` (no auth required)
- Other endpoints will return: `401 Unauthorized`

---

## 📡 Testing Endpoints

### Quick Health Check (No Auth Required)
```bash
curl http://127.0.0.1:5000/health
```

Response:
```json
{
  "status": "healthy",
  "timestamp": "2024-04-30T12:34:56.789123"
}
```

### Example API Calls (With Auth)

#### Get Customer List
```bash
curl -H "Authorization: Basic dGVzdDp0ZXN0" \
  http://127.0.0.1:5000/customers/
```

#### Create New Customer
```bash
curl -X POST \
  -H "Authorization: Basic dGVzdDp0ZXN0" \
  -H "Content-Type: application/json" \
  -d '{
    "customerNumber": "TEST_001",
    "customerName": "Test Company",
    "emailAddress": "test@example.com"
  }' \
  http://127.0.0.1:5000/customers/
```

#### Get Transaction Details
```bash
curl -H "Authorization: Basic dGVzdDp0ZXN0" \
  http://127.0.0.1:5000/transactions/TXN001
```

---

## 🧪 Running Tests

### Validation Script (Recommended)
Comprehensive setup and configuration check:
```bash
python validate_setup.py
```

### Advanced API Testing
Run full test suite with proper authentication:
```bash
python test_api_client.py
```

This tests:
- Health endpoints
- Customer CRUD operations
- Transaction processing
- Business information
- Payment files
- PayTo agreements
- Single-use tokens
- And more...

### Basic Test Suite
```bash
python test_server.py
```

---

## ⚙️ Advanced Configuration

### Custom Port
```bash
python mock_server.py --port 8080
```
Then access: `http://127.0.0.1:8080`

### Custom Host (For Network Access)
```bash
python mock_server.py --host 0.0.0.0 --port 5000
```
Then from another machine: `http://<your-ip>:5000`

### Debug Mode (Show Detailed Logs)
```bash
python mock_server.py --debug
```

### Without Mock Endpoints (Barebones Server)
```bash
python mock_server.py --no-mock
```

### Custom Collection File
```bash
python mock_server.py --collection path/to/your/collection.json
```

### See All Options
```bash
python mock_server.py --help
```

---

## 📊 API Endpoints Overview

The mock server generates endpoints in these categories:

### 1. **Authentication**
- `GET /api-keys/latest` - Get latest API key

### 2. **Customers**
- `GET /customers/` - List all customers
- `POST /customers/` - Create new customer
- `GET /customers/{customerId}` - Get customer details
- `PUT /customers/{customerId}` - Update customer
- `PATCH /customers/{customerId}` - Partial update
- `GET /customers/{customerId}/accounts` - List customer accounts
- `GET /customers/{customerId}/recurring-payments` - List payments
- `GET /customers/{customerId}/transactions` - List transactions

### 3. **Accounts**
- `GET /accounts/{accountToken}` - Get account
- `POST /customers/accounts` - Register account
- `PATCH /accounts/{accountToken}` - Update account
- `DELETE /accounts/{accountToken}` - Disable account

### 4. **Transactions**
- `GET /transactions/` - List transactions
- `GET /transactions/{receiptNumber}` - Get transaction
- `POST /transactions/` - Create transaction
- `POST /transactions/{receiptNumber}/void` - Void transaction
- `GET /transactions/csv` - Export as CSV
- ... and 10+ more transaction operations

### 5. **Businesses**
- `GET /businesses/` - List businesses
- `GET /businesses/{businessCode}` - Get business
- `GET /businesses/{businessCode}/accepted-cards` - Get accepted cards
- `GET /businesses/{businessCode}/card-surcharges` - Get surcharges

### 6. **Payment Files**
- `POST /payment-files/` - Upload payment file
- `GET /payment-files/` - List payment files
- `GET /payment-files/{fileId}` - Get file details
- `GET /payment-files/{fileId}/errors` - Get file errors

### 7. **Single-Use Tokens**
- `POST /single-use-tokens/` - Create token
- `GET /single-use-tokens/{tokenId}` - Get token
- `POST /single-use-tokens/{tokenId}/three-ds2-authentication` - 3DS2 auth

### 8. **Recurring Payments**
- `GET /recurring-payments/{scheduleId}` - Get schedule
- `POST /customers/{customerId}/recurring-payments` - Create schedule
- `PUT /recurring-payments/{scheduleId}` - Update schedule
- `PATCH /recurring-payments/{scheduleId}` - Update status
- `GET /recurring-payments/{scheduleId}/transactions` - Get history

### 9. **PayTo Agreements**
- `POST /payto-agreements/` - Create agreement
- `GET /payto-agreements/{agreementToken}` - Get agreement
- `PATCH /payto-agreements/{agreementToken}` - Update agreement

### 10. **PayID**
- `POST /payids` - Register PayID
- `GET /payids/{payId}` - Get PayID details
- `PATCH /payids/{payId}` - Update PayID

### 11. **Credit Cards**
- `GET /credit-cards/card-schemes/{cardNumber}` - Get card scheme

### 12. **Root & Status**
- `GET /` - API root info
- `GET /health` - Health check

**Total: 89 endpoints**

---

## 🔧 Response Format

### Success Response (200 OK)
```json
{
  "customerId": "uuid-12345",
  "customerNumber": "TEST_CUSTOMER_ABC123",
  "customerName": "New Customer",
  "status": "ACTIVE",
  "createdAt": "2024-04-30T12:34:56.789123"
}
```

### Error Response (401 Unauthorized)
```json
{
  "links": [
    {
      "rel": "help",
      "href": "https://quickstream.support.qvalent.com/docs/quickstreamapi/v1/#401-unauthorized"
    }
  ],
  "status": "401",
  "requestMethod": "GET",
  "customerMessage": "The \"Authorization\" header contained an unknown auth-scheme.",
  "traceCode": "abc123"
}
```

---

## 💻 Integration Testing

### Using Postman
1. Import the `postman_collection.quickstreamapi.json` into Postman
2. Set `urlPrefix` variable to: `http://127.0.0.1:5000/`
3. Set `secretKey` variable to: `Basic dGVzdDp0ZXN0` (base64 of "test:test")
4. Run requests - they will hit your mock server

### Using Python
```python
import requests
import base64

base_url = "http://127.0.0.1:5000"
credentials = base64.b64encode(b"test:test").decode()

headers = {
    "Authorization": f"Basic {credentials}",
    "Content-Type": "application/json"
}

# List customers
response = requests.get(f"{base_url}/customers/", headers=headers)
print(response.json())

# Create customer
data = {
    "customerNumber": "CUST_001",
    "customerName": "Test Company"
}
response = requests.post(f"{base_url}/customers/", json=data, headers=headers)
print(response.json())
```

### Using JavaScript/Node.js
```javascript
const base64 = require('base64-js');
const credentials = base64.fromByteArray(Buffer.from('test:test'));
const headers = {
  'Authorization': `Basic ${credentials}`,
  'Content-Type': 'application/json'
};

fetch('http://127.0.0.1:5000/customers/', {
  method: 'GET',
  headers: headers
})
.then(r => r.json())
.then(data => console.log(data));
```

---

## 🐛 Troubleshooting

### "Port 5000 already in use"
```bash
# Use a different port
python mock_server.py --port 8080
```

### "Connection refused"
Make sure the server is running:
```bash
# In another terminal
python mock_server.py
```

### "401 Unauthorized"
Add proper authentication header:
```bash
curl -H "Authorization: Basic dGVzdDp0ZXN0" http://localhost:5000/...
```

### "Collection file not found"
Ensure you're in the correct directory:
```bash
pwd  # Check current directory
ls postman_collection.*.json  # Verify file exists
```

### "ImportError: No module named 'flask'"
Install dependencies:
```bash
pip install -r requirements.txt
```

---

## 🔄 Mock Response Generation Logic

The mock server intelligently generates responses based on:

1. **Endpoint Path** - Determines resource type (customers, transactions, etc.)
2. **HTTP Method** - GET returns lists/details, POST creates new items, etc.
3. **Route Parameters** - Uses IDs in URLs for realistic responses
4. **Dynamic Data** - Generates unique UUIDs and timestamps for each response

Examples:
- `POST /customers/` → Returns new customer with UUID
- `GET /customers/uuid-123` → Returns that customer's details
- `POST /transactions/` → Returns transaction with receipt number
- `DELETE /accounts/token-456` → Returns 204 with no content

---

## 📝 Customizing Mock Responses

To customize mock responses, edit `mock_server.py`:

```python
def generate_mock_response(endpoint):
    """Generate mock response based on endpoint"""
    method = endpoint.get("method", "GET").upper()
    path = endpoint.get("path", "/").lower()
    
    # Add your custom logic here
    if "custom-endpoint" in path:
        return {
            "customField": "customValue",
            "data": "your response"
        }
    
    # ... rest of response generation
```

---

## 🚪 Starting/Stopping the Server

### Start
```bash
# Simple start
python mock_server.py

# Start in background (Windows)
start python mock_server.py

# Start in background (Linux/Mac)
python mock_server.py &
```

### Stop
Press `CTRL+C` in the terminal where server is running

### Verify it's running
```bash
curl http://127.0.0.1:5000/health
```

---

## 📚 Additional Resources

- **Postman Collection:** `postman_collection.quickstreamapi.json`
- **Source Code:** `mock_server.py` (~500 lines)
- **Tests:** `test_api_client.py`
- **Documentation:** `COMPLETE_GUIDE.md`, `README.md`

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Mock server starts without errors
- [ ] Health endpoint responds: `http://localhost:5000/health`
- [ ] API endpoints respond with auth headers
- [ ] Test suite passes: `python test_api_client.py`

---

## 🎉 You're Ready!

Your virtual mock API environment is complete and ready for:
- ✅ Development/testing without real API calls
- ✅ Integration testing with other services
- ✅ Training and documentation
- ✅ CI/CD pipeline testing
- ✅ Performance/load testing
- ✅ Mocking production behavior

**Start the server and begin testing!**

```bash
python mock_server.py
```

Happy testing! 🚀
