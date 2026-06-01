import argparse
import json
import time
import sys

import numpy as np

from utils.config_loader import load_config
from utils.data_loader import load_dataset
from utils.processor import process_data
from utils.logger_setup import setup_logger


def write_metrics(output_path, metrics):
    with open(output_path, "w") as file:
        json.dump(metrics, file, indent=4)


def main():
    start_time = time.time()

    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    logger = setup_logger(args.log_file)

    logger.info("Job started")

    try:
        # Load config
        config = load_config(args.config)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logger.info(
            f"Config loaded successfully | seed={seed}, window={window}, version={version}"
        )

        # Load dataset
        df = load_dataset(args.input)

        rows_loaded = len(df)

        logger.info(f"Dataset loaded successfully | rows={rows_loaded}")

        # Processing
        logger.info("Starting rolling mean computation")

        processed_df, signal_rate = process_data(df, window)

        logger.info("Signal generation completed")

        # Metrics
        latency_ms = int((time.time() - start_time) * 1000)

        metrics = {
            "version": version,
            "rows_processed": rows_loaded,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        # Write metrics
        write_metrics(args.output, metrics)

        logger.info(f"Metrics summary: {metrics}")

        logger.info("Job completed successfully")

        print(json.dumps(metrics, indent=4))

        sys.exit(0)

    except Exception as error:
        latency_ms = int((time.time() - start_time) * 1000)

        version = "v1"

        try:
            config = load_config(args.config)
            version = config.get("version", "v1")
        except Exception:
            pass

        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": str(error)
        }

        write_metrics(args.output, error_metrics)

        logger.error(f"Job failed: {str(error)}")

        print(json.dumps(error_metrics, indent=4))

        sys.exit(1)


if __name__ == "__main__":
    main()