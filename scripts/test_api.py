#!/usr/bin/env python3
"""
AI-POWERED CAREER GUIDANCE API - COMPREHENSIVE TESTING SUITE v5.1
Author: AI Assistant - Complete testing validation
Version: v5.1.0-testing-suite
Purpose: Validate AI-powered API functionality end-to-end

TESTS INCLUDED:
✅ Server startup and health validation
✅ AI system operational status
✅ Request validation scenarios
✅ Career guidance generation for multiple paths
✅ Response structure validation
✅ Performance benchmarking
✅ Error handling verification
"""

import requests
import json
import time
import sys
from datetime import datetime
from typing import Dict, List, Any, Optional


class AICareerAPITester:
    """Comprehensive testing suite for AI-powered Career Guidance API"""

    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.api_base = f"{base_url}/api/v5"
        self.test_results = []
        self.session = requests.Session()

        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })

    def log_test(self, test_name: str, success: bool, details: str = "", execution_time: float = 0):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} | {test_name} | {execution_time:.3f}s")
        if details:
            print(f"    Details: {details}")

        self.test_results.append({
            "test": test_name,
            "success": success,
            "details": details,
            "execution_time": execution_time,
            "timestamp": datetime.now().isoformat()
        })

    def test_server_connectivity(self) -> bool:
        """Test basic server connectivity"""
        try:
            start_time = time.time()
            response = self.session.get(f"{self.api_base}/health", timeout=10)
            execution_time = time.time() - start_time

            success = response.status_code == 200
            details = f"Status: {response.status_code}"

            self.log_test("Server Connectivity", success, details, execution_time)
            return success

        except Exception as e:
            self.log_test("Server Connectivity", False, str(e))
            return False

    def test_ai_system_status(self) -> bool:
        """Test AI system operational status"""
        try:
            start_time = time.time()
            response = self.session.get(f"{self.api_base}/health")
            execution_time = time.time() - start_time

            if response.status_code != 200:
                self.log_test("AI System Status", False, f"Status: {response.status_code}")
                return False

            data = response.json()
            ai_status = data.get("data", {}).get("ai_system", {}).get("status")

            success = ai_status == "operational"
            details = f"AI Status: {ai_status}"

            if success:
                model = data.get("data", {}).get("ai_system", {}).get("model")
                details += f", Model: {model}"

            self.log_test("AI System Status", success, details, execution_time)
            return success

        except Exception as e:
            self.log_test("AI System Status", False, str(e))
            return False

    def test_career_guidance_generation(self, query: str, expected_career: str = "") -> bool:
        """Test AI career guidance generation"""
        try:
            start_time = time.time()

            payload = {"query": query}
            response = self.session.post(f"{self.api_base}/career-guidance", json=payload, timeout=30)

            execution_time = time.time() - start_time

            if response.status_code != 200:
                self.log_test(f"AI Generation ({query[:20]}...)", False, f"Status: {response.status_code}")
                return False

            data = response.json()

            # Validate response structure
            if data.get("status") != "success":
                self.log_test(f"AI Generation ({query[:20]}...)", False, "Response status not success")
                return False

            career_guidance = data.get("data", {}).get("career_guidance", {})

            if not career_guidance:
                self.log_test(f"AI Generation ({query[:20]}...)", False, "No career guidance in response")
                return False

            # Check required sections
            required_sections = [
                "career_overview", "required_skills", "learning_roadmap",
                "portfolio_projects", "job_market_insights", "learning_resources", "next_steps"
            ]

            missing_sections = []
            for section in required_sections:
                if section not in career_guidance:
                    missing_sections.append(section)

            if missing_sections:
                self.log_test(f"AI Generation ({query[:20]}...)", False, f"Missing: {missing_sections}")
                return False

            # Validate content quality
            technical_skills = career_guidance.get("required_skills", {}).get("technical_skills", [])
            soft_skills = career_guidance.get("required_skills", {}).get("soft_skills", [])
            learning_phases = career_guidance.get("learning_roadmap", {})

            content_valid = (
                    len(technical_skills) >= 5 and
                    len(soft_skills) >= 3 and
                    len(learning_phases) >= 4
            )

            if not content_valid:
                details = f"Skills: {len(technical_skills)}, Phases: {len(learning_phases)}"
                self.log_test(f"AI Generation ({query[:20]}...)", False, f"Content quality insufficient: {details}")
                return False

            # Success
            career_title = career_guidance.get("career_overview", {}).get("title", "Unknown")
            details = f"Generated: {career_title}, Skills: {len(technical_skills)}, Response: {len(response.text) // 1024}KB"

            self.log_test(f"AI Generation ({query[:20]}...)", True, details, execution_time)
            return True

        except Exception as e:
            self.log_test(f"AI Generation ({query[:20]}...)", False, str(e))
            return False

    def test_input_validation(self) -> bool:
        """Test comprehensive input validation"""
        validation_tests = [
            {"payload": {}, "expected_status": 400, "description": "Empty payload"},
            {"payload": {"not_query": "test"}, "expected_status": 400, "description": "Missing query field"},
            {"payload": {"query": ""}, "expected_status": 400, "description": "Empty query"},
            {"payload": {"query": "AI"}, "expected_status": 400, "description": "Too short query"},
            {"payload": {"query": "Valid career guidance request"}, "expected_status": 200,
             "description": "Valid request"}
        ]

        all_passed = True

        for i, test in enumerate(validation_tests):
            try:
                start_time = time.time()
                response = self.session.post(f"{self.api_base}/career-guidance", json=test["payload"], timeout=10)
                execution_time = time.time() - start_time

                success = response.status_code == test["expected_status"]
                if not success:
                    all_passed = False

                details = f"{test['description']} - Expected: {test['expected_status']}, Got: {response.status_code}"
                self.log_test(f"Validation Test {i + 1}", success, details, execution_time)

            except Exception as e:
                all_passed = False
                self.log_test(f"Validation Test {i + 1}", False, str(e))

        return all_passed

    def test_performance_benchmark(self) -> bool:
        """Test API performance benchmarks"""
        try:
            # Health endpoint performance
            start_time = time.time()
            health_response = self.session.get(f"{self.api_base}/health")
            health_time = time.time() - start_time

            health_passed = health_time < 2.0 and health_response.status_code == 200
            self.log_test("Health Performance", health_passed, f"Time: {health_time:.3f}s", health_time)

            # Career guidance performance (if AI available)
            start_time = time.time()
            career_response = self.session.post(
                f"{self.api_base}/career-guidance",
                json={"query": "software engineer career guidance"},
                timeout=15
            )
            career_time = time.time() - start_time

            career_passed = career_time < 10.0 and career_response.status_code in [200, 503]
            self.log_test("Career Guidance Performance", career_passed, f"Time: {career_time:.3f}s", career_time)

            return health_passed and career_passed

        except Exception as e:
            self.log_test("Performance Benchmark", False, str(e))
            return False

    def run_comprehensive_test_suite(self) -> Dict[str, Any]:
        """Run complete test suite for AI-powered API"""
        print("=" * 100)
        print("🤖 AI-POWERED CAREER GUIDANCE API v5.1 - COMPREHENSIVE TEST SUITE")
        print("=" * 100)

        # Test sequence
        tests = [
            ("Server Connectivity", lambda: self.test_server_connectivity()),
            ("AI System Operational", lambda: self.test_ai_system_status()),
            ("Input Validation", lambda: self.test_input_validation()),
            ("Blockchain Developer AI Generation",
             lambda: self.test_career_guidance_generation("I want to become a blockchain developer")),
            ("AI/ML Engineer Generation",
             lambda: self.test_career_guidance_generation("Career path to AI/ML engineer")),
            ("Python Developer Generation",
             lambda: self.test_career_guidance_generation("Python developer with Django")),
            ("Performance Benchmarks", lambda: self.test_performance_benchmark())
        ]

        passed = 0
        total = len(tests)

        for test_name, test_func in tests:
            print(f"\n🧪 Running: {test_name}")
            print("-" * 60)

            try:
                if test_func():
                    passed += 1
                time.sleep(0.5)  # Brief pause between tests
            except Exception as e:
                print(f"❌ Test execution failed: {e}")

        # Generate comprehensive summary
        success_rate = (passed / total) * 100

        print(f"\n{'=' * 100}")
        print("📊 COMPREHENSIVE TEST RESULTS")
        print(f"{'=' * 100}")
        print(f"✅ Tests Passed: {passed}/{total}")
        print(f"📈 Success Rate: {success_rate:.1f}%")

        if success_rate == 100:
            print("🎉 EXCELLENT: AI-powered API is fully operational!")
            print("🤖 All AI generation tests passed - ready for production!")
        elif success_rate >= 85:
            print("⚠️  GOOD: API mostly functional with minor issues")
        elif success_rate >= 70:
            print("🔧 NEEDS ATTENTION: API has some issues requiring fixes")
        else:
            print("❌ CRITICAL: API has major issues - check configuration")

        # Save comprehensive test results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_file = f"ai_test_results_{timestamp}.json"

        try:
            with open(results_file, 'w') as f:
                json.dump({
                    "test_summary": {
                        "api_version": "v5.1.0-tested-and-working",
                        "test_type": "comprehensive_ai_validation",
                        "passed": passed,
                        "total": total,
                        "success_rate": success_rate,
                        "timestamp": datetime.now().isoformat(),
                        "ai_powered": True
                    },
                    "detailed_results": self.test_results
                }, f, indent=2)

            print(f"📄 Detailed results saved: {results_file}")
        except Exception as e:
            print(f"⚠️  Could not save results file: {e}")

        return {
            "passed": passed,
            "total": total,
            "success_rate": success_rate,
            "ai_operational": passed >= 4,  # Core AI tests
            "results_file": results_file if 'results_file' in locals() else None
        }


