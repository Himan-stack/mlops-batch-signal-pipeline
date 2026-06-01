# MLOps Technical Assessment

## Overview

This project implements a minimal MLOps-style batch processing pipeline in Python.

The pipeline:

* Loads configuration from YAML
* Reads OHLCV market data from CSV
* Computes rolling mean on the `close` column
* Generates binary trading signals
* Produces structured metrics JSON
* Generates detailed logs
* Runs locally and inside Docker

---

# Project Structure

```text
mlops-task/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
├── metrics.json
├── run.log
│
└── utils/
    ├── __init__.py
    ├── config_loader.py
    ├── data_loader.py
    ├── processor.py
    └── logger_setup.py
```

---

# Features

* Deterministic execution using configurable random seed
* Rolling mean signal generation
* Structured metrics output
* Detailed logging
* Error handling and validation
* Dockerized execution
* CLI-based workflow

---

# Local Setup

## Create virtual environment

```bash
python -m venv venv
```

## Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

---

# Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run Locally

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

# Docker Build

```bash
docker build -t mlops-task .
```

---

# Docker Run

```bash
docker run --rm mlops-task
```

# Docker Output Behavior

When running Docker, the application:

- Prints metrics JSON to stdout
- Generates run.log inside container
- Generates metrics.json inside container
- Exits with status code 0 on success

# Configuration

Example `config.yaml`

```yaml
seed: 42
window: 5
version: "v1"
```

---

# Metrics Output Example

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4989,
    "latency_ms": 48,
    "seed": 42,
    "status": "success"
}
```

---

# Logging

Logs are written to:

```text
run.log
```

The log file includes:

* Job start/end
* Config validation
* Dataset loading
* Processing steps
* Metrics summary
* Error handling

---

# Error Handling

The pipeline handles:

* Missing input files
* Invalid YAML configuration
* Invalid CSV format
* Empty datasets
* Missing required columns
* Runtime exceptions

---

# Signal Logic

Rolling mean is computed using the configured window size.

Signal generation logic:

* `signal = 1` if `close > rolling_mean`
* otherwise `signal = 0`

The first `window - 1` rows naturally produce NaN rolling means and are handled consistently during signal computation.

# CLI Usage

python run.py \
  --input data.csv \
  --config config.yaml \
  --output metrics.json \
  --log-file run.log


  # Design Decisions

- Used rolling mean as a simple signal baseline for time-series analysis
- Used YAML config for reproducibility and flexibility
- Used logging for observability
- Structured JSON metrics for machine-readable outputs
- Docker used for environment consistency and deployment readiness