"""
Virtual Mock Server Generator from Postman Collection
Generates mock API endpoints based on Postman collection JSON
"""

import json
import os
import sys
import argparse
from flask import Flask, request, jsonify, send_file, Response
from functools import wraps
import uuid
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)

# Mock data storage
mock_data = {
    "customers": {},
    "accounts": {},
    "transactions": {},
    "businesses": {},
    "recurring_payments": {},
    "payto_agreements": {},
    "payids": {}
}


def load_postman_collection(filepath):
    """Load Postman collection JSON file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading collection: {e}")
        return None


def extract_endpoints(collection):
    """Extract all endpoints from Postman collection"""
    endpoints = []
    
    def process_items(items, parent_name=""):
        for item in items:
            if "request" in item:
                method = item["request"].get("method", "GET")
                url_obj = item["request"].get("url", {})
                
                # Handle different URL formats
                if isinstance(url_obj, str):
                    path = url_obj
                elif isinstance(url_obj, dict):
                    # Build path from host and path
                    host = url_obj.get("host", [])
                    path_parts = url_obj.get("path", [])
                    
                    if host:
                        host_str = "/".join(host).replace("{{urlPrefix}}", "").lstrip("/")
                        path = "/" + host_str + "/" + "/".join(path_parts)
                    else:
                        path = "/" + "/".join(path_parts)
                else:
                    path = "/"
                
                # Clean up path
                path = path.replace("{{urlPrefix}}", "").replace("//", "/")
                path = path.lstrip("/")
                path = "/" + path if path else "/"
                
                # Replace Postman variables with Flask route patterns
                path = path.replace("{{", "<").replace("}}", ">")
                
                body = item["request"].get("body", {})
                headers = item["request"].get("header", [])
                
                endpoint = {
                    "name": item.get("name", "Unknown"),
                    "method": method,
                    "path": path,
                    "body": body,
                    "headers": headers,
                    "parent": parent_name
                }
                endpoints.append(endpoint)
            
            # Process nested items
            if "item" in item:
                process_items(item["item"], item.get("name", ""))
    
    if "item" in collection:
        process_items(collection["item"])
    
    return endpoints


def generate_mock_response(endpoint):
    """Generate mock response based on endpoint"""
    method = endpoint.get("method", "GET").upper()
    path = endpoint.get("path", "/").lower()

    # normalize path parts and skip common prefixes
    parts = [p for p in path.split("/") if p]
    parts = [p for p in parts if p not in ("rest", "v1")]
    resource = parts[0] if parts else ""

    # Single Use Tokens
    if "single-use-token" in resource or "single-use-tokens" in resource:
        if method == "POST":
            return {
                "singleUseTokenId": "SUT_" + str(uuid.uuid4())[:12].upper(),
                "accountType": "CREDIT_CARD",
                "status": "ACTIVE",
                "createdAt": datetime.now().isoformat()
            }
        elif method == "GET":
            token_id = parts[1] if len(parts) > 1 else "SUT001"
            return {"singleUseTokenId": token_id, "status": "ACTIVE"}

    # Transactions
    if "transactions" in resource:
        if method == "POST":
            return {
                "receiptNumber": "TXN_" + str(uuid.uuid4())[:10].upper(),
                "transactionType": "PAYMENT",
                "status": "Approved",
                "principalAmount": 100.00,
                "currency": "AUD",
                "transactionDateTime": datetime.now().isoformat()
            }
        elif method == "GET":
            # if a specific receipt is requested
            if len(parts) > 1:
                return {
                    "receiptNumber": parts[1],
                    "transactionType": "PAYMENT",
                    "status": "Approved",
                    "principalAmount": 100.00,
                    "transactionDateTime": datetime.now().isoformat()
                }
            return {"transactions": [{"receiptNumber": "TXN001", "status": "Approved"}]}

    # Customers
    if "customers" in resource:
        if method == "POST":
            return {
                "customerId": str(uuid.uuid4()),
                "customerNumber": "TEST_CUSTOMER_" + str(uuid.uuid4())[:6].upper(),
                "customerName": "New Customer",
                "status": "ACTIVE",
                "createdAt": datetime.now().isoformat()
            }
        elif method == "GET":
            if len(parts) > 1:
                cust_id = parts[1]
                return {"customerId": cust_id, "customerNumber": "CUSTNUM", "customerName": "Test Customer", "status": "ACTIVE"}
            return {"customers": [{"customerId": "CUST001", "customerName": "Test Customer"}]}

    # Accounts
    if "accounts" in resource:
        if method == "POST":
            return {"accountToken": "ACC_" + str(uuid.uuid4())[:8].upper(), "status": "ACTIVE"}
        elif method == "GET":
            if len(parts) > 1:
                return {"accountToken": parts[1], "status": "ACTIVE"}
            return {"accounts": [{"accountToken": "ACC001", "status": "ACTIVE"}]}

    # Payment files / CSV
    if "payment-files" in resource or "csv" in path or "flat-file" in path:
        if method == "GET" and ("csv" in path or "flat-file" in path):
            return Response("receipt_number,transaction_type,amount,status\nTXN001,PAYMENT,100.00,Approved", mimetype="text/plain")
        if method == "POST":
            return {"paymentFileId": "PF_" + str(uuid.uuid4())[:8].upper(), "status": "UPLOADED"}
        return {"paymentFiles": [{"paymentFileId": "PF001", "status": "PROCESSED"}]}

    # Businesses
    if "businesses" in resource:
        if method == "GET" and len(parts) > 1:
            return {"businessCode": parts[1], "businessName": "Test Business", "status": "ACTIVE"}
        return {"businesses": [{"businessCode": "BUS001", "businessName": "Test Business"}]}

    # PayTo agreements
    if "payto-agreements" in resource:
        if method == "POST":
            return {"agreementToken": "PA_" + str(uuid.uuid4())[:12].upper(), "status": "ACTIVE"}
        if method == "GET" and len(parts) > 1:
            return {"agreementToken": parts[1], "status": "ACTIVE"}

    # PayIDs
    if "payids" in resource:
        if method == "POST":
            return {"id": str(uuid.uuid4()), "payId": "test@example.com", "status": "REGISTERED"}
        return {"payids": [{"id": "PID001", "payId": "test@example.com"}]}

    # Credit-card scheme
    if "credit-cards" in resource or "card-schemes" in path:
        return {"cardScheme": "VISA", "cardNumber": "411111", "cardType": "Credit"}

    # Default fallback: helpful debug response so you can see the route matched
    return {
        "message": "Mock response - default",
        "matched_path": path,
        "method": method,
        "timestamp": datetime.now().isoformat()
    }


def require_auth(f):
    """Authentication decorator"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Log incoming request for debugging
        try:
            body_text = request.get_data(as_text=True)
        except Exception:
            body_text = ''
        print(f"[{datetime.now().isoformat()}] Incoming request: {request.method} {request.url}\n  Headers: {dict(request.headers)}\n  Body: {body_text}")

        auth_header = request.headers.get('Authorization', '')
        # Enforce Basic auth scheme to mirror production behavior
        if not auth_header or not auth_header.strip().startswith('Basic '):
            trace = uuid.uuid4().hex[:6]
            error_payload = {
                "links": [
                    {
                        "rel": "help",
                        "href": "https://quickstream.support.qvalent.com/docs/quickstreamapi/v1/#401-unauthorized",
                        "requestMethod": "GET"
                    },
                    {
                        "rel": "help",
                        "href": "https://quickstream.support.qvalent.com/docs/quickstreamapi/v1/single-use-tokens",
                        "requestMethod": "GET"
                    }
                ],
                "status": "401",
                "requestMethod": request.method,
                "requestUrl": request.url,
                "customerMessage": "The \"Authorization\" header contained an unknown auth-scheme. The \"Authorization\" header value should be \"Basic \" followed by your Base64 encoded API key.",
                "developerMessage": "The \"Authorization\" header contained an unknown auth-scheme. The \"Authorization\" header value should be \"Basic \" followed by your Base64 encoded API key.",
                "traceCode": trace
            }
            return jsonify(error_payload), 401

        return f(*args, **kwargs)
    return decorated_function


