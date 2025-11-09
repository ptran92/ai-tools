# Nmap + Ollama AI-Powered Recon Tool

**Scan networks with `nmap`, analyze results locally using Ollama LLMs — all in one Python script.**

> **Ethical Use Only**: Only scan systems you own or have **explicit permission** to test.

## Features

- Runs `nmap -A` (aggressive scan) on target
- Saves raw scan output to `scans/`
- Automatically pulls Ollama model if missing
- Sends scan results to **local Ollama API** for AI analysis
- Structured report: open ports, vulnerabilities, OS, recon tips
- Full CLI with `argparse`
- Logging with timestamps
- Optional: save scan to custom file

## Requirements

| Tool       | Install Command |
|-----------|-----------------|
| **nmap**  | `brew install nmap` |
| **Ollama** | [https://ollama.com/download](https://ollama.com/download) |
| **Python 3.8+** | Comes with macOS or via `brew install python` |

> Ollama must be **running in the background**:
> ```bash
> ollama serve
> ```

---

## Installation

```bash
# 1. Clone or download the project
git clone git@github.com:ptran92/ai-tools.git
cd network-analyze

# 2. Install Python dependencies
pip3 install -r requirements.txt

# 3. Ensure nmap and ollama are installed
brew install nmap
# Download Ollama from: https://ollama.com/download

# 4. Start Ollama server (in another terminal or as background service)
ollama serve
```

## Usage
### Basic Scan
```
python3 nmap_ollama.py -t 192.168.1.1
```
### Specify Model
```
python3 nmap_ollama.py -t 192.168.1.1 -m llama3.1
```
### Save Scan to Custom File
```
python3 nmap_ollama.py -t 192.168.1.1 --nmap_scan my_scan.txt
```
### Verbose Output
```
python3 nmap_ollama.py -t 192.168.1.1 -v
```


### Full Example
```
python3 nmap_ollama.py \
  -t 10.0.0.50 \
  -m ollama3 \
  --nmap_scan reports/router_scan.txt \
  -v
```