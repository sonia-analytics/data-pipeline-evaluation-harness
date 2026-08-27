import time
from apscheduler.schedulers.background import BackgroundScheduler


def run_data_ingestion():
    print("[INFO] Starting automated data ingestion task...")
    # Simulate SQL data fetch and ingestion
    print("[SUCCESS] Data ingestion completed successfully.")


def run_evaluation_harness():
    print("[INFO] Running text-to-SQL evaluation harness...")
    # Simulate benchmarking query accuracy
    print("[SUCCESS] Evaluation harness run complete. Quality gates passed.")


if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    # Schedule ingestion daily at midnight
    scheduler.add_job(run_data_ingestion, 'cron', hour=0, minute=0)
    # Schedule harness check every 12 hours
    scheduler.add_job(run_evaluation_harness, 'interval', hours=12)

    scheduler.start()
    print("Scheduler initialized. Press Ctrl+C to exit.")

    try:
        while True:
            time.sleep(2)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
