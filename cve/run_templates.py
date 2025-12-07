import os
import subprocess
import argparse
from concurrent.futures import ThreadPoolExecutor

def run_nuclei_template(template_path, target_url):
    command = ["nuclei", "-u", target_url, "-t", template_path]
    print(f"[*] Running command: ", ' '.join(command))
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=False) # Changed check=False to allow non-zero exit codes for nuclei output
        if result.stdout:
            print(f"[+] Output for {template_path}:\n{result.stdout}")
        if result.stderr:
            print(f"[-] Error/Info for {template_path}:\n{result.stderr}")
    except FileNotFoundError:
        print("[-] Error: 'nuclei' command not found. Please ensure Nuclei is installed and in your PATH.")
    except Exception as e:
        print(f"[-] An unexpected error occurred while running {template_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Run all Nuclei templates in the current directory against a target URL.")
    parser.add_argument("target_url", help="The target URL to scan with Nuclei templates.")
    args = parser.parse_args()

    current_dir = os.path.dirname(os.path.abspath(__file__))
    templates = [f for f in os.listdir(current_dir) if f.endswith('.yaml')]

    if not templates:
        print(f"No .yaml Nuclei templates found in {current_dir}.")
        return

    print(f"Found {len(templates)} templates. Running them against {args.target_url}...")

    # Use ThreadPoolExecutor for parallel execution
    with ThreadPoolExecutor(max_workers=os.cpu_count() * 2 if os.cpu_count() else 4) as executor: # Default to 4 if cpu_count is None
        futures = [executor.submit(run_nuclei_template, os.path.join(current_dir, template), args.target_url) for template in templates]
        for future in futures:
            future.result() # Wait for all tasks to complete and retrieve potential exceptions

    print("\n[+] All templates finished execution.")

if __name__ == "__main__":
    main()
