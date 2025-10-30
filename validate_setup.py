#!/usr/bin/env python3
"""
SAG-OS Developer Setup Validation Script
Validates proper installation and configuration for development
"""

import sys
import os
import platform
import subprocess
import requests
import time
import json
from pathlib import Path

class Colors:
    """Console colors for output formatting"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'

class SAGOSValidator:
    def __init__(self):
        self.checks_passed = 0
        self.checks_failed = 0
        self.warnings = 0
        self.server_process = None
        
    def print_header(self, title):
        """Print formatted section header"""
        print(f"\n{Colors.BLUE}{'=' * 60}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.WHITE}{title}{Colors.END}")
        print(f"{Colors.BLUE}{'=' * 60}{Colors.END}")
        
    def print_check(self, description, status, details=""):
        """Print formatted check result"""
        if status == "PASS":
            icon = f"{Colors.GREEN}✅{Colors.END}"
            self.checks_passed += 1
        elif status == "FAIL":
            icon = f"{Colors.RED}❌{Colors.END}"
            self.checks_failed += 1
        elif status == "WARN":
            icon = f"{Colors.YELLOW}⚠️{Colors.END}"
            self.warnings += 1
        else:
            icon = "ℹ️"
            
        print(f"{icon} {description}")
        if details:
            print(f"   {Colors.CYAN}{details}{Colors.END}")
            
    def check_python_version(self):
        """Check Python version compatibility"""
        self.print_header("🐍 Python Environment Validation")
        
        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        
        if version >= (3, 8):
            self.print_check(f"Python version {version_str}", "PASS", "Compatible with SAG-OS")
        elif version >= (3, 6):
            self.print_check(f"Python version {version_str}", "WARN", "Works but 3.8+ recommended")
        else:
            self.print_check(f"Python version {version_str}", "FAIL", "Requires Python 3.8+")
            
        # Check virtual environment
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            self.print_check("Virtual environment", "PASS", f"Active: {sys.prefix}")
        else:
            self.print_check("Virtual environment", "WARN", "Not detected - recommended for development")
            
    def check_required_files(self):
        """Check presence of required project files"""
        self.print_header("📁 Project File Structure Validation")
        
        required_files = [
            ("working_gcp_server.py", "Main server application"),
            ("gcp_style_dashboard.html", "Dashboard interface"), 
            ("README.md", "Project documentation"),
            ("CONTRIBUTING.md", "Developer guide"),
            ("API_DOCUMENTATION.md", "API reference"),
            ("SAG-OS_API_Collection.postman_collection.json", "Postman collection")
        ]
        
        for filename, description in required_files:
            if os.path.exists(filename):
                size = os.path.getsize(filename)
                self.print_check(f"{filename}", "PASS", f"{description} ({size:,} bytes)")
            else:
                self.print_check(f"{filename}", "WARN", f"Missing: {description}")
                
        # Check for optional files
        optional_files = [
            ("requirements.txt", "Python dependencies"),
            (".gitignore", "Git ignore rules"),
            ("integration_test_suite.py", "Test framework")
        ]
        
        for filename, description in optional_files:
            if os.path.exists(filename):
                self.print_check(f"{filename} (optional)", "PASS", description)
                
    def check_python_dependencies(self):
        """Check Python package dependencies"""
        self.print_header("📦 Python Dependencies Validation")
        
        # Core Python modules (should be available)
        core_modules = [
            ("json", "JSON processing"),
            ("http.server", "HTTP server"),
            ("datetime", "Date/time handling"),
            ("urllib.parse", "URL parsing"),
            ("sqlite3", "Database support")
        ]
        
        for module, description in core_modules:
            try:
                __import__(module)
                self.print_check(f"Module: {module}", "PASS", description)
            except ImportError:
                self.print_check(f"Module: {module}", "FAIL", f"Missing: {description}")
                
        # Optional modules for enhanced functionality
        optional_modules = [
            ("requests", "HTTP client for testing"),
            ("concurrent.futures", "Async processing"),
            ("threading", "Multi-threading support")
        ]
        
        for module, description in optional_modules:
            try:
                __import__(module)
                self.print_check(f"Module: {module} (optional)", "PASS", description)
            except ImportError:
                self.print_check(f"Module: {module} (optional)", "WARN", f"Recommended: {description}")
                
    def check_system_resources(self):
        """Check system resources and environment"""
        self.print_header("💻 System Environment Validation")
        
        # Operating system
        os_name = platform.system()
        os_version = platform.release()
        self.print_check(f"Operating System", "PASS", f"{os_name} {os_version}")
        
        # Python executable
        python_exe = sys.executable
        self.print_check(f"Python executable", "PASS", python_exe)
        
        # Current working directory
        cwd = os.getcwd()
        self.print_check(f"Working directory", "PASS", cwd)
        
        # Check if port 8080 is available
        try:
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex(('localhost', 8080))
            sock.close()
            
            if result == 0:
                self.print_check("Port 8080 availability", "WARN", "Port in use - server may be running")
            else:
                self.print_check("Port 8080 availability", "PASS", "Available for server")
        except Exception as e:
            self.print_check("Port 8080 availability", "WARN", f"Cannot check: {e}")
            
    def test_server_startup(self):
        """Test server startup and basic functionality"""
        self.print_header("🚀 Server Functionality Validation")
        
        try:
            # Start server process
            self.print_check("Starting server process", "PASS", "Attempting server startup...")
            
            self.server_process = subprocess.Popen(
                [sys.executable, "working_gcp_server.py"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=os.getcwd()
            )
            
            # Wait for server to start
            time.sleep(3)
            
            # Check if process is still running
            if self.server_process.poll() is None:
                self.print_check("Server process status", "PASS", "Server started successfully")
            else:
                stdout, stderr = self.server_process.communicate()
                self.print_check("Server process status", "FAIL", f"Server failed to start: {stderr.decode()}")
                return False
                
            # Test basic endpoints
            self.test_endpoints()
            
            return True
            
        except Exception as e:
            self.print_check("Server startup", "FAIL", f"Error: {e}")
            return False
        finally:
            # Clean up server process
            if self.server_process and self.server_process.poll() is None:
                self.server_process.terminate()
                self.server_process.wait()
                self.print_check("Server cleanup", "PASS", "Server process terminated")
                
    def test_endpoints(self):
        """Test key API endpoints"""
        base_url = "http://localhost:8080"
        
        # Test endpoints
        endpoints = [
            ("/", "Dashboard"),
            ("/api/health", "Health check"),
            ("/api/metrics", "System metrics"),  
            ("/docs", "API documentation"),
            ("/openapi.json", "OpenAPI specification")
        ]
        
        for endpoint, description in endpoints:
            try:
                response = requests.get(f"{base_url}{endpoint}", timeout=5)
                if response.status_code == 200:
                    self.print_check(f"GET {endpoint}", "PASS", f"{description} - {response.status_code}")
                else:
                    self.print_check(f"GET {endpoint}", "WARN", f"{description} - HTTP {response.status_code}")
            except requests.exceptions.RequestException as e:
                self.print_check(f"GET {endpoint}", "FAIL", f"{description} - {str(e)}")
                
        # Test POST endpoint
        try:
            decision_data = {
                "agent_id": "validation_test",
                "action": "read",
                "resource": "test_file.txt",
                "context": {"validation": True}
            }
            
            response = requests.post(f"{base_url}/decide", json=decision_data, timeout=5)
            if response.status_code == 200:
                result = response.json()
                decision = result.get('decision', 'UNKNOWN')
                self.print_check("POST /decide", "PASS", f"Decision API - {decision}")
            else:
                self.print_check("POST /decide", "WARN", f"Decision API - HTTP {response.status_code}")
        except Exception as e:
            self.print_check("POST /decide", "FAIL", f"Decision API - {str(e)}")
            
    def check_git_setup(self):
        """Check Git configuration"""
        self.print_header("🔄 Git Configuration Validation")
        
        try:
            # Check if git is available
            result = subprocess.run(['git', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                version = result.stdout.strip()
                self.print_check("Git installation", "PASS", version)
            else:
                self.print_check("Git installation", "WARN", "Git not found")
                return
                
            # Check if we're in a git repository
            result = subprocess.run(['git', 'rev-parse', '--git-dir'], capture_output=True, text=True)
            if result.returncode == 0:
                self.print_check("Git repository", "PASS", "Inside Git repository")
                
                # Check remote origin
                result = subprocess.run(['git', 'remote', 'get-url', 'origin'], capture_output=True, text=True)
                if result.returncode == 0:
                    remote = result.stdout.strip()
                    self.print_check("Git remote origin", "PASS", remote)
                else:
                    self.print_check("Git remote origin", "WARN", "No remote origin configured")
                    
            else:
                self.print_check("Git repository", "WARN", "Not in a Git repository")
                
        except FileNotFoundError:
            self.print_check("Git installation", "WARN", "Git not found in PATH")
            
    def generate_setup_report(self):
        """Generate a comprehensive setup report"""
        self.print_header("📋 Setup Validation Summary")
        
        total_checks = self.checks_passed + self.checks_failed + self.warnings
        pass_rate = (self.checks_passed / total_checks * 100) if total_checks > 0 else 0
        
        print(f"\n{Colors.BOLD}VALIDATION RESULTS:{Colors.END}")
        print(f"  {Colors.GREEN}✅ Passed: {self.checks_passed}{Colors.END}")
        print(f"  {Colors.RED}❌ Failed: {self.checks_failed}{Colors.END}")
        print(f"  {Colors.YELLOW}⚠️  Warnings: {self.warnings}{Colors.END}")
        print(f"  📊 Pass Rate: {pass_rate:.1f}%")
        
        # Overall status
        if self.checks_failed == 0:
            if self.warnings == 0:
                status = f"{Colors.GREEN}🎉 EXCELLENT{Colors.END}"
                message = "Your SAG-OS development environment is perfectly configured!"
            else:
                status = f"{Colors.YELLOW}✅ GOOD{Colors.END}"
                message = "Your environment is ready with minor recommendations."
        else:
            status = f"{Colors.RED}⚠️  NEEDS ATTENTION{Colors.END}"
            message = "Please address the failed checks before proceeding."
            
        print(f"\n{Colors.BOLD}OVERALL STATUS: {status}{Colors.END}")
        print(f"{message}")
        
        # Recommendations
        if self.warnings > 0 or self.checks_failed > 0:
            print(f"\n{Colors.BOLD}RECOMMENDATIONS:{Colors.END}")
            if self.checks_failed > 0:
                print("• Address all failed checks before running SAG-OS")
            if self.warnings > 0:
                print("• Consider addressing warnings for optimal experience")
            print("• Run this validation script again after making changes")
            print("• Check README.md for detailed setup instructions")
            
        # Next steps
        print(f"\n{Colors.BOLD}NEXT STEPS:{Colors.END}")
        print("1. Start the server: python working_gcp_server.py")
        print("2. Open dashboard: http://localhost:8080")
        print("3. View API docs: http://localhost:8080/docs")
        print("4. Run tests: python integration_test_suite.py")
        
        return self.checks_failed == 0
        
    def run_full_validation(self):
        """Run complete validation suite"""
        print(f"{Colors.BOLD}{Colors.CYAN}")
        print("🛡️  SAG-OS Developer Setup Validation")
        print("   Ensuring your development environment is ready")
        print(f"{Colors.END}")
        
        # Run all validation checks
        self.check_python_version()
        self.check_required_files()
        self.check_python_dependencies()
        self.check_system_resources()
        self.check_git_setup()
        
        # Test server functionality (if basic checks pass)
        if self.checks_failed == 0:
            try:
                self.test_server_startup()
            except Exception as e:
                self.print_check("Server testing", "FAIL", f"Error during server tests: {e}")
        else:
            self.print_check("Server testing", "SKIP", "Skipped due to failed prerequisite checks")
            
        # Generate final report
        success = self.generate_setup_report()
        
        return success

def main():
    """Main validation function"""
    validator = SAGOSValidator()
    success = validator.run_full_validation()
    
    # Exit with proper code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()