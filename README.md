# Automated Weekly Grooming Digest

Turn raw CRM data into a polished, executive-ready PDF every week — fully automated, zero manual reporting.

**Audience**: Small service-based businesses        
**Problem Solved**: Manual reporting, errors, and unreliable metrics        
**Outcome**: Trusted weekly insights delivered automatically, with zero manual work 

![PDF Report](images/pdf-report.png)

*Built with synthetic data for demonstration purposes. No real client data is included.*

### Problem

A solo mobile dog grooming business relied on manual weekly CSV exports from its CRM to track appointments and revenue.

Each week, reporting required hours of manual effort and introduced inconsistencies that made it difficult to answer basic questions:

*   Which services are most profitable?     
*   Are cancellations increasing over time?     
*   Which clients have quietly stopped booking?     

The process was fragile, time-consuming, and not scalable as the business grew.

### Solution

This fully automated analytics workflow: 

*   Ingests operational CRM-style data
*   Validates data quality and applies business logic
*   Produces a concise, executive-ready weekly PDF report

Designed to fail safely, surface data issues early, and deliver consistent, trustworthy metrics, the digest focuses on trends and decision-making rather than raw dashboards.

##  Architecture

The pipeline follows a fault-tolerant, production-inspired processing flow:

<img src="images/flow-diagram.png" width="625" height="575" alt="Pipeline Flow">

Internally, the workflow follows a medallion-style data architecture:

**Bronze**: Raw CRM entities (clients, appointments)            
**Silver**: Cleaned and enriched appointment-level datasets     
**Gold**: Weekly summaries and KPI tables used for reporting and analysis       

This separation ensures clear ownership of raw data, business logic, and reporting metrics.

##  Automated Deliverables

*   Professional two-page weekly PDF digest
*   Executive summary highlighting trends and risks
*   Automatically emailed to the business owner
*   Failure notifications if data validation or jobs fail
*   No manual reporting or recurring setup required

##  Key Metrics

*   Appointments and revenue        
*   Cancellations and no-shows      
*   Average revenue per service     
*   Revenue by day, service, and pet size       
*   12-week revenue trends      
*   Top lifetime clients       
*   Newly inactive clients      

##  Insights Generated

The automated weekly digest surfaced several actionable insights that were previously difficult to identify through manual reporting:

*   **Service reliability risk** - Deshedding services exhibited the highest no-show rate, indicating a need for deposits or confirmation policies to reduce revenue leakage.

*   **Scheduling optimization opportunity** - Wednesdays and Thursdays generated the highest revenue, informing more intentional capacity planning and promotional scheduling.

*   **Client churn signals** - Multiple clients showed no bookings for 12+ weeks, highlighting a clear opportunity for targeted re-engagement before churn became permanent.

*   **Operational stability trend** - Revenue patterns stabilized after the business transitioned to full-time operations, providing confidence in staffing and scheduling decisions.

##  Value Delivered

*   Saved ~2 hours per week of manual reporting
*   Reduced reporting errors and inconsistencies
*   Enabled faster, data-driven decision-making
*   Created a reusable analytics foundation for future growth

##  Production Readiness

Designed to run weekly via a standard scheduler (cron, Airflow, or managed cloud services like Databricks Jobs).

Example cron configuration:

```0 7 * * 1 python run_weekly_job.py```

*Runs the pipeline every Monday at 7:00 AM.*

For demonstration purposes, this repository includes a single orchestration entrypoint and a cron-style configuration that illustrates how the job would be scheduled in production.

In a client environment, the pipeline can be deployed on Snowflake- or Databricks-based infrastructure by replacing local storage with managed data storage and scheduling ingestion and transformation jobs accordingly.

##  Tools & Skills

*   **Python** – Data ingestion, orchestration, automated reporting, and email delivery
*   **SQL & DuckDB** – Embedded analytics warehouse and KPI transformations
*   **Analytics Engineering Best Practices** – Data quality checks, failure handling, medallion architecture
*   **Production-Ready Workflow** – Cron/Job scheduling, automated PDF generation, reusable pipeline design
