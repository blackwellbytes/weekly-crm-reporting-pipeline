"""
Weekly orchestration job for the analytics pipeline.

This module coordinates the end-to-end weekly workflow, including data
extraction from external sources, data validation, warehouse refreshes
across bronze, silver, and gold layers, report generation, and automated
notification delivery.

The pipeline is designed to be idempotent and to fail fast on data quality
issues to prevent invalid data from propagating to downstream reporting.
"""

from config.loader import load_pipeline_config
from lib.ingestion.extract import get_hubspot_appointments, get_hubspot_clients
from lib.ingestion.load import append_appointment_data, overwrite_client_data
from lib.notification.email import send_weekly_email
from lib.reporting.format import generate_source_data
from lib.reporting.report import generate_weekly_report
from lib.transformation.prep import get_current_week, get_table_fields
from lib.transformation.refresh import enrich_appointment_tables, regenerate_summary_tables
from lib.transformation.visualizations import generate_chart_visuals
from lib.validation.check import check_duplicate_ids, validate_columns, verify_no_null_ids
import duckdb as dd
import sys

def run_weekly_pipeline():
    """
    Executes the end-to-end weekly analytics pipeline.

    This function orchestrates the full weekly workflow:
    - Loads pipeline configuration and establishes a warehouse connection
    - Extracts weekly appointment and client data from external systems
    - Validates incoming data for schema and integrity issues
    - Refreshes analytics tables across bronze, silver, and gold layers
    - Generates summary datasets, visual assets, and a weekly PDF report
    - Delivers the final report via automated email notification

    The pipeline is designed to fail fast if data validation checks do not
    pass. In such cases, errors are logged and a notification is sent before
    execution is halted to prevent downstream contamination.

    Side Effects:
        - Reads from and writes to the analytics warehouse
        - Generates image and PDF report artifacts on disk
        - Sends email notifications on success or failure
    """
    
    # configure paths
    config = load_pipeline_config()

    DATABASE_WH = config["data"]["warehouse_path"]
    IMAGE_DIR = config["reporting"]["image_dir"]
    REPORT_DIR = config["reporting"]["file_name"]

    # connect to database
    db_conn = dd.connect(DATABASE_WH)

    week_start, week_end = get_current_week(db_conn)
    week_start_str = week_start.strftime('%Y-%m-%d')
    week_end_str = week_end.strftime('%Y-%m-%d')

    # pull data from hubspot
    appt_df = get_hubspot_appointments(week_start_str, week_end_str)
    clnt_df = get_hubspot_clients()

    # overwrite client data
    overwrite_client_data(clnt_df, 'bronze.clients_raw', db_conn)

    # validate weekly data
    errors = []

    # ensure all expected columns are present
    expected_columns = get_table_fields(db_conn)

    missing_cols = validate_columns(appt_df, expected_columns)

    if missing_cols:
        errors.append(f"Missing columns: {missing_cols}")

    # check for null values in id columns
    nulls = verify_no_null_ids(appt_df)

    if nulls:
        errors.append(f"Nulls in ID columns: {nulls}")

    # check for duplicate appointment ids
    duplicates = check_duplicate_ids(appt_df)

    if duplicates:
        errors.append(f"Duplicate appointment IDs found: {duplicates}")

    # exit and notify if validation fails
    if errors:

        for err in errors:
            print(err)

        send_weekly_email(week_start)
        sys.exit(1)

    # append appointment data
    append_appointment_data(appt_df, 'bronze.appointments_raw', db_conn)

    # refresh silver layer
    enrich_appointment_tables(db_conn, week_start_str, week_end_str)

    # refresh gold layer
    regenerate_summary_tables(db_conn, week_start_str, week_end_str)

    # create summary dataframes
    (
        kpi_dict, 
        daily_df, 
        service_df, 
        recency_df, 
        revenue_df, 
        status_df, 
        most_valuable_df, 
        newly_inactive_df 
    ) = generate_source_data(db_conn)

    # create visualizations for report
    (
        wow_path,
        grid_path,
        recency_path,
        revenue_path,
        status_path,
        clients_path,
        inactives_path
    ) = generate_chart_visuals(
        kpi_dict,
        daily_df,
        service_df,
        recency_df,
        revenue_df,
        status_df,
        most_valuable_df,
        newly_inactive_df,
        IMAGE_DIR
    )

    # generate weekly PDF report
    weekly_pdf = generate_weekly_report(
        week_start_str,
        week_end_str,
        wow_path,
        grid_path,
        recency_path,
        revenue_path,
        status_path,
        clients_path,
        inactives_path,
        REPORT_DIR
    )

    # send weekly report via e-mail
    send_weekly_email(
        week_start = week_start,
        pdf_path = weekly_pdf
    )

    print(f"Weekly report for {week_start_str} generated successfully.")