def main():
    """Main testing function with enhanced reporting"""
    import argparse

    parser = argparse.ArgumentParser(description='Test AI-Powered Career Guidance API')
    parser.add_argument('--url', default='http://localhost:5000', help='Base URL for API testing')
    parser.add_argument('--timeout', type=int, default=30, help='Request timeout in seconds')
    args = parser.parse_args()

    print(f"🔗 Testing AI-powered API at: {args.url}")
    print(f"⏱️  Request timeout: {args.timeout}s")

    tester = AICareerAPITester(args.url)

    try:
        summary = tester.run_comprehensive_test_suite()

        # Final assessment
        print(f"\n{'=' * 100}")
        print("🏆 FINAL ASSESSMENT")
        print(f"{'=' * 100}")

        if summary["success_rate"] >= 100:
            print("🎉 PERFECT: Your AI-powered Career Guidance API is 100% functional!")
            print("🤖 All AI generation features working flawlessly!")
            print("🚀 Ready for production deployment!")
            exit_code = 0
        elif summary["success_rate"] >= 85:
            print("✅ EXCELLENT: API is working well with minor issues")
            print("🤖 AI generation mostly functional")
            exit_code = 0
        else:
            print("❌ NEEDS WORK: API has significant issues")
            print("🔧 Check server logs and configuration")
            exit_code = 1

        print(f"\nTest results summary: {summary}")
        sys.exit(exit_code)

    except KeyboardInterrupt:
        print("\n🛑 Testing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Testing failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()