import time
import logging
import os

log_path = "logs/run.log"
os.makedirs("logs", exist_ok=True)

logging.basicConfig(filename=log_path, level=logging.INFO, format="%(asctime)s - %(message)s")

def log(message):
    print(message)
    logging.info(message)

def wait(seconds):
    log(f"⏳ Waiting {seconds}s...")
    time.sleep(seconds)
