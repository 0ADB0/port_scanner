This project is a cybersecurity reconnaissance tool built in Python that rapidly scans a target IP address or hostname for open TCP ports. It utilizes the `socket`, `threading`, and `queue` libraries.

This tool is the logical next step after discovering live hosts (Project 20: Subdomain Scanner) and is used to enumerate the services (e.g., HTTP, SSH, FTP) running on a discovered server.

## Project Purpose & Concepts Learned

The goal of this tool is to replace the slow, single-threaded scanner from Project 1. Instead of scanning ports sequentially, this tool uses 100 concurrent threads to perform the scan, dramatically reducing the time required.

- **`socket.connect_ex()`:** Learned to use this non-blocking connection method, which returns an error code instead of raising an exception, making it ideal for scanning.
- **`queue.Queue`:** Implemented a thread-safe queue to manage the "job list" of thousands of ports that need to be scanned.
- **`threading.Thread`:** Learned the fundamentals of concurrent programming by creating multiple "worker" threads, setting them as `daemon=True`, and assigning them a target function.
- **`queue.join()`:** Understood how to use this method to block the main thread, forcing it to wait until all tasks in the queue are completed before proceeding.
- **`threading.Lock`:** Implemented a lock to prevent multiple threads from corrupting the `print()` output or list appends, ensuring a clean, thread-safe result.

## Features

- **Multithreading:** Uses 100 threads by default to maximize scanning speed.
- **Clean Output:** `threading.Lock` ensures that console output is orderly and not garbled by concurrent processes.
- **Host Resolution:** Accepts hostnames (like `testphp.vulnweb.com`) or IP addresses (`8.8.8.8`) as input, using `socket.gethostbyname` to resolve the IP.
- **Timing:** Reports the total time taken to complete the scan.
- **Port Range:** Scans the most common ports (1-1024) by default, but can be easily modified in the code to scan all 65,535 ports.

## How to Use

1.  This script uses only standard Python libraries (no external installation required).
2.  Run the script from your terminal:
    ```bash
    python port_scanner.py
    ```
3.  The program will prompt you for a target:
    ```
    Enter the target to scan (e.g., testphp.vulnweb.com or 192.168.1.1): testphp.vulnweb.com
    ```

## Example Output

Enter the target to scan (e.g., testphp.vulnweb.com or 192.168.1.1): testphp.vulnweb.com

--- Scanning 'testphp.vulnweb.com' (176.28.50.165) ---
Scanning ports 1 through 1024...

[+] Port 80 is open. [+] Port 443 is open. [+] Port 22 is open.
Scan completed in 1.84 seconds.

Found 3 open ports: 22, 80, 443

## Disclaimer

⚠️ **For Educational Purposes Only.** ⚠️

This tool was created to learn about network security fundamentals and concurrent programming in Python. You should **only** use this script on systems that you own or have explicit, written permission to test. Unauthorized port scanning is illegal and unethical.