#!/usr/bin/env python3
"""
Backend API Testing for Smart Trading Platform
Tests all API endpoints with comprehensive coverage
"""

import requests
import json
import sys
from datetime import datetime
import uuid

class TradingPlatformTester:
    def __init__(self, base_url="https://6f02cae6-7d21-4f8e-b07f-0fe668673f30.preview.emergentagent.com"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
        else:
            print(f"❌ {name} - FAILED: {details}")
        
        self.test_results.append({
            "name": name,
            "success": success,
            "details": details
        })

    def test_health_check(self):
        """Test /api/health endpoint"""
        try:
            response = requests.get(f"{self.base_url}/api/health", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_status = "status" in data and data["status"] == "healthy"
                has_timestamp = "timestamp" in data
                success = has_status and has_timestamp
                details = f"Status: {response.status_code}, Data: {data}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Health Check", success, details)
            return success
            
        except Exception as e:
            self.log_test("Health Check", False, str(e))
            return False

    def test_market_data(self):
        """Test /api/market-data endpoint"""
        try:
            response = requests.get(f"{self.base_url}/api/market-data", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_market_data = "market_data" in data and isinstance(data["market_data"], list)
                has_timestamp = "timestamp" in data
                
                # Check if market data has expected structure
                if has_market_data and len(data["market_data"]) > 0:
                    sample = data["market_data"][0]
                    required_fields = ["symbol", "price", "change", "change_percent", "volume"]
                    has_required_fields = all(field in sample for field in required_fields)
                    success = has_market_data and has_timestamp and has_required_fields
                    details = f"Status: {response.status_code}, Items: {len(data['market_data'])}"
                else:
                    success = False
                    details = "No market data found"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Market Data", success, details)
            return success
            
        except Exception as e:
            self.log_test("Market Data", False, str(e))
            return False

    def test_get_recommendations(self):
        """Test GET /api/recommendations endpoint"""
        try:
            response = requests.get(f"{self.base_url}/api/recommendations", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_recommendations = "recommendations" in data and isinstance(data["recommendations"], list)
                success = has_recommendations
                details = f"Status: {response.status_code}, Count: {len(data.get('recommendations', []))}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Get Recommendations", success, details)
            return success, data.get("recommendations", []) if success else []
            
        except Exception as e:
            self.log_test("Get Recommendations", False, str(e))
            return False, []

    def test_create_recommendation(self):
        """Test POST /api/recommendations endpoint"""
        try:
            test_recommendation = {
                "platform": "binance",
                "asset_type": "forex",
                "symbol": "EURUSD",
                "direction": "buy",
                "entry_price": 1.0850,
                "target_price": 1.0900,
                "stop_loss": 1.0800,
                "confidence_level": 85.5,
                "time_frame": "1h",
                "analysis_type": "manual",
                "reasoning": "Test recommendation created by automated testing system"
            }
            
            response = requests.post(
                f"{self.base_url}/api/recommendations",
                json=test_recommendation,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_success = data.get("success", False)
                has_id = "id" in data
                success = has_success and has_id
                details = f"Status: {response.status_code}, ID: {data.get('id', 'N/A')}"
                return success, data.get('id')
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                self.log_test("Create Recommendation", success, details)
                return False, None
                
            self.log_test("Create Recommendation", success, details)
            return success, data.get('id') if success else None
            
        except Exception as e:
            self.log_test("Create Recommendation", False, str(e))
            return False, None

    def test_analytics(self):
        """Test /api/analytics endpoint"""
        try:
            response = requests.get(f"{self.base_url}/api/analytics", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                analytics = data.get("analytics", {})
                
                # Check for expected analytics fields
                expected_fields = [
                    "total_recommendations", "ai_recommendations", "manual_recommendations",
                    "success_rate", "winning_trades", "losing_trades", "best_assets"
                ]
                
                has_required_fields = all(field in analytics for field in expected_fields)
                success = has_required_fields
                details = f"Status: {response.status_code}, Total Recs: {analytics.get('total_recommendations', 0)}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Analytics", success, details)
            return success
            
        except Exception as e:
            self.log_test("Analytics", False, str(e))
            return False

    def test_get_settings(self):
        """Test GET /api/settings endpoint"""
        try:
            response = requests.get(f"{self.base_url}/api/settings", timeout=10)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                settings = data.get("settings", {})
                
                # Check for expected settings fields
                expected_fields = [
                    "selected_platform", "telegram_enabled", "language", 
                    "theme", "ai_analysis_enabled"
                ]
                
                has_required_fields = all(field in settings for field in expected_fields)
                success = has_required_fields
                details = f"Status: {response.status_code}, Language: {settings.get('language', 'N/A')}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Get Settings", success, details)
            return success, data.get("settings", {}) if success else {}
            
        except Exception as e:
            self.log_test("Get Settings", False, str(e))
            return False, {}

    def test_update_settings(self, current_settings):
        """Test PUT /api/settings endpoint"""
        try:
            # Update settings with test values
            test_settings = {
                "id": "main_settings",
                "selected_platform": "metatrader4",
                "telegram_enabled": True,
                "language": "en",
                "theme": "light",
                "ai_analysis_enabled": True
            }
            
            response = requests.put(
                f"{self.base_url}/api/settings",
                json=test_settings,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_success = data.get("success", False)
                success = has_success
                details = f"Status: {response.status_code}, Success: {has_success}"
                
                # Restore original settings
                if current_settings:
                    requests.put(
                        f"{self.base_url}/api/settings",
                        json=current_settings,
                        headers={"Content-Type": "application/json"},
                        timeout=10
                    )
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Update Settings", success, details)
            return success
            
        except Exception as e:
            self.log_test("Update Settings", False, str(e))
            return False

    def test_ai_analysis(self):
        """Test POST /api/ai-analysis endpoint"""
        try:
            response = requests.post(f"{self.base_url}/api/ai-analysis", timeout=15)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_success = data.get("success", False)
                recommendations_created = data.get("recommendations_created", 0)
                success = has_success and recommendations_created > 0
                details = f"Status: {response.status_code}, Created: {recommendations_created}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("AI Analysis", success, details)
            return success
            
        except Exception as e:
            self.log_test("AI Analysis", False, str(e))
            return False

    def test_telegram_test(self):
        """Test POST /api/telegram/test endpoint"""
        try:
            response = requests.post(f"{self.base_url}/api/telegram/test", timeout=15)
            success = response.status_code == 200
            
            if success:
                data = response.json()
                has_success = data.get("success", False)
                success = has_success
                details = f"Status: {response.status_code}, Success: {has_success}"
            else:
                details = f"Status: {response.status_code}, Response: {response.text}"
                
            self.log_test("Telegram Test", success, details)
            return success
            
        except Exception as e:
            self.log_test("Telegram Test", False, str(e))
            return False

    def run_all_tests(self):
        """Run all backend API tests"""
        print("🚀 Starting Smart Trading Platform Backend API Tests")
        print(f"🌐 Testing against: {self.base_url}")
        print("=" * 60)
        
        # Test basic endpoints
        self.test_health_check()
        self.test_market_data()
        
        # Test recommendations
        success, recommendations = self.test_get_recommendations()
        initial_count = len(recommendations)
        
        create_success, rec_id = self.test_create_recommendation()
        
        # Verify recommendation was created
        if create_success:
            success, new_recommendations = self.test_get_recommendations()
            if success and len(new_recommendations) > initial_count:
                print(f"✅ Recommendation creation verified - Count increased from {initial_count} to {len(new_recommendations)}")
            else:
                print(f"⚠️  Recommendation creation not reflected in GET request")
        
        # Test analytics
        self.test_analytics()
        
        # Test settings
        settings_success, current_settings = self.test_get_settings()
        if settings_success:
            self.test_update_settings(current_settings)
        
        # Test AI analysis
        self.test_ai_analysis()
        
        # Test Telegram
        self.test_telegram_test()
        
        # Print summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.tests_run}")
        print(f"Passed: {self.tests_passed}")
        print(f"Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run*100):.1f}%")
        
        # Print failed tests
        failed_tests = [test for test in self.test_results if not test["success"]]
        if failed_tests:
            print("\n❌ FAILED TESTS:")
            for test in failed_tests:
                print(f"  - {test['name']}: {test['details']}")
        
        return self.tests_passed == self.tests_run

def main():
    """Main test execution"""
    tester = TradingPlatformTester()
    success = tester.run_all_tests()
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())