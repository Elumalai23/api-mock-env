#!/usr/bin/env python3
"""
Advanced API Testing Client for Mock Server
Comprehensive testing with proper authentication and response validation
"""

import requests
import json
import base64
import sys
from datetime import datetime
from typing import Dict, List, Tuple, Any

# ANSI Colors
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

class MockAPITestClient:
    def __init__(self, base_url: str = "http://127.0.0.1:5000", api_key: str = "test-key"):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        self.results = []
        
    def get_auth_header(self) -> Dict[str, str]:
        """Generate Basic auth header"""
        credentials = base64.b64encode(f"{self.api_key}:{self.api_key}".encode()).decode()
        return {
            "Authorization": f"Basic {credentials}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    
    def print_header(self, title: str):
        """Print formatted header"""
        width = 70
        print("\n" + CYAN + "=" * width + RESET)
        print(CYAN + BOLD + title.center(width) + RESET)
        print(CYAN + "=" * width + RESET)
    
    def print_test_result(self, method: str, path: str, status: int, duration: float, success: bool):
        """Print individual test result"""
        status_text = f"{status}"
        if success:
            status_color = GREEN
            status_symbol = "✓"
        else:
            status_color = RED
            status_symbol = "✗"
        
        print(f"  {status_color}{status_symbol}{RESET} {method:6s} {path:50s} {status_color}{status_text}{RESET} ({duration:6.0f}ms)")
    
    def test_endpoint(self, method: str, path: str, data: Dict = None, expect_status: int = 200) -> Tuple[bool, Dict]:
        """Test a single endpoint"""
        url = f"{self.base_url}{path}"
        
        try:
            start_time = datetime.now()
            
            if method.upper() == "GET":
                response = self.session.get(url, headers=self.get_auth_header(), timeout=5)
            elif method.upper() == "POST":
                response = self.session.post(url, headers=self.get_auth_header(), json=data or {}, timeout=5)
            elif method.upper() == "PUT":
                response = self.session.put(url, headers=self.get_auth_header(), json=data or {}, timeout=5)
            elif method.upper() == "PATCH":
                response = self.session.patch(url, headers=self.get_auth_header(), json=data or {}, timeout=5)
            elif method.upper() == "DELETE":
                response = self.session.delete(url, headers=self.get_auth_header(), timeout=5)
            else:
                return False, {}
            
            duration = (datetime.now() - start_time).total_seconds() * 1000
            success = response.status_code == expect_status
            
            self.print_test_result(method, path, response.status_code, duration, success)
            
            result = {
                "method": method,
                "path": path,
                "status": response.status_code,
                "duration": duration,
                "success": success,
                "response": response.json() if response.text else {}
            }
            self.results.append(result)
            
            return success, result.get("response", {})
        
        except requests.exceptions.ConnectionError:
            print(f"  {RED}✗{RESET} {method:6s} {path:50s} {RED}CONNECTION ERROR{RESET}")
            self.results.append({
                "method": method,
                "path": path,
                "status": 0,
                "error": "Connection refused"
            })
            return False, {}
        except Exception as e:
            print(f"  {RED}✗{RESET} {method:6s} {path:50s} {RED}{str(e)[:30]}{RESET}")
            return False, {}
    
    def test_health_check(self):
        """Test health check endpoint"""
        print(f"\n{BOLD}Health & Status Endpoints{RESET}")
        print("─" * 70)
        
        self.test_endpoint("GET", "/health", expect_status=200)
    
    def test_customer_endpoints(self):
        """Test customer-related endpoints"""
        print(f"\n{BOLD}Customer Endpoints{RESET}")
        print("─" * 70)
        
        # List customers
        self.test_endpoint("GET", "/customers/", expect_status=200)
        
        # Create customer
        customer_data = {
            "customerNumber": "TEST_CUST_001",
            "customerName": "Test Customer",
            "phoneNumber": "0249111222",
            "emailAddress": "test@example.com",
            "preferredNotificationMedium": "EMAIL"
        }
        success, response = self.test_endpoint("POST", "/customers/", data=customer_data, expect_status=201)
        
        customer_id = response.get("customerId", "CUST_TEST_001") if success else "CUST_TEST_001"
        
        # Get customer
        self.test_endpoint("GET", f"/customers/{customer_id}", expect_status=200)
        
        # List customer accounts
        self.test_endpoint("GET", f"/customers/{customer_id}/accounts", expect_status=200)
        
        # Update customer
        update_data = {"customerName": "Updated Customer"}
        self.test_endpoint("PATCH", f"/customers/{customer_id}", data=update_data, expect_status=200)
    
    def test_transaction_endpoints(self):
        """Test transaction-related endpoints"""
        print(f"\n{BOLD}Transaction Endpoints{RESET}")
        print("─" * 70)
        
        # List transactions
        self.test_endpoint("GET", "/transactions/", expect_status=200)
        
        # Create transaction
        transaction_data = {
            "transactionType": "PAYMENT",
            "principalAmount": 100.00,
            "currency": "AUD"
        }
        success, response = self.test_endpoint("POST", "/transactions/", data=transaction_data, expect_status=201)
        
        receipt_number = response.get("receiptNumber", "TXN_TEST_001") if success else "TXN_TEST_001"
        
        # Get transaction
        self.test_endpoint("GET", f"/transactions/{receipt_number}", expect_status=200)
    
    def test_business_endpoints(self):
        """Test business-related endpoints"""
        print(f"\n{BOLD}Business Endpoints{RESET}")
        print("─" * 70)
        
        # List businesses
        self.test_endpoint("GET", "/businesses/", expect_status=200)
        
        # Get specific business
        self.test_endpoint("GET", "/businesses/BUS_001", expect_status=200)
        
        # Get business accepted cards
        self.test_endpoint("GET", "/businesses/BUS_001/accepted-cards", expect_status=200)
        
        # Get card surcharges
        self.test_endpoint("GET", "/businesses/BUS_001/card-surcharges", expect_status=200)
    
    def test_account_endpoints(self):
        """Test account-related endpoints"""
        print(f"\n{BOLD}Account Endpoints{RESET}")
        print("─" * 70)
        
        # Get account
        self.test_endpoint("GET", "/accounts/ACC_001", expect_status=200)
        
        # Update account
        update_data = {"cardholderName": "Test Cardholder"}
        self.test_endpoint("PATCH", "/accounts/ACC_001", data=update_data, expect_status=200)
    
    def test_payment_file_endpoints(self):
        """Test payment file endpoints"""
        print(f"\n{BOLD}Payment File Endpoints{RESET}")
        print("─" * 70)
        
        # List payment files
        self.test_endpoint("GET", "/payment-files/", expect_status=200)
        
        # Upload payment file
        file_data = {"fileName": "payments.csv"}
        self.test_endpoint("POST", "/payment-files/", data=file_data, expect_status=201)
    
    def test_single_use_tokens(self):
        """Test single-use token endpoints"""
        print(f"\n{BOLD}Single-Use Token Endpoints{RESET}")
        print("─" * 70)
        
        # Create single-use token
        token_data = {"accountType": "CREDIT_CARD"}
        success, response = self.test_endpoint("POST", "/single-use-tokens/", data=token_data, expect_status=201)
        
        token_id = response.get("singleUseTokenId", "SUT_001") if success else "SUT_001"
    
    def test_recurring_payment_endpoints(self):
        """Test recurring payment endpoints"""
        print(f"\n{BOLD}Recurring Payment Endpoints{RESET}")
        print("─" * 70)
        
        # List recurring payments
        self.test_endpoint("GET", "/customers/CUST_001/recurring-payments", expect_status=200)
        
        # Create recurring payment
        payment_data = {
            "paymentScheduleCode": "SCHED_001",
            "scheduleType": "STOP_AFTER_SET_AMOUNT",
            "frequency": "WEEKLY",
            "instalmentAmount": 10.00,
            "totalPaymentAmount": 100.00,
            "currency": "AUD"
        }
        self.test_endpoint("POST", "/customers/CUST_001/recurring-payments", data=payment_data, expect_status=201)
    
    def test_payto_agreements(self):
        """Test PayTo agreement endpoints"""
        print(f"\n{BOLD}PayTo Agreement Endpoints{RESET}")
        print("─" * 70)
        
        # Create PayTo agreement
        agreement_data = {
            "paymentMethod": "PAYTO",
            "frequency": "ONE_OFF"
        }
        success, response = self.test_endpoint("POST", "/payto-agreements/", data=agreement_data, expect_status=201)
        
        if success:
            agreement_token = response.get("agreementToken", "PA_001")
            self.test_endpoint("GET", f"/payto-agreements/{agreement_token}", expect_status=200)
    
    def test_payid_endpoints(self):
        """Test PayID endpoints"""
        print(f"\n{BOLD}PayID Endpoints{RESET}")
        print("─" * 70)
        
        # Register PayID
        payid_data = {"payId": "test@example.com"}
        success, response = self.test_endpoint("POST", "/payids", data=payid_data, expect_status=201)
        
        if success:
            payid_id = response.get("id", "PID_001")
            self.test_endpoint("GET", f"/payids/{payid_id}", expect_status=200)
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("TEST SUMMARY")
        
        total_tests = len(self.results)
        successful_tests = sum(1 for r in self.results if r.get("success", False))
        failed_tests = total_tests - successful_tests
        avg_duration = sum(r.get("duration", 0) for r in self.results) / total_tests if total_tests > 0 else 0
        
        print(f"\n{BOLD}Results:{RESET}")
        print(f"  {GREEN}✓ Total Tests:{RESET} {total_tests}")
        print(f"  {GREEN}✓ Successful:{RESET} {successful_tests}")
        if failed_tests > 0:
            print(f"  {RED}✗ Failed:{RESET} {failed_tests}")
        print(f"  {CYAN}⏱ Average Duration:{RESET} {avg_duration:.0f}ms")
        
        success_rate = (successful_tests / total_tests * 100) if total_tests > 0 else 0
        print(f"  {CYAN}Success Rate:{RESET} {success_rate:.1f}%")
        
        if failed_tests == 0:
            print(f"\n{GREEN}{BOLD}✓ All tests passed!{RESET}\n")
        else:
            print(f"\n{YELLOW}{BOLD}⚠ Some tests failed. Review output above.{RESET}\n")
    
    def run_all_tests(self):
        """Run all test suites"""
        self.print_header("QUICKSTREAM MOCK API SERVER - COMPREHENSIVE TEST SUITE")
        
        test_suites = [
            ("Health Check", self.test_health_check),
            ("Customers", self.test_customer_endpoints),
            ("Transactions", self.test_transaction_endpoints),
            ("Businesses", self.test_business_endpoints),
            ("Accounts", self.test_account_endpoints),
            ("Payment Files", self.test_payment_file_endpoints),
            ("Single-Use Tokens", self.test_single_use_tokens),
            ("Recurring Payments", self.test_recurring_payment_endpoints),
            ("PayTo Agreements", self.test_payto_agreements),
            ("PayID", self.test_payid_endpoints),
        ]
        
        for suite_name, suite_func in test_suites:
            try:
                suite_func()
            except Exception as e:
                print(f"\n{RED}Error in {suite_name}: {e}{RESET}")
        
        self.print_summary()
        
        return len([r for r in self.results if r.get("success", False)]) == len([r for r in self.results if "success" in r])

def main():
    """Main entry point"""
    client = MockAPITestClient()
    success = client.run_all_tests()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
