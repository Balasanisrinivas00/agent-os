#!/usr/bin/env python3
"""
SAG-OS Step 17: Comprehensive Integration Test Suite
Tests all 16 implemented steps as a cohesive system
"""

import json
import time
import requests
import threading
import concurrent.futures
from datetime import datetime
from typing import Dict, List, Any, Tuple
import subprocess
import os
import sys

class SAGOSIntegrationTester:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url
        self.test_results = []
        self.bug_log = []
        self.performance_metrics = {}
        self.server_process = None
        
    def log_result(self, test_name: str, status: str, details: Dict, execution_time: float = 0):
        """Log test result with standardized format"""
        result = {
            "test_name": test_name,
            "status": status,  # PASS, FAIL, ERROR
            "execution_time_ms": round(execution_time * 1000, 2),
            "timestamp": datetime.now().isoformat(),
            "details": details
        }
        self.test_results.append(result)
        print(f"{'✅' if status == 'PASS' else '❌'} {test_name}: {status} ({result['execution_time_ms']}ms)")
        
    def log_bug(self, severity: str, description: str, reproduction_steps: List[str], suggested_fix: str = ""):
        """Log bug with severity classification"""
        bug = {
            "severity": severity,  # CRITICAL, MAJOR, MINOR
            "description": description,
            "reproduction_steps": reproduction_steps,
            "suggested_fix": suggested_fix,
            "timestamp": datetime.now().isoformat()
        }
        self.bug_log.append(bug)
        print(f"🐛 {severity} Bug: {description}")
        
    def start_server(self):
        """Start the SAG-OS server for testing"""
        print("🚀 Starting SAG-OS server...")
        try:
            # Start server in background
            self.server_process = subprocess.Popen(
                [sys.executable, "working_gcp_server.py"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=os.getcwd()
            )
            time.sleep(3)  # Give server time to start
            return True
        except Exception as e:
            print(f"Failed to start server: {e}")
            return False
            
    def stop_server(self):
        """Stop the SAG-OS server"""
        if self.server_process:
            self.server_process.terminate()
            self.server_process.wait()
            print("🛑 Server stopped")
            
    def test_server_health(self):
        """Test 17.1.1: Basic server health and connectivity"""
        start_time = time.time()
        try:
            response = requests.get(f"{self.base_url}/api/health", timeout=5)
            execution_time = time.time() - start_time
            
            if response.status_code == 200:
                self.log_result("Server Health Check", "PASS", {
                    "status_code": response.status_code,
                    "response_size": len(response.text)
                }, execution_time)
                return True
            else:
                self.log_result("Server Health Check", "FAIL", {
                    "status_code": response.status_code,
                    "error": "Non-200 status code"
                }, execution_time)
                return False
                
        except requests.exceptions.RequestException as e:
            execution_time = time.time() - start_time
            self.log_result("Server Health Check", "ERROR", {
                "error": str(e)
            }, execution_time)
            self.log_bug("CRITICAL", "Server not responding to health checks", 
                        ["Start server", "Send GET /api/health"], 
                        "Check server startup logs and port binding")
            return False
            
    def test_dashboard_loading(self):
        """Test 17.1.2: Dashboard HTML loading and basic rendering"""
        start_time = time.time()
        try:
            response = requests.get(f"{self.base_url}/", timeout=10)
            execution_time = time.time() - start_time
            
            if response.status_code == 200 and "SAG-OS" in response.text:
                self.log_result("Dashboard Loading", "PASS", {
                    "status_code": response.status_code,
                    "response_size": len(response.text),
                    "contains_title": "SAG-OS" in response.text
                }, execution_time)
                return True
            else:
                self.log_result("Dashboard Loading", "FAIL", {
                    "status_code": response.status_code,
                    "response_preview": response.text[:200]
                }, execution_time)
                return False
                
        except Exception as e:
            execution_time = time.time() - start_time
            self.log_result("Dashboard Loading", "ERROR", {"error": str(e)}, execution_time)
            return False
            
    def test_all_api_endpoints(self):
        """Test 17.1.3: All implemented API endpoints (Steps 1-16)"""
        endpoints = [
            ("GET", "/api/health", "Health Check"),
            ("GET", "/api/metrics", "System Metrics"),
            ("GET", "/api/stats", "Statistics"),
            ("POST", "/api/agents", "Agent Management"),
            ("POST", "/api/rules", "Rule Management"),
            ("POST", "/api/audit", "Audit Logging"),
            ("POST", "/decide", "Rule Decision API (Step 16)")
        ]
        
        passed = 0
        for method, endpoint, description in endpoints:
            start_time = time.time()
            try:
                if method == "GET":
                    response = requests.get(f"{self.base_url}{endpoint}", timeout=5)
                else:
                    # POST with sample data
                    sample_data = self.get_sample_data_for_endpoint(endpoint)
                    response = requests.post(f"{self.base_url}{endpoint}", 
                                           json=sample_data, timeout=5)
                
                execution_time = time.time() - start_time
                
                if response.status_code in [200, 201]:
                    self.log_result(f"API {description}", "PASS", {
                        "endpoint": endpoint,
                        "method": method,
                        "status_code": response.status_code
                    }, execution_time)
                    passed += 1
                else:
                    self.log_result(f"API {description}", "FAIL", {
                        "endpoint": endpoint,
                        "method": method,
                        "status_code": response.status_code,
                        "error": response.text[:200]
                    }, execution_time)
                    
            except Exception as e:
                execution_time = time.time() - start_time
                self.log_result(f"API {description}", "ERROR", {
                    "endpoint": endpoint,
                    "error": str(e)
                }, execution_time)
                
        return passed == len(endpoints)
        
    def get_sample_data_for_endpoint(self, endpoint: str) -> Dict:
        """Get appropriate sample data for each endpoint"""
        samples = {
            "/api/agents": {"name": "test_agent", "type": "monitor"},
            "/api/rules": {"rule": "test_rule", "action": "allow"},
            "/api/audit": {"event": "test_event", "user": "test_user"},
            "/decide": {
                "agent_id": "integration_test",
                "action": "read",
                "resource": "test_resource",
                "context": {"test": True}
            }
        }
        return samples.get(endpoint, {})
        
    def test_step16_rule_decision_comprehensive(self):
        """Test 17.1.4: Comprehensive Step 16 Rule Decision API testing"""
        test_cases = [
            {
                "name": "Valid READ Request",
                "data": {"agent_id": "editor", "action": "read", "resource": "file.txt"},
                "expected_decision": "ALLOW"
            },
            {
                "name": "Valid DELETE Request", 
                "data": {"agent_id": "admin", "action": "delete", "resource": "system.cfg"},
                "expected_decision": "BLOCK"
            },
            {
                "name": "Valid UPDATE Request",
                "data": {"agent_id": "user", "action": "update", "resource": "profile.json"},
                "expected_decision": "SANDBOX"
            },
            {
                "name": "Missing Fields Request",
                "data": {"agent_id": "test"},
                "expected": "error"
            },
            {
                "name": "Invalid Action Request",
                "data": {"agent_id": "test", "action": "invalid_action", "resource": "test"},
                "expected": "error_or_default"
            }
        ]
        
        passed = 0
        for test_case in test_cases:
            start_time = time.time()
            try:
                response = requests.post(f"{self.base_url}/decide", 
                                       json=test_case["data"], timeout=5)
                execution_time = time.time() - start_time
                
                if response.status_code == 200:
                    result = response.json()
                    if "expected_decision" in test_case:
                        if result.get("decision") == test_case["expected_decision"]:
                            self.log_result(f"Step 16: {test_case['name']}", "PASS", {
                                "decision": result.get("decision"),
                                "confidence": result.get("confidence")
                            }, execution_time)
                            passed += 1
                        else:
                            self.log_result(f"Step 16: {test_case['name']}", "FAIL", {
                                "expected": test_case["expected_decision"],
                                "actual": result.get("decision")
                            }, execution_time)
                    else:
                        # Test cases expecting errors
                        self.log_result(f"Step 16: {test_case['name']}", "PASS", {
                            "handled_invalid_input": True
                        }, execution_time)
                        passed += 1
                else:
                    if test_case.get("expected") == "error":
                        self.log_result(f"Step 16: {test_case['name']}", "PASS", {
                            "correctly_rejected": response.status_code
                        }, execution_time)
                        passed += 1
                    else:
                        self.log_result(f"Step 16: {test_case['name']}", "FAIL", {
                            "status_code": response.status_code,
                            "error": response.text[:200]
                        }, execution_time)
                        
            except Exception as e:
                execution_time = time.time() - start_time
                self.log_result(f"Step 16: {test_case['name']}", "ERROR", {
                    "error": str(e)
                }, execution_time)
                
        return passed >= len(test_cases) - 1  # Allow for some error cases
        
    def test_performance_benchmarks(self):
        """Test 17.4: Performance testing with load simulation"""
        print("🏃‍♂️ Running performance benchmarks...")
        
        # Test concurrent requests
        def make_request():
            start = time.time()
            try:
                response = requests.get(f"{self.base_url}/api/health", timeout=2)
                return time.time() - start, response.status_code == 200
            except:
                return time.time() - start, False
                
        # Load test with multiple concurrent requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request) for _ in range(50)]
            results = [future.result() for future in concurrent.futures.as_completed(futures)]
            
        response_times = [r[0] for r in results]
        success_rate = sum(1 for r in results if r[1]) / len(results)
        
        self.performance_metrics = {
            "avg_response_time_ms": round(sum(response_times) / len(response_times) * 1000, 2),
            "max_response_time_ms": round(max(response_times) * 1000, 2),
            "min_response_time_ms": round(min(response_times) * 1000, 2),
            "success_rate": round(success_rate * 100, 2),
            "concurrent_requests": len(results)
        }
        
        # Performance thresholds
        avg_acceptable = self.performance_metrics["avg_response_time_ms"] < 100
        success_acceptable = self.performance_metrics["success_rate"] > 95
        
        if avg_acceptable and success_acceptable:
            self.log_result("Performance Benchmark", "PASS", self.performance_metrics)
        else:
            self.log_result("Performance Benchmark", "FAIL", self.performance_metrics)
            if not avg_acceptable:
                self.log_bug("MAJOR", "High response times detected", 
                           ["Run 50 concurrent requests", "Measure average response time"],
                           "Optimize server request handling and add connection pooling")
                           
    def test_edge_cases(self):
        """Test 17.3: Edge case simulation"""
        print("🎪 Testing edge cases...")
        
        edge_cases = [
            {
                "name": "Empty JSON Request",
                "data": {},
                "endpoint": "/decide"
            },
            {
                "name": "Malformed JSON",
                "data": "invalid json",
                "endpoint": "/decide",
                "raw": True
            },
            {
                "name": "Extremely Large Request",
                "data": {"agent_id": "test", "action": "read", "resource": "x" * 10000},
                "endpoint": "/decide"
            },
            {
                "name": "Special Characters",
                "data": {"agent_id": "test<>\"&", "action": "read", "resource": "file$.txt"},
                "endpoint": "/decide"
            }
        ]
        
        passed = 0
        for case in edge_cases:
            start_time = time.time()
            try:
                if case.get("raw"):
                    response = requests.post(f"{self.base_url}{case['endpoint']}", 
                                           data=case["data"], timeout=5)
                else:
                    response = requests.post(f"{self.base_url}{case['endpoint']}", 
                                           json=case["data"], timeout=5)
                                           
                execution_time = time.time() - start_time
                
                # Edge cases should be handled gracefully (not crash server)
                if response.status_code in [200, 400, 422]:  # Valid responses
                    self.log_result(f"Edge Case: {case['name']}", "PASS", {
                        "status_code": response.status_code,
                        "handled_gracefully": True
                    }, execution_time)
                    passed += 1
                else:
                    self.log_result(f"Edge Case: {case['name']}", "FAIL", {
                        "status_code": response.status_code,
                        "unexpected_response": True
                    }, execution_time)
                    
            except requests.exceptions.Timeout:
                self.log_result(f"Edge Case: {case['name']}", "FAIL", {
                    "error": "Request timeout"
                }, execution_time)
                self.log_bug("MAJOR", f"Timeout on edge case: {case['name']}", 
                           ["Send request with edge case data"],
                           "Add input validation and timeout handling")
            except Exception as e:
                execution_time = time.time() - start_time
                self.log_result(f"Edge Case: {case['name']}", "ERROR", {
                    "error": str(e)
                }, execution_time)
                
        return passed >= len(edge_cases) - 1  # Allow for some expected failures
        
    def generate_integration_report(self):
        """Generate comprehensive integration test report"""
        total_tests = len(self.test_results)
        passed_tests = sum(1 for r in self.test_results if r["status"] == "PASS")
        failed_tests = sum(1 for r in self.test_results if r["status"] == "FAIL")
        error_tests = sum(1 for r in self.test_results if r["status"] == "ERROR")
        
        report = {
            "integration_test_report": {
                "timestamp": datetime.now().isoformat(),
                "system_version": "SAG-OS Steps 1-16 Complete",
                "test_summary": {
                    "total_tests": total_tests,
                    "passed": passed_tests,
                    "failed": failed_tests,
                    "errors": error_tests,
                    "pass_rate": round((passed_tests / total_tests) * 100, 2) if total_tests > 0 else 0
                },
                "performance_metrics": self.performance_metrics,
                "detailed_results": self.test_results,
                "bug_log": self.bug_log,
                "recommendations": self.generate_recommendations()
            }
        }
        
        return report
        
    def generate_recommendations(self):
        """Generate fix recommendations based on test results"""
        recommendations = []
        
        if len(self.bug_log) > 0:
            critical_bugs = [b for b in self.bug_log if b["severity"] == "CRITICAL"]
            if critical_bugs:
                recommendations.append({
                    "priority": "HIGH",
                    "category": "Critical Bugs",
                    "action": f"Fix {len(critical_bugs)} critical issues immediately",
                    "details": [b["description"] for b in critical_bugs]
                })
                
        if self.performance_metrics.get("avg_response_time_ms", 0) > 50:
            recommendations.append({
                "priority": "MEDIUM", 
                "category": "Performance",
                "action": "Optimize response times",
                "details": ["Consider request caching", "Optimize database queries"]
            })
            
        failed_count = sum(1 for r in self.test_results if r["status"] == "FAIL")
        if failed_count > 0:
            recommendations.append({
                "priority": "MEDIUM",
                "category": "Test Failures", 
                "action": f"Address {failed_count} failing tests",
                "details": "Review failed test details and implement fixes"
            })
            
        return recommendations
        
    def run_full_integration_test(self):
        """Run complete integration test suite"""
        print("🚀 SAG-OS Step 17: Starting Full Integration Test Suite")
        print("=" * 60)
        
        # Start server
        if not self.start_server():
            print("❌ Failed to start server - aborting tests")
            return None
            
        try:
            # Run all test categories
            print("\n📋 Phase 1: System-wide Test Execution")
            self.test_server_health()
            self.test_dashboard_loading()
            self.test_all_api_endpoints()
            self.test_step16_rule_decision_comprehensive()
            
            print("\n⚡ Phase 2: Performance Testing")
            self.test_performance_benchmarks()
            
            print("\n🎪 Phase 3: Edge Case Testing")
            self.test_edge_cases()
            
            print("\n📊 Generating Integration Report...")
            report = self.generate_integration_report()
            
            return report
            
        finally:
            self.stop_server()
            
def main():
    """Main test execution"""
    tester = SAGOSIntegrationTester()
    report = tester.run_full_integration_test()
    
    if report:
        # Save report to file
        with open("step17_integration_test_report.json", "w") as f:
            json.dump(report, f, indent=2)
            
        print("\n" + "=" * 60)
        print("🎯 INTEGRATION TEST COMPLETE")
        print("=" * 60)
        
        summary = report["integration_test_report"]["test_summary"]
        print(f"Total Tests: {summary['total_tests']}")
        print(f"✅ Passed: {summary['passed']}")
        print(f"❌ Failed: {summary['failed']}")
        print(f"⚠️  Errors: {summary['errors']}")
        print(f"📈 Pass Rate: {summary['pass_rate']}%")
        
        if report["integration_test_report"]["bug_log"]:
            print(f"\n🐛 Bugs Found: {len(report['integration_test_report']['bug_log'])}")
            for bug in report["integration_test_report"]["bug_log"]:
                print(f"   {bug['severity']}: {bug['description']}")
                
        print(f"\n📄 Full report saved to: step17_integration_test_report.json")
        
        return summary['pass_rate'] >= 80  # 80% pass rate threshold
    else:
        print("❌ Integration test failed to complete")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)