from libs.google import GoogleDriveAPI
from libs.logger import get_logger

from dotenv import load_dotenv
import os
from datetime import datetime
import schedule
import time

load_dotenv(dotenv_path='./secrets/.env')
logger = get_logger()

def start_scheduler():
    logger.debug('Scheduler has been started.')
    schedule.every().day.at("05:00").do(create_backup)
    while True:
        schedule.run_pending()
        time.sleep(1)

def create_backup():
    logger.debug('Creating backup...')
    api = GoogleDriveAPI()
    api.upload_folder(
        os.environ.get('BACKUP_PATH'),
        os.environ.get('FOLDER_ID'),
        f"{os.environ.get('BACKUP_NAME')}_{datetime.now().strftime('%d_%m_%Y')}")

if __name__ == '__main__':
    start_scheduler()
