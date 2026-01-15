"""
Email notification utilities for automated reporting.

This module handles outbound email notifications for the analytics
pipeline, including delivery of the weekly performance report and
alerting when data validation issues prevent report generation.

Email credentials and recipients are managed via environment variables.
"""

from email.message import EmailMessage
from dotenv import load_dotenv
import os
import smtplib
from pathlib import Path

def send_weekly_email(week_start, pdf_path = None):
    """
    Sends a weekly notification email with an optional report attachment.

    If a PDF report path is provided, this function sends the weekly
    performance digest with the report attached. If no report is available,
    a notification email is sent to alert recipients that the pipeline
    encountered data validation issues.

    Args:
        week_start (datetime.date or datetime): Start date of the reporting week.
        pdf_path (str or Path, optional): File path to the generated PDF report.

    Side Effects:
        Sends an email via the configured SMTP server.
    """