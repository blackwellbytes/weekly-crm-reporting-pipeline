"""
Entry point for weekly execution of the grooming analytics pipeline.

This script triggers the automated workflow to generate the weekly PDF report
and all associated visualizations. 

Designed to be run via cron, Airflow, or manual execution.
"""

from orchestration.weekly_job import run_weekly_pipeline

run_weekly_pipeline()