"""Test scheduler."""
from unittest.mock import Mock, patch


def test_scheduler_parses_config():
    """Test scheduler parses day and time from config."""
    from synthia.scheduler import Scheduler

    schedule_config = {"day_of_week": "monday", "time": "09:00"}
    mock_pipeline = Mock()

    scheduler = Scheduler(schedule_config=schedule_config, pipeline=mock_pipeline)

    assert scheduler.day_of_week == "monday"
    assert scheduler.time == "09:00"


def test_scheduler_runs_pipeline_on_schedule():
    """Test that scheduler executes pipeline."""
    from synthia.scheduler import Scheduler

    schedule_config = {"day_of_week": "monday", "time": "09:00"}
    mock_pipeline = Mock()

    scheduler = Scheduler(schedule_config=schedule_config, pipeline=mock_pipeline)

    # Manually trigger the scheduled job
    scheduler._run_pipeline()

    mock_pipeline.run.assert_called_once()
