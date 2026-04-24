"""Test main entry point."""
from unittest.mock import Mock, patch
import sys


def test_main_run_once_mode():
    """Test running pipeline once without scheduling."""
    from synthia.main import main

    test_args = ["synthia", "--run-once"]

    with patch.object(sys, 'argv', test_args), \
         patch('synthia.main.Config') as mock_config, \
         patch('synthia.main.Pipeline') as mock_pipeline:

        mock_pipeline_instance = Mock()
        mock_pipeline.return_value = mock_pipeline_instance

        main()

        mock_pipeline_instance.run.assert_called_once()


def test_main_scheduled_mode():
    """Test starting scheduler for continuous operation."""
    from synthia.main import main

    test_args = ["synthia"]

    with patch.object(sys, 'argv', test_args), \
         patch('synthia.main.Config') as mock_config, \
         patch('synthia.main.Pipeline') as mock_pipeline, \
         patch('synthia.main.Scheduler') as mock_scheduler:

        mock_config_instance = Mock()
        mock_config_instance.schedule = {"day_of_week": "monday", "time": "09:00"}
        mock_config.return_value = mock_config_instance

        mock_scheduler_instance = Mock()
        mock_scheduler.return_value = mock_scheduler_instance
        mock_scheduler_instance.start.side_effect = KeyboardInterrupt  # Stop loop

        try:
            main()
        except KeyboardInterrupt:
            pass

        mock_scheduler_instance.start.assert_called_once()
