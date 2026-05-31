"""Scheduler for weekly pipeline execution."""
import time
from typing import Any

import schedule

from synthia.pipeline import Pipeline


class Scheduler:
    """Schedule weekly pipeline execution."""

    def __init__(self, schedule_config: dict[str, Any], pipeline: Pipeline):
        """Initialize scheduler.

        Args:
            schedule_config: Schedule configuration with day_of_week and time
            pipeline: Pipeline instance to execute
        """
        self.day_of_week = schedule_config.get("day_of_week", "monday")
        self.time = schedule_config.get("time", "09:00")
        self.pipeline = pipeline

    def _run_pipeline(self) -> None:
        """Execute the pipeline."""
        print(f"Running scheduled pipeline at {self.time} on {self.day_of_week}")
        try:
            result = self.pipeline.run()
            print(f"Pipeline completed successfully: {result}")
        except Exception as e:
            print(f"Pipeline failed: {e}")

    def start(self) -> None:
        """Start the scheduler loop."""
        # Schedule the job
        day_method = getattr(schedule.every(), self.day_of_week)
        day_method.at(self.time).do(self._run_pipeline)

        print(f"Scheduler started: will run every {self.day_of_week} at {self.time}")

        # Run the scheduler loop
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
