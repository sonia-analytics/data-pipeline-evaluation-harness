import time
from apscheduler.schedulers.background import BackgroundScheduler


def run_data_ingestion():
    """Simulates automated database ingestion."""
    print("[INFO] Executing scheduled data ingestion pipeline...")
    print("[SUCCESS] Ingestion completed.")


def run_evaluation_harness():
    """Triggers text-to-SQL benchmark evaluation."""
    print("[INFO] Evaluating semantic compliance and SQL accuracy...")
    print("[SUCCESS] Evaluation metrics logged to repository.")


if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    # Schedules automated tasks
    scheduler.add_job(run_data_ingestion, 'cron', hour=0, minute=0)
    scheduler.add_job(run_evaluation_harness, 'interval', hours=12)

    scheduler.start()
    print("Pipeline scheduler active. Press Ctrl+C to stop.")

    try:
        while True:
            time.sleep(2)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