def create_route_handler(endpoint):
    """Create a route handler for an endpoint"""
    def handler(**kwargs):
        response_data = generate_mock_response(endpoint)

        if isinstance(response_data, Response):
            return response_data

        if endpoint["method"] == "GET":
            return jsonify(response_data), 200
        elif endpoint["method"] in ["POST", "PUT"]:
            return jsonify(response_data), 201
        elif endpoint["method"] == "PATCH":
            return jsonify(response_data), 200
        elif endpoint["method"] == "DELETE":
            return jsonify({"message": "Resource deleted successfully"}), 204
        else:
            return jsonify(response_data), 200

    # Ensure unique function name before registering with Flask
    func_name = f"handler_{endpoint['method']}_{abs(hash(endpoint['path']))}_{uuid.uuid4().hex[:8]}"
    handler.__name__ = func_name

    # Register route using add_url_rule with a unique endpoint name to avoid collisions
    try:
        app.add_url_rule(endpoint["path"], endpoint=func_name, view_func=require_auth(handler), methods=[endpoint["method"]])
    except Exception:
        # If registration fails (unlikely), fall back to route decorator (last resort)
        decorated = require_auth(handler)
        app.route(endpoint["path"], methods=[endpoint["method"]])(decorated)

    return handler


def setup_mock_server(collection_path):
    """Setup mock server from Postman collection"""
    print(f"Loading Postman collection from: {collection_path}")
    
    collection = load_postman_collection(collection_path)
    if not collection:
        return False
    
    endpoints = extract_endpoints(collection)
    print(f"Found {len(endpoints)} endpoints")
    
    # Create routes for each endpoint
    for endpoint in endpoints:
        try:
            create_route_handler(endpoint)
            print(f"  ✓ {endpoint['method']:6s} {endpoint['path']}")
        except Exception as e:
            print(f"  ✗ {endpoint['method']:6s} {endpoint['path']} - Error: {e}")
    
    print(f"\n✓ Mock server setup complete with {len(endpoints)} endpoints")
    return True


