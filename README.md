Steps to Run:

Requirements:
Software:
	Python 3
	Nmap
	python-nmap library

Installation:
	pip install python-nmap
Or in my case:
	sudo apt install python3-nmap

Verify that Nmap is installed:
	nmap --version

Running the Prototype:
1. Open a terminal

2. Navigate to the project directory (source) if not already inside of it
	cd source
	
3. Run the program
	python main.py
	
4. When prompted, enter a network range to scan
	In my case:
	192.168.56.0/24
	
5. The prototype will:
	Discover devices on the network
	Collect available device information
	Perform OS fingerprinting
	Identify open TCP ports and available services
	Calculate trust and confidence scores
	Generate a network summary
	
Testing for the Prototype:
From the root directory of the project run:
	python -m unittest discover -s tests -v
This runs a test suite to test the simulated devices, scoring and confidence.

Finding Your Network Range:
If you are unsure what network range to enter, you can find it using the following command:
	ip route
Look for the entry representing your directly connected network (the one you want to scan). For example:
	192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.83 metric 100
In this example, the network range is 192.168.1.0/24, which is the range that I wanted to scan.

Note: If running Kali Linux inside VirtualBox, make sure the network adapter is configured appropriately. A bridged adapter allows the virtual machine to connect to the same local network as your other devices.
If using host only networking, instead, only the seperate virtual network will be exposed.

