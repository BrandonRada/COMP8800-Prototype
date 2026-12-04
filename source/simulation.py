import json
import random

from pathlib import Path


DATA_FILE = Path(__file__).parent.parent / "data" / "simulated_devices.json"

## Loads all of the simulated device profiles from the json file
def load_simulated_devices():
	with open(DATA_FILE, "r", encoding="utf8") as file:
		devices = json.load(file)
		
	for device in devices:
		device["ip"] = f"SIMULATED-{device['id']:03d}"
		device["simulated"] = True
		
	return devices

## Returns a random selection of simulated device profiles from the json file (Currently unused but maybe a cool idea)
def get_random_simulated_devices(count):
	devices = load_simulated_devices()
	
	if count < 0 or count > len(devices):
		raise ValueError(f"Choose between 0 and {len(devices)} simulates devices")
		
	selected = random.sample(devices, count)
	return selected
