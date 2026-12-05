
import time
import logging
import subprocess
import sys
from pathlib import Path

# Create logs directory
Path("logs").mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def run_step(script_name):
    logger.info("Starting stage: %s", script_name)

    # Record start time
    start_time = time.perf_counter()

    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=True,
            text=True
        )

        # Calculate execution time
        execution_time = time.perf_counter() - start_time

        logger.info(
            "Completed stage: %s | Execution time: %.2f seconds",
            script_name,
            execution_time
        )

        if result.stdout:
            logger.info(result.stdout.strip())

    except subprocess.CalledProcessError as error:
        execution_time = time.perf_counter() - start_time

        logger.error(
            "Failed stage: %s | Failed after: %.2f seconds",
            script_name,
            execution_time
        )

        logger.error(error.stderr)
        raise


def main():
    pipeline_start = time.perf_counter()

    logger.info("========== PIPELINE STARTED ==========")

    try:
        run_step("src/generate_data.py")
        run_step("src/inspect_data.py")
        run_step("src/clean_data.py")
        run_step("src/load_to_database.py")
        run_step("src/validate_database.py")

        total_time = time.perf_counter() - pipeline_start

        logger.info(
            "========== PIPELINE COMPLETED | Total execution time: %.2f seconds ==========",
            total_time
        )

    except Exception:
        total_time = time.perf_counter() - pipeline_start

        logger.exception(
            "PIPELINE FAILED | Total execution time: %.2f seconds",
            total_time
        )

        sys.exit(1)


if __name__ == "__main__":
    main()
