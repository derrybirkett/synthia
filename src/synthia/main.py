"""Main entry point for Synthia."""
import argparse
import sys

from synthia.config import Config
from synthia.pipeline import Pipeline
from synthia.scheduler import Scheduler


def main() -> None:
    """Run Synthia in scheduled or one-shot mode."""
    parser = argparse.ArgumentParser(
        description="Synthia: Autonomous research and writing about organizational learning"
    )
    parser.add_argument(
        "--run-once",
        action="store_true",
        help="Run pipeline once and exit (instead of scheduling)",
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to configuration file",
    )

    args = parser.parse_args()

    # Load configuration
    try:
        config = Config(config_path=args.config)
    except (ValueError, FileNotFoundError) as e:
        print(f"Configuration error: {e}")
        sys.exit(1)

    # Initialize pipeline
    pipeline = Pipeline(config)

    if args.run_once:
        # Run once and exit
        print("Running pipeline once...")
        result = pipeline.run()
        print(f"Complete: {result}")
    else:
        # Start scheduler
        print("Starting scheduled mode...")
        scheduler = Scheduler(schedule_config=config.schedule, pipeline=pipeline)
        try:
            scheduler.start()
        except KeyboardInterrupt:
            print("\nScheduler stopped")


if __name__ == "__main__":
    main()
