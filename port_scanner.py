import socket
import sys
import threading
from queue import Queue
import time

# A lock to prevent concurrent printing to the console
print_lock = threading.Lock()

# The target host (will be set by user input)
target = ""

# A list to store found open ports
open_ports = []

def scan_port(port):
    # Create a new socket (IPv4, TCP)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    socket.setdefaulttimeout(0.5)
    
    try:
        # Use .connect_ex() which returns an error code instead of raising an exception.
        # It returns 0 if the connection is successful (port is open).
        result = s.connect_ex((target_ip, port))
        
        if result == 0:            
            # Use the lock for thread-safe printing
            with print_lock:
                print(f"[+] Port {port:<5} is open.") # "<5" is for alignment
            
            # Use the lock for thread-safe list appending
            with print_lock:
                open_ports.append(port)
                
    except socket.error as e:
        # print(f"Error scanning port {port}: {e}") # Too noisy, usually kept off
        pass # Silently pass on any errors (like timeouts)
    finally:
        # Ensure the socket is always closed
        s.close()

def worker_thread():
    while True:
        try:
            # Get a port number from the queue
            port = port_queue.get()
            
            scan_port(port)
            
        finally:
            # Signal to the queue that this task is complete
            port_queue.task_done()



if __name__ == "__main__":
    try:
        target = input("Enter the target to scan (e.g., testphp.vulnweb.com or 192.168.1.1): ")
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit()

    # Resolve the target's IP address
    try:
        target_ip = socket.gethostbyname(target)
        print(f"\n--- Scanning '{target}' ({target_ip}) ---")
        print("-" * 50)
    except socket.gaierror:
        print(f"Error: Could not resolve IP for '{target}'. Please check the host.")
        sys.exit()

    # Create a "job queue" for the ports to be scanned
    port_queue = Queue()
    
    # Define the port range to scan
    start_port = 1
    end_port = 1024 
    
    print(f"Scanning ports {start_port} through {end_port}...\n")

    # Add all ports in the range to the queue
    for port in range(start_port, end_port + 1):
        port_queue.put(port)
        
    # Record the start time
    start_time = time.time()

    # Number of threads to create
    THREAD_COUNT = 100
    
    # Create and start the threads
    for _ in range(THREAD_COUNT):
        t = threading.Thread(target=worker_thread, daemon=True) # daemon=True ensures threads exit when main program does
        t.start()
        
    try:
        # Wait here until all ports in the queue have been processed
        port_queue.join()
        
    except KeyboardInterrupt:
        print("\nScan stopped by user.")
        sys.exit()

    end_time = time.time()
    
    print("-" * 50)
    print(f"Scan completed in {end_time - start_time:.2f} seconds.")
    
    if open_ports:
        open_ports.sort() 
        print(f"\nFound {len(open_ports)} open ports:")
        print(", ".join(map(str, open_ports)))
    else:
        print("\nNo open ports found in the specified range.")
    
    print("-" * 50)