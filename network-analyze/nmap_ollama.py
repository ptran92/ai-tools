#!/usr/bin/env python3

import sys
import subprocess
import json
import requests
import shutil
import os
import logging
import argparse
from datetime import datetime
from pathlib import Path


OLLAMA_API = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "gpt-oss-20b"
SCAN_DIR = Path("scans")
SCAN_DIR.mkdir(exist_ok=True)

logging.basicConfig(level=logging.INFO, # Set the minimum logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
                    format='%(asctime)s - %(levelname)s - %(message)s' # Define the log message format
)

logger = logging.getLogger(__name__) # Get a logger for the current module


def run_cmd(cmd, capture=True, check=True):
    result = subprocess.run(
        cmd, shell=True, capture_output=capture, text=True
    )
    if check and result.returncode != 0:
        logger.error(f"Command failed: {' '.join(cmd) if isinstance(cmd, list) else cmd}\n{result.stderr}")
        sys.exit(1)
    return result

# ==================== MAIN ====================
def main():
    parser = argparse.ArgumentParser(description="Nmap Scan and Analyze with Ollama")
    parser.add_argument('-t', "--target", help="Target IP or hostname to scan")
    parser.add_argument('-m',"--model", help="Ollama model to use",  default=DEFAULT_MODEL)
    parser.add_argument('-a',"--ollama_api", help='address to reach Ollama, i.e. http://localhost:11434/api/generate', default=OLLAMA_API)
    parser.add_argument('-v',"--verbose", help="Enable verbose logging", action="store_true")
    parser.add_argument("--nmap_scan", help="Save nmap scan to file",  default="")
    args = parser.parse_args()

    if args.target == "":
        logger.error("Target IP/hostname is required.")
        logger.info("Usage: python nmap_ollama.py <target> [model]")
        sys.exit(1)

    target = args.target
    model = args.model
    api_addr = args.ollama_api
    verbose = args.verbose
    nmap_scan_file = args.nmap_scan

    logger.info(f"Target: {target} | Model: {model}")

    # --- 1. Check nmap ---
    if not shutil.which("nmap"):
        logger.error("nmap not found. Install with: brew install nmap")
        sys.exit(1)

    # --- 2. Check ollama ---
    if not shutil.which("ollama"):
        logger.error("ollama not found. Download from: https://ollama.com/download")
        sys.exit(1)

    # --- 3. Check if model exists ---
    logger.info(f"Checking Ollama model: {model}")
    result = run_cmd("ollama list", capture=True)
    if model not in result.stdout:
        logger.info(f"Model '{model}' not found. Pulling...", "yellow")
        run_cmd(f"ollama pull {model}")
        logger.info(f"Model '{model}' pulled successfully.")
    else:
        logger.info(f"Model '{model}' already available.")

    # --- 4. Run Nmap scan ---
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    scan_file = SCAN_DIR / f"nmap_scan_{timestamp}.txt"

    logger.info(f"Running nmap -A on {target}...")
    nmap_cmd = f"nmap -A {target} -oN {scan_file}"
    run_cmd(nmap_cmd)
    logger.info(f"Scan saved to: {scan_file}")

    # --- 5. Read scan output ---
    try:
        if verbose:
            logger.info("Nmap Scan Output:\n" + scan_file.read_text())

        if nmap_scan_file:
            custom_scan_file = Path(nmap_scan_file)
            shutil.copy(scan_file, custom_scan_file)
            logger.info(f"Copied scan to custom file: {custom_scan_file}")

        scan_content = scan_file.read_text()
    except Exception as e:
        logger.error(f"Failed to read scan file: {e}")
        sys.exit(1)

    # --- 6. Send to Ollama ---
    logger.info("Sending to Ollama for analysis...")
    prompt = f"""You are a senior security analyst. Analyze this Nmap scan and provide a concise and detail report for each host appeared in the report:

- Open ports & services
- Potential vulnerabilities or risks
- OS detection
- Recon recommendations

Nmap Output:
{scan_content}
"""

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(api_addr, json=payload, timeout=300)
        response.raise_for_status()
        data = response.json()
        analysis = data.get("response", "No response from model.")
    except requests.exceptions.ConnectionError:
        logger.error("Cannot connect to Ollama. Is it running? Run: ollama serve")
    except requests.exceptions.RequestException as e:
        logger.error(f"Ollama API error: {e}")
    except json.JSONDecodeError:
        logger.error("Invalid JSON from Ollama API")

# --- 7. Print Analysis ---
    print("\n" + "="*60)
    print("AI SECURITY ANALYSIS")
    print("="*60)
    print(analysis.strip())
    print("="*60 + "\n")

    logger.info("Analysis complete.")

if __name__ == "__main__":
    main()