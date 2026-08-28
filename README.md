# Automated Evaluation Harness & Pipeline Management

**Author:** Sonia Mannepuli  
**Date:** August 2026  
**Repository:** `consumer-risk-fraud-analytics`  

# Data Pipeline Evaluation Harness & CI/CD Orchestration

Automated Python ingestion pipelines, text-to-SQL benchmark evaluation harnesses, and CI/CD quality gates using GitHub Actions.

## Key Features

* **Automated Workflow Scheduling:** Uses `APScheduler` to run ingestion scripts and semantic validation routines automatically on set cron schedules.
* **Text-to-SQL Evaluation Harness:** Evaluates generated SQL queries against standard benchmark datasets to verify syntax, execution performance, and semantic intent.
* **Continuous Integration (CI/CD):** Integrated GitHub Actions workflow running automated unit tests via `pytest` to enforce quality gates on every commit.

## Project Structure

```text
data-pipeline-evaluation-harness/
├── .github/
│   └── workflows/
│       └── main.yml
├── src/
│   └── scheduler.py
├── tests/
│   └── test_sql_accuracy.py
├── README.md
└── requirements.txt

## Clone the repository:
git clone [https://github.com/sonia-analytics/data-pipeline-evaluation-harness.git](https://github.com/sonia-analytics/data-pipeline-evaluation-harness.git)

## Install dependencies:
pip install -r requirements.txt

## Execute test suite:
pytest tests/

***

### How to Clean Up the Red Workflow Runs

GitHub stores historical workflow logs for audit purposes, but you can push those failed runs out of sight:

* **Trigger a New Passing Run:** Once you commit `src/scheduler.py` and `README.md`, new **green checkmark runs** will move to the top of your **Actions** tab.
* **Re-run Failed Jobs:** Click into each failed run on the Actions tab, click the **Re-run jobs** button in the top right, and choose **Re-run all jobs**. Since your `main.yml` script is fixed, re-running them turns those failed logs into **green passes**.
