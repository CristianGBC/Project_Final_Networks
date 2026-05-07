# Simulation and Mitigation of Denial-of-Service (DoS) Attacks in Cloud Environments

This project simulates an application-layer Denial-of-Service (DoS) attack in a controlled cloud environment and evaluates a mitigation strategy based on rate limiting.

## Project Structure

```bash
.
├── attack.py       # Simulates multiple concurrent malicious requests
├── legit.py        # Simulates legitimate user requests
├── server.py       # Vulnerable web server without mitigation
├── mitigation.py   # Web server with rate limiting enabled
```

## Environment

- Client machine:
  - `attack.py`
  - `legit.py`

- Cloud virtual machine (AWS EC2):
  - `server.py`
  - `mitigation.py`

## Requirements

Install dependencies:

```bash
pip install flask waitress requests flask-limiter
```

## Running the Vulnerable Server

On the AWS EC2 instance:

```bash
python3 server.py
```

The server will listen on port `5000`.

## Running the Mitigated Server

On the AWS EC2 instance:

```bash
python3 mitigation.py
```

This version includes application-level rate limiting.

## Simulating Legitimate Traffic

On the local machine:

```bash
python3 legit.py
```

This script sends normal requests to measure latency and service availability.

## Simulating the DoS Attack

On the local machine:

```bash
python3 attack.py
```

This script generates multiple concurrent HTTP requests to overload the server.

## Metrics Evaluated

- Response time
- Error rate
- Concurrent active requests
- CPU utilization

## Expected Results

### Without Mitigation
- Increased latency
- Request timeouts
- Connection failures
- Queue saturation

### With Mitigation
- Stable response times
- Reduced error rate
- Improved service availability
- Controlled concurrency

## Notes

This project is intended only for educational and research purposes in controlled environments.

## Repository

```text
https://github.com/CristianGBC/Project_Final_Networks
```