# Quickstream Mock API Server

A Python-based virtual mock server generator that creates REST API endpoints from a Postman collection JSON file.

## Features

- ✅ Automatically generates mock endpoints from Postman collection
- ✅ Supports all HTTP methods (GET, POST, PUT, PATCH, DELETE)
- ✅ Generates realistic mock responses
- ✅ Basic authentication support
- ✅ Easy to run with minimal configuration
- ✅ Extensible and customizable

## Requirements

- Python 3.7+
- Flask 2.3.3+

## Installation

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the mock server with the default Postman collection:

```bash
python mock_server.py
```

### Custom Collection File

```bash
python mock_server.py --collection path/to/your/collection.json
```

### Custom Host and Port

```bash
python mock_server.py --host 0.0.0.0 --port 8080
```

### Debug Mode

```bash
python mock_server.py --debug
```

## Full Command Line Options

```
usage: mock_server.py [-h] [--collection COLLECTION] [--host HOST] [--port PORT] [--debug]

Virtual Mock Server Generator from Postman Collection

optional arguments:
  -h, --help            show this help message and exit
  --collection COLLECTION
                        Path to Postman collection JSON file
  --host HOST           Host to run server on (default: 127.0.0.1)
  --port PORT           Port to run server on (default: 5000)
  --debug               Run in debug mode
```

## Example

Start the server:

```bash
python mock_server.py
```

The server will start on `http://127.0.0.1:5000`

Available endpoints:
- `GET /` - Root endpoint with server info
- `GET /health` - Health check endpoint
- `GET /rest/v1/customers` - List customers
- `POST /rest/v1/customers` - Create customer
- `GET /rest/v1/transactions` - List transactions
- `POST /rest/v1/transactions` - Create transaction
- And many more...

## Testing the Mock Server

### Using cURL

```bash
# Get root info
curl http://127.0.0.1:5000/

# Health check
curl http://127.0.0.1:5000/health

# Get customers list
curl -H "Authorization: Bearer token123" http://127.0.0.1:5000/rest/v1/customers

# Create a transaction
curl -X POST \
  -H "Authorization: Bearer token123" \
  -H "Content-Type: application/json" \
  -d '{"principalAmount": 100.00, "currency": "AUD"}' \
  http://127.0.0.1:5000/rest/v1/transactions
```

### Using Python

```python
import requests

# Health check
response = requests.get('http://127.0.0.1:5000/health')
print(response.json())

# Get customers
headers = {'Authorization': 'Bearer token123'}
response = requests.get('http://127.0.0.1:5000/rest/v1/customers', headers=headers)
print(response.json())
```

### Using Postman

1. Import the Postman collection
2. Update the `urlPrefix` variable to `http://127.0.0.1:5000/rest/v1/`
3. Set the `secretKey` variable to any value
4. Run your requests against the mock server

## Response Examples

### Create Customer Response
```json
{
  "customerId": "550e8400-e29b-41d4-a716-446655440000",
  "customerNumber": "TEST_CUSTOMER_ABC1",
  "customerName": "New Customer",
  "status": "ACTIVE"
}
```

### Create Transaction Response
```json
{
  "receiptNumber": "TXN_A1B2C3D4",
  "transactionType": "PAYMENT",
  "status": "Approved",
  "principalAmount": 100.0,
  "transactionDateTime": "2024-01-21T10:30:45.123456"
}
```

### List Customers Response
```json
{
  "customers": [
    {
      "customerId": "CUST001",
      "customerNumber": "TEST_CUSTOMER_1111",
      "customerName": "Test Customer"
    },
    {
      "customerId": "CUST002",
      "customerNumber": "TEST_CUSTOMER_2222",
      "customerName": "Another Customer"
    }
  ]
}
```

## Supported Endpoints

The mock server automatically generates handlers for all endpoints in the Postman collection, including:

- **API Keys**: Latest API key retrieval
- **Accounts**: Create, list, get, update, disable accounts
- **Businesses**: Business info, accepted cards, card surcharges
- **Credit Cards**: Card scheme lookup
- **Customers**: Search, create, update, list customers
- **Transactions**: Take payments, refunds, pre-authorizations, capture, void
- **Recurring Payments**: Create, update, list recurring payments
- **Single Use Tokens**: Create tokens for cards and bank accounts
- **PayTo Agreements**: Create, update, suspend, cancel agreements
- **Payment Files**: Upload and manage payment files
- **PayID**: Register and manage PayID

## Features

### Authentication
- Basic HTTP Authorization header support
- All endpoints validate Authorization header

### Mock Data Generation
- Auto-generates realistic IDs (UUIDs, receipt numbers, tokens)
- Includes timestamps and status fields
- Returns appropriate HTTP status codes (200, 201, 204, 401)

### Error Handling
- Authentication validation
- Proper HTTP status codes
- Informative error messages

## Customization

To customize responses for specific endpoints, modify the `generate_mock_response()` function in `mock_server.py`:

```python
def generate_mock_response(endpoint):
    """Generate mock response based on endpoint"""
    # Add your custom logic here
    if "custom-endpoint" in endpoint["path"].lower():
        return {"customField": "customValue"}
    # ... rest of the function
```

## Troubleshooting

### Port already in use
```bash
python mock_server.py --port 8080
```

### Collection file not found
Make sure the Postman collection file path is correct:
```bash
python mock_server.py --collection ./postman_collection.quickstreamapi.json
```

### Authorization errors
Add Authorization header to your requests:
```bash
curl -H "Authorization: Bearer any-token" http://127.0.0.1:5000/rest/v1/customers
```

## License

MIT License

## Support

For issues or questions, refer to the Postman collection documentation or modify the mock server as needed for your testing requirements.
