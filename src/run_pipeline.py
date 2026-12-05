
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

# Retry configuration
MAX_RETRIES = 3
RETRY_DELAY = 2


def run_step(script_name):

    logger.info("Starting stage: %s", script_name)

    stage_start = time.perf_counter()

    for attempt in range(1, MAX_RETRIES + 1):

        logger.info(
            "Executing %s | Attempt %d of %d",
            script_name,
            attempt,
            MAX_RETRIES
        )

        try:
            result = subprocess.run(
                [sys.executable, script_name],
                check=True,
                capture_output=True,
                text=True
            )

            execution_time = time.perf_counter() - stage_start

            successful_stages.append(script_name)

            logger.info(
                "Completed stage: %s | Execution time: %.2f seconds",
                script_name,
                execution_time
            )

            if result.stdout:
                logger.info(result.stdout.strip())

            return

        except subprocess.CalledProcessError as error:

            logger.error(
                "Attempt %d failed for stage: %s",
                attempt,
                script_name
            )

            if error.stderr:
                logger.error(error.stderr.strip())

            if attempt < MAX_RETRIES:

                delay = RETRY_DELAY * (2 ** (attempt - 1))

                logger.warning(
                    "Retrying %s in %d seconds...",
                    script_name,
                    delay
                )

                time.sleep(delay)

            else:

                execution_time = time.perf_counter() - stage_start

                failed_stages.append(script_name)

                logger.error(
                    "Stage permanently failed: %s | "
                    "Attempts: %d | Execution time: %.2f seconds",
                    script_name,
                    MAX_RETRIES,
                    execution_time
                )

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
        logger.info(
            "Total stages: %d",
            len(successful_stages) + len(failed_stages)
        )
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
        logger.info(
            "Total stages attempted: %d",
            len(successful_stages) + len(failed_stages)
        )
        logger.info("Successful stages: %d", len(successful_stages))
        logger.info("Failed stages: %d", len(failed_stages))
        logger.info("Total execution time: %.2f seconds", total_time)

        logger.info("Successful stage details: %s", successful_stages)
        logger.info("Failed stage details: %s", failed_stages)

        sys.exit(1)


if __name__ == "__main__":
    main()
