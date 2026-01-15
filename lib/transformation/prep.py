"""
Data preparation and KPI formatting utilities.

This module provides helper functions to:
- Determine the most recent completed week for reporting.
- Retrieve field names from key source tables.
- Format KPI values with business-friendly prefixes and suffixes.

These functions support validation, transformation, and reporting workflows.
"""

from datetime import timedelta
import pandas as pd 

def get_current_week(conn):
    """
    Determine the start and end dates of the upcoming week to report on.

    Calculates the Monday - Sunday range of the week immediately following 
    the most recent fully completed week in the appointments_raw table.

    Args:
        conn: Active database connection.

    Returns:
        tuple(datetime.date, datetime.date): Start and end dates (Monday, Sunday)
        of the upcoming reporting week.
    """

def get_table_fields(conn):
    """
    Retrieve the field names of the raw appointments table.

    Args:
        conn: Active database connection.

    Returns:
        list[str]: Column names in the appointments_raw table.
    """

def format_value(kpi_name, value):
    """
    Format KPI values with appropriate prefixes or suffixes for reporting.

    Applies business-friendly formatting to numeric KPIs:
    - Adds a dollar sign for revenue metrics (no decimals).
    - Adds a percent sign for rate metrics (rounded to nearest integer).
    - Defaults to comma-separated integers for other metrics.

    Args:
        kpi_name (str): Name of the KPI (used to infer formatting rules).
        value (float or int): Numeric value of the KPI.

    Returns:
        str: Formatted KPI value as a string.
    """
