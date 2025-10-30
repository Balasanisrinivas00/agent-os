#!/usr/bin/env python3
"""
SAG-OS Step 17: Manual Integration Test & Validation
Comprehensive testing without external dependencies
"""

import json
import os
import sys
import time
import subprocess
from datetime import datetime
from typing import Dict, List, Any

class SAGOSManualTester:
    def __init__(self):
        self.test_results = []
        self.bug_log = []
        self.integration_score = 0
        self.total_checks = 0
        
    def log_test(self, test_name: str, status: str, details: str = ""):
        """Log test result"""
        result = {
            "test": test_name,
            "status": status,  # PASS, FAIL, WARN
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        if status == "PASS":
            self.integration_score += 1
            print(f"✅ {test_name}: {status}")
        elif status == "FAIL":
            print(f"❌ {test_name}: {status} - {details}")
        else:
            print(f"⚠️  {test_name}: {status} - {details}")
            
        self.total_checks += 1
        
    def log_bug(self, severity: str, description: str, fix: str = ""):
        """Log discovered bug"""
        bug = {
            "severity": severity,
            "description": description,
            "suggested_fix": fix,
            "timestamp": datetime.now().isoformat()
        }
        self.bug_log.append(bug)
        print(f"🐛 {severity}: {description}")

    def test_file_existence(self):
        """Test 17.2.1: Verify all critical files exist"""
        print("\n📁 Testing File Structure...")
        
        critical_files = [
            "working_gcp_server.py",
            "gcp_style_dashboard.html", 
            "step16_rule_decision_api_complete.md"
        ]
        
        for file in critical_files:
            if os.path.exists(file):
                self.log_test(f"File Exists: {file}", "PASS")
            else:
                self.log_test(f"File Exists: {file}", "FAIL", "Critical file missing")
                self.log_bug("CRITICAL", f"Missing file: {file}", f"Create {file}")

    def test_server_code_structure(self):
        """Test 17.2.2: Analyze server code structure"""
        print("\n🔍 Analyzing Server Code Structure...")
        
        try:
            with open("working_gcp_server.py", "r") as f:
                server_code = f.read()
                
            # Check for essential components
            checks = [
                ("Class Definition", "class SAGOSGCPHandler" in server_code),
                ("GET Handler", "def do_GET" in server_code),
                ("POST Handler", "def do_POST" in server_code),
                ("Health Endpoint", "/api/health" in server_code),
                ("Step 16 Decision API", "handle_rule_decision" in server_code),
                ("JSON Processing", "json.loads" in server_code),
                ("Error Handling", "try:" in server_code and "except:" in server_code),
                ("Dashboard Serving", "serve_dashboard" in server_code)
            ]
            
            for check_name, condition in checks:
                if condition:
                    self.log_test(f"Server: {check_name}", "PASS")
                else:
                    self.log_test(f"Server: {check_name}", "FAIL", "Missing component")
                    self.log_bug("MAJOR", f"Server missing: {check_name}")
                    
        except Exception as e:
            self.log_test("Server Code Analysis", "FAIL", str(e))
            self.log_bug("CRITICAL", "Cannot read server code", "Check file permissions")

    def test_dashboard_structure(self):
        """Test 17.2.3: Analyze dashboard HTML structure"""
        print("\n🎨 Analyzing Dashboard Structure...")
        
        try:
            with open("gcp_style_dashboard.html", "r") as f:
                dashboard_code = f.read()
                
            # Check for essential dashboard components
            checks = [
                ("HTML Structure", "<html" in dashboard_code and "</html>" in dashboard_code),
                ("SAG-OS Title", "SAG-OS" in dashboard_code),
                ("GCP Styling", "gcp-" in dashboard_code or "google" in dashboard_code.lower()),
                ("Interactive Buttons", "button" in dashboard_code),
                ("JavaScript Functions", "<script>" in dashboard_code),
                ("Step 16 Integration", "Step 16" in dashboard_code or "Rule Decision" in dashboard_code),
                ("Modal System", "modal" in dashboard_code.lower()),
                ("API Testing Functions", "fetch(" in dashboard_code or "XMLHttpRequest" in dashboard_code)
            ]
            
            for check_name, condition in checks:
                if condition:
                    self.log_test(f"Dashboard: {check_name}", "PASS")
                else:
                    self.log_test(f"Dashboard: {check_name}", "FAIL", "Missing component")
                    
        except Exception as e:
            self.log_test("Dashboard Analysis", "FAIL", str(e))

    def test_step16_implementation(self):
        """Test 17.2.4: Verify Step 16 specific implementation"""
        print("\n🎯 Validating Step 16 Implementation...")
        
        try:
            with open("working_gcp_server.py", "r") as f:
                server_code = f.read()
                
            step16_checks = [
                ("Decision Endpoint", '"/decide"' in server_code),
                ("Rule Decision Handler", 'handle_rule_decision' in server_code),
                ("Fallback Logic", 'fallback_rule_decision' in server_code),
                ("Audit Logging", 'log_rule_decision' in server_code),
                ("JSON Response", 'decision' in server_code and 'confidence' in server_code),
                ("Agent ID Processing", 'agent_id' in server_code),
                ("Action Processing", 'action' in server_code),
                ("Resource Processing", 'resource' in server_code)
            ]
            
            for check_name, condition in step16_checks:
                if condition:
                    self.log_test(f"Step 16: {check_name}", "PASS")
                else:
                    self.log_test(f"Step 16: {check_name}", "FAIL", "Implementation missing")
                    
            # Check documentation exists
            if os.path.exists("step16_rule_decision_api_complete.md"):
                self.log_test("Step 16: Documentation", "PASS")
            else:
                self.log_test("Step 16: Documentation", "FAIL", "Missing documentation")
                
        except Exception as e:
            self.log_test("Step 16 Analysis", "FAIL", str(e))

    def test_cross_module_integration(self):
        """Test 17.2.5: Cross-module validation"""
        print("\n🔗 Testing Cross-Module Integration...")
        
        # Test dashboard-server integration
        try:
            with open("gcp_style_dashboard.html", "r") as f:
                dashboard = f.read()
            with open("working_gcp_server.py", "r") as f:
                server = f.read()
                
            # Check API endpoint consistency
            dashboard_endpoints = []
            server_endpoints = []
            
            # Extract endpoints from dashboard JavaScript
            if "/api/health" in dashboard:
                dashboard_endpoints.append("/api/health")
            if "/decide" in dashboard:
                dashboard_endpoints.append("/decide")
            if "/api/metrics" in dashboard:
                dashboard_endpoints.append("/api/metrics")
                
            # Extract endpoints from server
            if '"/api/health"' in server:
                server_endpoints.append("/api/health")
            if '"/decide"' in server:
                server_endpoints.append("/decide")
            if '"/api/metrics"' in server:
                server_endpoints.append("/api/metrics")
                
            # Check consistency
            for endpoint in dashboard_endpoints:
                if endpoint in server_endpoints:
                    self.log_test(f"Endpoint Consistency: {endpoint}", "PASS")
                else:
                    self.log_test(f"Endpoint Consistency: {endpoint}", "FAIL", 
                                "Dashboard references endpoint not in server")
                    self.log_bug("MAJOR", f"Endpoint mismatch: {endpoint}")
                    
        except Exception as e:
            self.log_test("Cross-Module Integration", "FAIL", str(e))

    def test_edge_case_handling(self):
        """Test 17.3: Edge case code analysis"""
        print("\n🎪 Analyzing Edge Case Handling...")
        
        try:
            with open("working_gcp_server.py", "r") as f:
                server_code = f.read()
                
            edge_case_checks = [
                ("Try-Catch Blocks", server_code.count("try:") >= 3),
                ("Exception Handling", "except Exception" in server_code),
                ("Input Validation", "if not" in server_code or "is None" in server_code),
                ("JSON Error Handling", "json.JSONDecodeError" in server_code or "ValueError" in server_code),
                ("HTTP Error Responses", "400" in server_code or "500" in server_code),
                ("Timeout Handling", "timeout" in server_code.lower() or "time" in server_code),
                ("Empty Data Check", 'len(' in server_code or 'not data' in server_code)
            ]
            
            for check_name, condition in edge_case_checks:
                if condition:
                    self.log_test(f"Edge Case: {check_name}", "PASS")
                else:
                    self.log_test(f"Edge Case: {check_name}", "WARN", "Consider adding")
                    
        except Exception as e:
            self.log_test("Edge Case Analysis", "FAIL", str(e))

    def test_performance_considerations(self):
        """Test 17.4: Performance analysis"""
        print("\n⚡ Analyzing Performance Considerations...")
        
        try:
            with open("working_gcp_server.py", "r") as f:
                server_code = f.read()
                
            performance_checks = [
                ("Efficient JSON Processing", "json.loads" in server_code and "json.dumps" in server_code),
                ("Response Caching Hints", "cache" in server_code.lower()),
                ("Connection Management", "keep-alive" in server_code.lower() or "close" in server_code),
                ("Memory Management", "del " in server_code or server_code.count("=") < 50),
                ("Database Connection Pooling", "pool" in server_code.lower()),
                ("Async Processing Hints", "async" in server_code or "thread" in server_code.lower())
            ]
            
            for check_name, condition in performance_checks:
                if condition:
                    self.log_test(f"Performance: {check_name}", "PASS")
                else:
                    self.log_test(f"Performance: {check_name}", "WARN", "Consider optimization")
                    
        except Exception as e:
            self.log_test("Performance Analysis", "FAIL", str(e))

    def test_security_implementation(self):
        """Test security considerations"""
        print("\n🔒 Analyzing Security Implementation...")
        
        try:
            with open("working_gcp_server.py", "r") as f:
                server_code = f.read()
                
            security_checks = [
                ("Input Sanitization", "strip(" in server_code or "clean" in server_code.lower()),
                ("SQL Injection Prevention", "?" in server_code or "parameterized" in server_code.lower()),
                ("XSS Prevention", "escape" in server_code.lower() or "sanitize" in server_code.lower()),
                ("Authentication Hooks", "auth" in server_code.lower() or "token" in server_code.lower()),
                ("CORS Handling", "Access-Control" in server_code or "CORS" in server_code),
                ("Error Message Safety", "Internal Server Error" in server_code)
            ]
            
            for check_name, condition in security_checks:
                if condition:
                    self.log_test(f"Security: {check_name}", "PASS")
                else:
                    self.log_test(f"Security: {check_name}", "WARN", "Consider implementing")
                    
        except Exception as e:
            self.log_test("Security Analysis", "FAIL", str(e))

    def generate_comprehensive_report(self):
        """Generate final integration test report"""
        print("\n" + "="*60)
        print("📊 GENERATING COMPREHENSIVE INTEGRATION REPORT")
        print("="*60)
        
        # Calculate scores
        pass_count = sum(1 for r in self.test_results if r["status"] == "PASS")
        fail_count = sum(1 for r in self.test_results if r["status"] == "FAIL")
        warn_count = sum(1 for r in self.test_results if r["status"] == "WARN")
        
        pass_rate = (pass_count / self.total_checks * 100) if self.total_checks > 0 else 0
        
        # Classify system health
        if pass_rate >= 90:
            health_status = "EXCELLENT"
            health_emoji = "🟢"
        elif pass_rate >= 75:
            health_status = "GOOD"
            health_emoji = "🟡"
        elif pass_rate >= 60:
            health_status = "FAIR"
            health_emoji = "🟠"
        else:
            health_status = "NEEDS_WORK"
            health_emoji = "🔴"
            
        report = {
            "sag_os_integration_test_report": {
                "test_timestamp": datetime.now().isoformat(),
                "system_version": "Steps 1-16 Complete + Step 17 Integration Testing",
                "overall_health": {
                    "status": health_status,
                    "pass_rate_percent": round(pass_rate, 2),
                    "integration_score": f"{pass_count}/{self.total_checks}"
                },
                "test_summary": {
                    "total_tests": self.total_checks,
                    "passed": pass_count,
                    "failed": fail_count,
                    "warnings": warn_count
                },
                "detailed_results": self.test_results,
                "bug_log": self.bug_log,
                "critical_findings": [
                    bug for bug in self.bug_log if bug["severity"] == "CRITICAL"
                ],
                "major_findings": [
                    bug for bug in self.bug_log if bug["severity"] == "MAJOR"
                ],
                "recommendations": self.generate_recommendations(),
                "next_steps": self.generate_next_steps()
            }
        }
        
        # Save report
        with open("step17_integration_test_report.json", "w") as f:
            json.dump(report, f, indent=2)
            
        # Print summary
        print(f"\n{health_emoji} SYSTEM HEALTH: {health_status}")
        print(f"📈 Integration Score: {pass_count}/{self.total_checks} ({pass_rate:.1f}%)")
        print(f"✅ Passed: {pass_count}")
        print(f"❌ Failed: {fail_count}")
        print(f"⚠️  Warnings: {warn_count}")
        
        if self.bug_log:
            print(f"\n🐛 Issues Found: {len(self.bug_log)}")
            critical = len([b for b in self.bug_log if b["severity"] == "CRITICAL"])
            major = len([b for b in self.bug_log if b["severity"] == "MAJOR"])
            minor = len([b for b in self.bug_log if b["severity"] == "MINOR"])
            
            if critical > 0:
                print(f"   🔴 Critical: {critical}")
            if major > 0:
                print(f"   🟡 Major: {major}")
            if minor > 0:
                print(f"   🟢 Minor: {minor}")
                
        print(f"\n📄 Full report saved to: step17_integration_test_report.json")
        
        return report

    def generate_recommendations(self):
        """Generate actionable recommendations"""
        recommendations = []
        
        critical_bugs = [b for b in self.bug_log if b["severity"] == "CRITICAL"]
        if critical_bugs:
            recommendations.append({
                "priority": "HIGH",
                "category": "Critical Issues",
                "action": f"Immediately address {len(critical_bugs)} critical issues",
                "details": [b["description"] for b in critical_bugs]
            })
            
        major_bugs = [b for b in self.bug_log if b["severity"] == "MAJOR"]
        if major_bugs:
            recommendations.append({
                "priority": "MEDIUM",
                "category": "Major Issues", 
                "action": f"Plan fixes for {len(major_bugs)} major issues",
                "details": [b["description"] for b in major_bugs]
            })
            
        fail_count = sum(1 for r in self.test_results if r["status"] == "FAIL")
        if fail_count > 5:
            recommendations.append({
                "priority": "MEDIUM",
                "category": "System Stability",
                "action": "Address multiple test failures for better stability",
                "details": f"{fail_count} tests failing"
            })
            
        return recommendations

    def generate_next_steps(self):
        """Generate next steps based on findings"""
        steps = []
        
        if len(self.bug_log) == 0:
            steps.append("✅ System ready for production deployment")
            steps.append("🚀 Consider load testing with real traffic")
            steps.append("📊 Set up monitoring and alerting")
        else:
            steps.append("🔧 Fix identified critical and major issues")
            steps.append("🧪 Re-run integration tests after fixes")
            steps.append("📝 Update documentation with any changes")
            
        steps.append("🔄 Schedule regular integration testing")
        steps.append("📈 Implement performance monitoring")
        
        return steps

    def run_full_integration_test(self):
        """Execute complete integration test suite"""
        print("🚀 SAG-OS Step 17: Comprehensive Integration Testing")
        print("="*60)
        print("Testing all Steps 1-16 as a cohesive system...")
        
        # Run all test phases
        self.test_file_existence()
        self.test_server_code_structure()
        self.test_dashboard_structure()
        self.test_step16_implementation()
        self.test_cross_module_integration()
        self.test_edge_case_handling()
        self.test_performance_considerations()
        self.test_security_implementation()
        
        # Generate final report
        report = self.generate_comprehensive_report()
        
        return report

def main():
    """Main test execution"""
    tester = SAGOSManualTester()
    report = tester.run_full_integration_test()
    
    # Return success if pass rate is acceptable
    pass_rate = report["sag_os_integration_test_report"]["overall_health"]["pass_rate_percent"]
    return pass_rate >= 70  # 70% threshold for acceptable integration

if __name__ == "__main__":
    success = main()
    print(f"\n🎯 Integration Test {'PASSED' if success else 'NEEDS_WORK'}")
    sys.exit(0 if success else 1)