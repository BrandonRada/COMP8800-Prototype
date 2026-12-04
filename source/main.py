import ipaddress

from scanner import scan_network
from trust_calculator import evaluate_device
from simulation import load_simulated_devices

## Creates and returns simulated devices for testing the assessment system (Now unused, using simulated.py to load a json file filled with profiles)
def create_simulated_devices():
	return[
		{
			"ip": "SIMULATED-001",
			"hostname": "iPhone15",
			"mac": "AA:BB:CC:DD:EE:FF",
			"mac_randomized": True,
			"vendor": "Apple",
			"os": "Linux",
			"os_accuracy": 96,
			"os_family": "Linux",
			"os_vendor": "Linux",
			"device_type": "general purpose",
			"open_ports": [22, 80],
			"services": [
				{
					"port": 22,
					"name": "ssh",
					"product": "OpenSSH",
					"version": "9.0",
					"extra_info": ""
				},
				{
					"port": 80,
					"name": "http",
					"product": "",
					"version": "",
					"extra_info": ""
				}
			],
			"simulated": True
		}
	]

## Ask user for a network address and validate it
def get_network():
	while True:
		network = input("Enter network to scan (example: 192.168.56.0/24): ").strip()
		
		try:
			ipaddress.ip_network(network, strict=False)
			return network
		except ValueError:
			print("Invalid network address. Please try again.")


## Evaluate devices and display their information and results
def assess_devices(devices, title):
	
	trusted = 0
	uncertain = 0
	suspicious = 0
	insufficient = 0
	
	print("\n" + "=" * 60)
	print(title)
	print("=" * 60)
	
	print("Devices Found: ", len(devices))

	for device in devices:
		#print(device)
		result = evaluate_device(device)
		
		if result["status"] == "TRUSTWORTHY":
			trusted += 1
		elif result["status"] == "UNCERTAIN":
			uncertain += 1
		elif result["status"] == "SUSPICIOUS": 
			suspicious += 1
		elif result["status"] == "INSUFFICIENT DATA":
			insufficient += 1
			
		
		
		print("\n" + "=" * 60)
		
		if device.get("simulated"):
			print("Device Type: SIMULATED TEST DEVICE")
		else:
			print("Device Type: DISCOVERED NETWORK DEVICE")
		
		print("IP: ", device["ip"])			
		print("Hostname: ", device["hostname"])
		
		print("\n--- Device Identification ---")
		print("MAC Address:", device["mac"])
		print("MAC Vendor:", device["vendor"])
		print("MAC Randomized/Potentially Randomized:", device["mac_randomized"])
		
		print("\n--- OS Fingerprinting ---")
		print("Operating System:", device["os"])
		print("OS Accuracy:", str(device["os_accuracy"]) + "%")
		print("OS Family:", device["os_family"])
		print("OS Vendor:", device["os_vendor"])
		print("Device Type:", device["device_type"])
		
		print("\n--- Network Information ---")
		print("Open Ports:", device["open_ports"])
		
		if device["services"]:
			print("Services:")
			for service in device["services"]:
				print(
					f"  {service['port']}: "
					f"{service['name']} "
					f"{service['product']} "
					f"{service['version']}"
				)
		else:
			print("Services: None identified")
			
		
		print("\n--- Trust Assessment ---")
		print("Trust Score:", result["score"], "/ 100")
		print("Confidence Score:", result["confidence"], "/ 100")
		print("Status:", result["status"])
		
		if result["reasons"]:
			print("\nSuspicious Indicators:")
			for reason in result["reasons"]:
				print("-", reason)
				
		if result["observations"]:
			print("\nObservations:")
			for observation in result["observations"]:
				print("-", observation)
		print()
			
	print("=" * 30)
	print("Scan Summary")
	print("=" * 30)

	print("Devices Discovered:", len(devices))
	print("Trustworthy Devices:", trusted)
	print("Uncertain Devices:", uncertain)
	print("Suspicious Devices:", suspicious)
	print("Devices With Insufficient Data:", insufficient)
	

def main():
	while True:
		print("\n" + "=" * 40)
		print("Home Network Trust Assessment Tool")
		print("=" * 40)
		
		print("1. Normal Network Scan")
		print("2. Simulated Device Testing")
		print("3. Combined Demonstration")
		print("4. Exit")
		
		choice = input("\nSelect an option: ").strip()

		if choice == "1":
			network = get_network()
			devices = scan_network(network)
			assess_devices(devices, "REAL NETWORK SCAN RESULTS")
			break
			
		elif choice == "2":
			devices = load_simulated_devices()
			assess_devices(devices, "SIMULATED DEVICE TEST RESULTS")
			break
		
		elif choice == "3":
			network = get_network()
			real_devices = scan_network(network)
			simulated_devices = create_simulated_devices()
			print("\n\nREAL NETWORK SCAN")
			
			assess_devices(real_devices, "REAL NETWORK SCAN RESULTS")
			print("\n\nSIMULATED DEVICE TESTING")

			assess_devices(simulated_devices, "SIMULATED DEVICE TEST RESULTS")
			break

		elif choice == "4":
			print("\nExiting program.")
			break

		else:
			print("\nInvalid selection. Please choose 1-4.")


if __name__ == "__main__":
	main()

