def evaluate_device(device):
	score = 100
	reasons = []
	observations = []
	
	hostname = str(device.get("hostname") or "Unknown").lower()
	os_name = str(device.get("os") or "Unknown").lower()
	os_family = str(device.get("os_family") or "Unknown").lower()
	
	vendor = str(device.get("vendor") or "Unknown")
	os_vendor = str(device.get("os_vendor") or "Unknown")
	
	try:
		os_accuracy = int(device.get("os_accuracy") or 0)
	except (ValueError, TypeError):
		os_accuracy = 0
	
	mac = device.get("mac") or "Unknown"
	mac_randomized = device.get("mac_randomized")
	
	open_ports = device.get("open_ports") or []
	services = device.get("services") or []
	
	# Check 1 - Device consistancy check
	# For Example an apple style hostname with linux os
	
	expected_os = None
	
	if any(k in hostname for k in ("iphone", "ipad")):
		expected_os = ("ios", "apple")
	elif any(k in hostname for k in ("macbook", "imac")):
		expected_os = ("mac", "apple")
	elif "windows" in hostname:
		expected_os = ("windows",)
	elif "linux" in hostname or "ubuntu" in hostname:
		expected_os = ("linux",)
	
	if expected_os and os_family != "unknown":
		if not any(os_type in os_family for os_type in expected_os):
			score -= 25
			reasons.append(
				f"Hostname suggests {expected_os} device, "
				f"but OS fingerprint identifies {os_family}."
			)
	
	# Check 2 - OS Fingerprint Confidence
	if os_name == "unknown":
		observations.append("Unable to identify operating system.")
		
	elif os_accuracy < 70:
		observations.append(f"OS fingerprint has relatively low accuracy ({os_accuracy}%).")
	
	elif os_accuracy >= 90:
		observations.append(f"Strong OS fingerprint match ({os_accuracy}%).")
		
	# Check 3 - MAC Address
	if mac == "Unknown":
		observations.append("Unable to identify MAC address.")
	
	if vendor == "Unknown":
		observations.append("Unable to identify device vendor.")
	
	if mac_randomized is True:
		observations.append("MAC address is locally administered; could be randomized.")
		
	# Check 4 - Vendor info
	virtual_vendor = "virtualbox" in vendor.lower() or "pcs systemtechnik" in vendor.lower()
	
	if vendor != "Unknown" and os_vendor != "Unknown" and not virtual_vendor:
		v_low, osv_low = vendor.lower(), os_vendor.lower()
		if v_low not in osv_low and osv_low not in v_low:
			observations.append(f"MAC vendor ({vendor}) differs from OS fingerprint vendor ({os_vendor}).")
	
	# Check 5 - Network info
	if open_ports:
		observations.append(f"Discovered {len(open_ports)} open TCP port(s).")
	
	if services:
		service_names = [s["name"] for s in services if isinstance(s, dict) and s.get("name")]
		
		if service_names:
			observations.append("Identified services: " + ", ".join(service_names))
			
	# Check 6 - Confidence Score
	confidence = 0
	
	# Basic device info
	if device.get("ip") and device["ip"] != "Unknown":
		confidence += 10
	
	if hostname != "unknown":
		confidence += 10
	
	if mac != "Unknown":
		confidence += 20
	
	if vendor != "Unknown":
		confidence += 10
		
	# Os info
	if os_name != "unknown":
		confidence += 10
	
	if os_name != "unknown" and os_accuracy >= 70:
		confidence += 15
	
	if os_family != "unknown":
		confidence += 5
	
	# Network info
	if open_ports:
		confidence += 10
	
	if services:
		confidence += 10
		
	confidence = min(confidence, 100)
	
	# Check 7 - Final status
	score = max(0, min(score, 100))
	if confidence < 40:
		status = "INSUFFICIENT DATA"
		observations.append("Not enough collected information to make a reliable trust assessment.")
		
	elif score >= 80:
		status = "TRUSTWORTHY"
	elif score >= 60:
		status = "UNCERTAIN"
	else: 
		status = "SUSPICIOUS"
		
	return {
		"score": score,
		"confidence": confidence,
		"status": status,
		"reasons": reasons,
		"observations": observations
	}
