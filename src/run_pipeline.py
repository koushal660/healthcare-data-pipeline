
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

    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=True,
            text=True
        )

        logger.info("Completed stage: %s", script_name)

        if result.stdout:
            logger.info(result.stdout.strip())

    except subprocess.CalledProcessError as error:
        logger.error("Failed stage: %s", script_name)
        logger.error(error.stderr)
        raise


def main():
    logger.info("========== PIPELINE STARTED ==========")

    try:
        run_step("src/generate_data.py")
        run_step("src/inspect_data.py")
        run_step("src/clean_data.py")
        run_step("src/load_to_database.py")
        run_step("src/validate_database.py")

        logger.info("========== PIPELINE COMPLETED ==========")

    except Exception:
        logger.exception("PIPELINE FAILED")
        sys.exit(1)


if __name__ == "__main__":
    main()
