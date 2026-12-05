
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

# Track pipeline stages
successful_stages = []
failed_stages = []


def run_step(script_name):
    logger.info("Starting stage: %s", script_name)

    start_time = time.perf_counter()

    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=True,
            text=True
        )

        execution_time = time.perf_counter() - start_time

        successful_stages.append(script_name)

        logger.info(
            "Completed stage: %s | Execution time: %.2f seconds",
            script_name,
            execution_time
        )

        if result.stdout:
            logger.info(result.stdout.strip())

    except subprocess.CalledProcessError as error:
        execution_time = time.perf_counter() - start_time

        failed_stages.append(script_name)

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

        logger.info("========== PIPELINE EXECUTION SUMMARY ==========")
        logger.info("Total stages: %d", len(successful_stages) + len(failed_stages))
        logger.info("Successful stages: %d", len(successful_stages))
        logger.info("Failed stages: %d", len(failed_stages))
        logger.info("Total execution time: %.2f seconds", total_time)

        logger.info("Successful stage details: %s", successful_stages)
        logger.info("Failed stage details: %s", failed_stages)

        logger.info("========== PIPELINE COMPLETED ==========")

    except Exception:
        total_time = time.perf_counter() - pipeline_start

        logger.exception("PIPELINE FAILED")

        logger.info("========== PIPELINE EXECUTION SUMMARY ==========")
        logger.info("Total stages attempted: %d", len(successful_stages) + len(failed_stages))
        logger.info("Successful stages: %d", len(successful_stages))
        logger.info("Failed stages: %d", len(failed_stages))
        logger.info("Total execution time: %.2f seconds", total_time)
        logger.info("Successful stage details: %s", successful_stages)
        logger.info("Failed stage details: %s", failed_stages)

        sys.exit(1)


if __name__ == "__main__":
    main()
