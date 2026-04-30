# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

Open Command Prompt or PowerShell in the project folder and run:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Mock Server

**Option A: Using Batch File (Easiest for Windows)**

Double-click on: `run_server.bat`

**Option B: Using PowerShell Script**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\run_server.ps1
```

**Option C: Using Command Line**

```bash
python mock_server.py
```

### Step 3: Access the Server

Once the server is running, open your browser and visit:

- **API Homepage:** http://127.0.0.1:5000/
- **Health Check:** http://127.0.0.1:5000/health

## 📋 Sample API Calls

### 1. Get API Info
```bash
curl http://127.0.0.1:5000/
```

### 2. Health Check
```bash
curl http://127.0.0.1:5000/health
```

### 3. List Customers (with Auth)
```bash
curl -H "Authorization: Bearer test-key" http://127.0.0.1:5000/rest/v1/customers
```

### 4. Create a Transaction
```bash
curl -X POST \
  -H "Authorization: Bearer test-key" \
  -H "Content-Type: application/json" \
  -d '{"principalAmount": 100.00, "currency": "AUD"}' \
  http://127.0.0.1:5000/rest/v1/transactions
```

## 🔧 Advanced Options

### Run on Different Port
```bash
python mock_server.py --port 8080
```

### Run on Specific Host
```bash
python mock_server.py --host 0.0.0.0 --port 5000
```

### Enable Debug Mode
```bash
python mock_server.py --debug
```

## 📚 Testing with Postman

1. Import the Postman collection: `postman_collection.quickstreamapi.json`
2. Update the collection variables:
   - `urlPrefix`: `http://127.0.0.1:5000/rest/v1/`
   - `secretKey`: Any value (e.g., `test-secret`)
   - `publishableKey`: Any value (e.g., `test-publishable`)
3. Run your requests against the mock server

## 🛠️ Generate Endpoints Automatically

The server automatically:
- Parses the Postman collection JSON
- Creates Flask routes for every endpoint
- Generates realistic mock responses
- Handles all HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Validates Authorization headers

## 📊 Supported Endpoint Categories

- ✅ API Keys
- ✅ Accounts
- ✅ Businesses
- ✅ Credit Cards
- ✅ Customers
- ✅ Transactions
- ✅ Recurring Payments
- ✅ Single Use Tokens
- ✅ Payment Files
- ✅ PayTo Agreements
- ✅ PayID

## 🐛 Troubleshooting

### Python not found
- Install Python from https://www.python.org/
- Add Python to PATH environment variable

### Port already in use
```bash
python mock_server.py --port 8080
```

### Permission denied (PowerShell)
Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Module not found (Flask)
```bash
pip install -r requirements.txt --upgrade
```

## 📖 Full Documentation

See `README.md` for complete documentation including:
- Detailed installation instructions
- Full command-line options
- Response examples
- Customization guide
- API endpoint list

## 💡 Tips

- Use `--debug` flag during development for auto-reload on code changes
- All endpoints return 200/201 success codes (except errors)
- Mock data includes realistic IDs, timestamps, and statuses
- Authentication header is required for most endpoints
- CSV endpoints return plain text responses

## ⚡ Next Steps

1. Start the mock server
2. Import collection into Postman
3. Update base URL to local server
4. Test your API calls
5. Customize responses as needed

Enjoy your mock API server! 🎉
