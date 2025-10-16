# Data Pipeline with Reddit, Airflow, Celery, Postgres, S3, AWS Glue, Athena, and Redshift

This project implements a robust end-to-end data pipeline to extract, transform, and load (ETL) Reddit data into an Amazon Redshift data warehouse for analytics and visualization. By leveraging a powerful combination of tools and cloud services, including Apache Airflow, Celery, PostgreSQL, Amazon S3, AWS Glue, Amazon Athena, and Amazon Redshift, the pipeline ensures efficient data processing, storage, and querying.

## Table of Contents

- [Overview](#overview)
- [Project Description](#project-description)
- [AWS Features Integration](#aws-features-integration)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [System Setup](#system-setup)

---

## Project Video 🎬

Watch a detailed demonstration and explanation of the project's architecture and execution here:

[**Project Demo Video (Google Drive)**](https://drive.google.com/file/d/1zzzSqyqlig2uS08wkdx0vq2Ct7ec8PTo/view?usp=sharing)

---

## Overview

The pipeline is designed to:

1. **Extract**: Retrieve raw data from Reddit using its API.
2. **Store**: Save the raw data into an Amazon S3 bucket using Apache Airflow.
3. **Transform**: Process and transform the data using AWS Glue for ETL jobs and Amazon Athena for SQL-based querying.
4. **Load**: Load the transformed data into Amazon Redshift for advanced analytics and visualization.

The pipeline is orchestrated using Apache Airflow with Celery for task distribution, PostgreSQL for metadata storage, and AWS services for scalable data processing and storage.

## Project Description

The project consists of two main Airflow pipelines to handle the ETL workflow:

1. **Reddit Data Extraction Pipeline**:
   - **Connection**: Establishes a secure connection to the Reddit API using OAuth credentials.
   - **Extraction**: Pulls raw data (e.g., posts, comments, or subreddit metadata) from specified subreddits or endpoints.
   - **Transformation**: Performs lightweight transformations, such as cleaning malformed data, standardizing formats, and filtering irrelevant fields, to prepare the data for storage.
   - **Storage**: Saves the transformed data as a CSV file in a temporary local directory or directly in an S3 bucket.

2. **S3 Upload Pipeline**:
   - **Connection**: Authenticates and connects to an Amazon S3 bucket using AWS credentials.
   - **Bucket Creation**: Creates a new S3 bucket (if it doesn’t exist) to store the data.
   - **Upload**: Transfers the transformed CSV data from the Reddit pipeline to the designated S3 bucket, ensuring proper organization and versioning.

Both pipelines are managed and scheduled by Apache Airflow, which provides a user-friendly interface for monitoring task execution, handling retries, and managing dependencies. Celery is used to distribute tasks across workers, ensuring scalability for large datasets.

## AWS Features Integration

The project extensively utilizes AWS services to enhance data processing, cataloging, querying, and storage:

- **AWS Glue**:
  - **ETL Jobs**: AWS Glue is used to perform ETL operations, with the source being the raw data in an S3 bucket and the target being a transformed dataset in another S3 location. Transformations include data normalization, deduplication, and schema enforcement to ensure consistency.
  - **Crawlers**: Glue Crawlers automatically scan the S3 bucket to infer the schema of the stored data and create a Data Catalog. This catalog enables seamless querying and metadata management.

- **Amazon Athena**:
  - **Querying**: Athena is used to run SQL queries on the S3 data, leveraging the schema defined by the Glue Data Catalog. This allows for ad-hoc analysis and complex transformations without requiring a dedicated database.
  - **Output Storage**: Query results are saved in a separate folder within the S3 bucket, enabling easy access for further processing or export.

- **Amazon Redshift**:
  - **Data Warehousing**: The transformed data is loaded into Amazon Redshift, which serves as the final data warehouse. Redshift’s columnar storage and query optimization enable efficient analytics and reporting.
  - **Visualization**: Redshift supports advanced SQL queries to generate insights, which can be visualized as charts or dashboards using compatible BI tools (e.g., Amazon QuickSight or third-party platforms).

This integration ensures a scalable, cost-effective, and efficient pipeline for processing and analyzing large volumes of Reddit data.

## Architecture
![RedditDataEngineering.png](assets%2FRedditDataEngineering.png)
1. **Reddit API**: The primary data source for extracting raw Reddit data.
2. **Apache Airflow & Celery**: Orchestrates the ETL pipelines, schedules tasks, and distributes workloads across workers.
3. **PostgreSQL**: Stores metadata and temporary data during the ETL process.
4. **Amazon S3**: Acts as the central storage for raw and transformed data.
5. **AWS Glue**: Handles ETL jobs and creates a Data Catalog for metadata management.
6. **Amazon Athena**: Enables SQL-based querying of S3 data for transformations and analysis.
7. **Amazon Redshift**: Stores the final transformed data for advanced analytics and visualization.

## Prerequisites
- AWS Account with permissions for S3, Glue, Athena, and Redshift.
- Reddit API credentials (client ID, client secret, and access token).
- Docker installed for containerized deployment.
- Python 3.9 or higher.
- Astro CLI for deploying and managing Airflow.

## System Setup
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/islamhasib953/Reddit_Data_Pipeline.git
   ```
2. **Create a Virtual Environment**:
   ```bash
   python3 -m venv venv
   ```
3. **Activate the Virtual Environment**:
   ```bash
   source venv/bin/activate
   ```
4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
5. **Configure the Project**:
   Rename the example configuration file and add your Reddit API and AWS credentials.
   ```bash
   mv config/config.conf.example config/config.conf
   ```
6. **Install Astro CLI**:
   Install the Astro CLI to manage the Airflow environment.
   ```bash
   curl -sSL install.astronomer.io | sudo bash -s
   ```
7. **Start Airflow with Astro**:
   Launch the Airflow environment using the Astro CLI.
   ```bash
   astro dev start
   ```
8. **Access the Airflow Web UI**:
   Open the Airflow web interface to monitor and manage the pipelines.
   ```bash
   open http://localhost:8080
   ```