def register_basic_endpoints(endpoint_count=0):
    """Register basic root and health endpoints."""
    @app.route('/', methods=['GET'])
    def root():
        return jsonify({
            "message": "Quickstream Mock API Server",
            "version": "1.0",
            "endpoints": endpoint_count,
            "status": "running"
        }), 200

    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()}), 200


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Virtual Mock Server Generator from Postman Collection'
    )
    parser.add_argument(
        '--collection',
        type=str,
        default='postman_collection.quickstreamapi.json',
        help='Path to Postman collection JSON file'
    )
    parser.add_argument(
        '--host',
        type=str,
        default='127.0.0.1',
        help='Host to run server on'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=5000,
        help='Port to run server on'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Run in debug mode'
    )
    parser.add_argument(
        '--no-mock',
        action='store_true',
        help='Start server without creating mock endpoints from the Postman collection'
    )
    
    args = parser.parse_args()
    
    # If not running mock routes, skip collection parsing and only register basic endpoints
    if args.no_mock:
        print("Starting server without creating mock endpoints (no-mock mode)")
        register_basic_endpoints(endpoint_count=0)
    else:
        # Check if collection file exists
        if not os.path.exists(args.collection):
            print(f"Error: Collection file '{args.collection}' not found")
            sys.exit(1)

        # Setup mock server
        if not setup_mock_server(args.collection):
            print("Failed to setup mock server")
            sys.exit(1)

        # Register basic endpoints and reflect endpoint count
        collection = load_postman_collection(args.collection)
        endpoints = extract_endpoints(collection) if collection else []
        register_basic_endpoints(endpoint_count=len(endpoints))

    # Run Flask app
    print(f"\n🚀 Starting mock server on http://{args.host}:{args.port}")
    print(f"📚 API Documentation: http://{args.host}:{args.port}/")
    print(f"💚 Health Check: http://{args.host}:{args.port}/health")
    print("\nPress CTRL+C to stop the server\n")

    app.run(
        host=args.host,
        port=args.port,
        debug=args.debug,
        use_reloader=False
    )


if __name__ == '__main__':
    main()
