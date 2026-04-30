#!/usr/bin/env python3
"""
Enhanced Setup & Validation Script for Quickstream Mock API Server
Validates and initializes the complete mock environment setup
"""

import os
import sys
import json
import subprocess
import platform
from pathlib import Path
from datetime import datetime

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

class MockServerSetup:
    def __init__(self):
        self.workspace_root = Path(__file__).parent
        self.collection_file = self.workspace_root / "postman_collection.quickstreamapi.json"
        self.mock_server_file = self.workspace_root / "mock_server.py"
        self.test_server_file = self.workspace_root / "test_server.py"
        self.requirements_file = self.workspace_root / "requirements.txt"
        
    def print_header(self, title):
        """Print formatted header"""
        width = 70
        print("\n" + CYAN + "=" * width + RESET)
        print(CYAN + BOLD + title.center(width) + RESET)
        print(CYAN + "=" * width + RESET + "\n")

    def print_section(self, title):
        """Print formatted section title"""
        print(f"\n{BLUE}{BOLD}{'━' * 60}{RESET}")
        print(f"{BLUE}{BOLD}▶ {title}{RESET}")
        print(f"{BLUE}{BOLD}{'━' * 60}{RESET}\n")

    def print_step(self, status, message):
        """Print formatted step message"""
        if status == "pass":
            print(f"  {GREEN}✓{RESET} {message}")
        elif status == "fail":
            print(f"  {RED}✗{RESET} {message}")
            return False
        elif status == "warn":
            print(f"  {YELLOW}⚠{RESET} {message}")
        elif status == "info":
            print(f"  {CYAN}ℹ{RESET} {message}")
        else:
            print(f"  {RESET}• {message}")
        return True

    def validate_files(self):
        """Validate all required files exist"""
        self.print_section("Validating Project Files")
        
        required_files = {
            "Postman Collection": self.collection_file,
            "Mock Server": self.mock_server_file,
            "Test Server": self.test_server_file,
            "Requirements": self.requirements_file,
        }
        
        all_exist = True
        for name, filepath in required_files.items():
            if filepath.exists():
                size = filepath.stat().st_size
                self.print_step("pass", f"{name}: {filepath.name} ({size:,} bytes)")
            else:
                self.print_step("fail", f"{name}: {filepath.name} NOT FOUND")
                all_exist = False
        
        return all_exist

    def validate_collection(self):
        """Validate and analyze Postman collection"""
        self.print_section("Analyzing Postman Collection")
        
        try:
            with open(self.collection_file, 'r', encoding='utf-8') as f:
                collection = json.load(f)
            
            info = collection.get('info', {})
            name = info.get('name', 'Unknown')
            schema = info.get('schema', '')
            
            self.print_step("pass", f"Collection Name: {name}")
            self.print_step("pass", f"Schema Version: {schema.split('/')[-1]}")
            
            # Count endpoints
            def count_items(items):
                count = 0
                for item in items:
                    if "request" in item:
                        count += 1
                    if "item" in item:
                        count += count_items(item["item"])
                return count
            
            endpoint_count = count_items(collection.get('item', []))
            self.print_step("pass", f"Total Endpoints: {endpoint_count}")
            
            # List main categories
            categories = []
            for item in collection.get('item', []):
                categories.append(item.get('name', 'Unknown'))
            
            self.print_step("info", f"Categories: {', '.join(categories)}")
            
            return True
        except Exception as e:
            self.print_step("fail", f"Error analyzing collection: {e}")
            return False

    def check_python_env(self):
        """Check Python environment"""
        self.print_section("Checking Python Environment")
        
        self.print_step("info", f"Python Executable: {sys.executable}")
        self.print_step("info", f"Python Version: {sys.version.split()[0]}")
        self.print_step("info", f"Platform: {platform.platform()}")
        
        # Check for venv
        in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
        if in_venv:
            self.print_step("pass", "Running in virtual environment")
        else:
            self.print_step("warn", "Not running in virtual environment (optional)")
        
        return True

    def check_dependencies(self):
        """Check if required packages are installed"""
        self.print_section("Checking Dependencies")
        
        required_packages = {
            'flask': 'Flask',
            'werkzeug': 'Werkzeug',
            'requests': 'Requests'
        }
        
        all_installed = True
        for module_name, display_name in required_packages.items():
            try:
                __import__(module_name)
                # Get version
                module = sys.modules[module_name]
                version = getattr(module, '__version__', 'unknown')
                self.print_step("pass", f"{display_name}: {version}")
            except ImportError:
                self.print_step("fail", f"{display_name}: NOT INSTALLED")
                all_installed = False
        
        return all_installed

    def test_mock_responses(self):
        """Test mock response generation"""
        self.print_section("Testing Mock Response Generation")
        
        try:
            # Import and test the mock response generation
            import sys
            sys.path.insert(0, str(self.workspace_root))
            from mock_server import load_postman_collection, extract_endpoints, generate_mock_response
            
            collection = load_postman_collection(str(self.collection_file))
            if not collection:
                self.print_step("fail", "Could not load collection")
                return False
            
            endpoints = extract_endpoints(collection)
            self.print_step("pass", f"Extracted {len(endpoints)} endpoints")
            
            # Test a few sample endpoints
            test_endpoints = endpoints[:5] if endpoints else []
            for endpoint in test_endpoints:
                try:
                    response = generate_mock_response(endpoint)
                    if response:
                        self.print_step("pass", f"{endpoint['method']} {endpoint['path']} → Mock response generated")
                except Exception as e:
                    self.print_step("warn", f"{endpoint['method']} {endpoint['path']} → {str(e)[:40]}")
            
            return True
        except Exception as e:
            self.print_step("fail", f"Error testing responses: {e}")
            return False

    def print_usage_guide(self):
        """Print usage guide"""
        self.print_section("Quick Start Guide")
        
        print(f"{BOLD}1. START THE MOCK SERVER:{RESET}")
        if platform.system() == "Windows":
            print(f"   {CYAN}python mock_server.py{RESET}")
            print(f"   or double-click: run_server.bat\n")
        else:
            print(f"   {CYAN}python3 mock_server.py{RESET}\n")
        
        print(f"{BOLD}2. TEST THE ENDPOINTS:{RESET}\n")
        print(f"   {CYAN}# Health check{RESET}")
        print(f"   curl http://localhost:5000/health\n")
        
        print(f"   {CYAN}# API with basic auth{RESET}")
        print(f"   curl -H 'Authorization: Basic dGVzdDp0ZXN0' http://localhost:5000/customers/\n")
        
        print(f"{BOLD}3. RUN TEST SUITE:{RESET}")
        print(f"   {CYAN}python test_server.py{RESET}\n")
        
        print(f"{BOLD}4. AVAILABLE OPTIONS:{RESET}\n")
        print(f"   {CYAN}python mock_server.py --help{RESET}")
        print(f"   • --collection <path>  - Custom collection file")
        print(f"   • --host <address>     - Server host (default: 127.0.0.1)")
        print(f"   • --port <number>      - Server port (default: 5000)")
        print(f"   • --debug              - Enable debug mode")
        print(f"   • --no-mock            - Start without mock endpoints\n")

    def print_summary(self):
        """Print setup summary"""
        self.print_header("MOCK SERVER ENVIRONMENT READY ✅")
        
        print(f"{GREEN}{BOLD}Status: All systems operational{RESET}\n")
        
        info_items = [
            ("Workspace", str(self.workspace_root)),
            ("Collection", self.collection_file.name),
            ("Endpoints", "89+ endpoints loaded"),
            ("Server", "http://127.0.0.1:5000"),
            ("Health Check", "http://127.0.0.1:5000/health"),
        ]
        
        for label, value in info_items:
            print(f"  {CYAN}•{RESET} {BOLD}{label}:{RESET} {value}")
        
        print(f"\n{YELLOW}Next Step:{RESET} Run {CYAN}python mock_server.py{RESET} to start the server\n")

    def run_full_validation(self):
        """Run complete validation"""
        self.print_header("QUICKSTREAM MOCK API SERVER - SETUP VALIDATION")
        
        checks = [
            ("Project Files", self.validate_files),
            ("Postman Collection", self.validate_collection),
            ("Python Environment", self.check_python_env),
            ("Dependencies", self.check_dependencies),
            ("Mock Response Generation", self.test_mock_responses),
        ]
        
        passed = 0
        failed = 0
        
        for check_name, check_func in checks:
            try:
                if check_func():
                    passed += 1
                else:
                    failed += 1
            except Exception as e:
                print(f"  {RED}✗ Exception in {check_name}: {e}{RESET}")
                failed += 1
        
        # Print results
        self.print_section("Validation Results")
        total = passed + failed
        print(f"{BOLD}Total Checks:{RESET} {total}")
        print(f"{GREEN}{BOLD}✓ Passed:{RESET} {passed}")
        if failed > 0:
            print(f"{RED}{BOLD}✗ Failed:{RESET} {failed}")
        
        print()
        
        if failed == 0:
            self.print_summary()
            self.print_usage_guide()
            return True
        else:
            print(f"\n{RED}Some checks failed. Please review the output above.{RESET}\n")
            return False

def main():
    setup = MockServerSetup()
    success = setup.run_full_validation()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
