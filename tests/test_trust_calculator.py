import unittest

from source.trust_calculator import evaluate_device
from source.simulation import load_simulated_devices

class TestTrustCalculator(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		cls.devices = load_simulated_devices()
	
	def get_device(self, device_id):
		for device in self.devices:
			if device["id"] == device_id:
				return device
		
		self.fail(f"Could not find simulated device with ID {device_id}")
	
	def test_all_profiles_return_valid_results(self):
		for device in self.devices:
			with self.subTest(device=device["id"]):
				result = evaluate_device(device)
				
				self.assertIn("score", result)
				self.assertIn("confidence", result)
				self.assertIn("status", result)
				self.assertIn("reasons", result)
				self.assertIn("observations", result)

				self.assertGreaterEqual(result["score"], 0)
				self.assertLessEqual(result["score"], 100)

				self.assertGreaterEqual(result["confidence"], 0)
				self.assertLessEqual(result["confidence"], 100)
			
	def test_conflicting_device_is_flagged(self):
		device = self.get_device(4)
		result = evaluate_device(device)
		
		self.assertEqual(result["status"], "UNCERTAIN")
		self.assertEqual(result["score"], 75)
		self.assertTrue(result["reasons"])
	
	def test_missing_information_returns_insufficient_data(self):
		device = self.get_device(5)
		result = evaluate_device(device)

		self.assertEqual(result["status"], "INSUFFICIENT DATA")
		self.assertLess(result["confidence"], 40)
		
	def test_low_os_accuracy_is_observed(self):
		device = self.get_device(6)
		result = evaluate_device(device)

		self.assertTrue(
			any("low accuracy" in observation.lower()
				for observation in result["observations"])
			)
			
	def test_randomized_mac_is_only_an_observation(self):
		device = self.get_device(1)
		result = evaluate_device(device)

		self.assertTrue(
			any("randomized" in observation.lower()
				for observation in result["observations"])
			)

		self.assertEqual(result["score"], 100)
			
if __name__ == "__main__":
	unittest.main()
