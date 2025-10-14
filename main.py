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
    backup_path = os.environ.get('BACKUP_PATH')
    folder_id = os.environ.get('FOLDER_ID')
    backup_name = f"{os.environ.get('BACKUP_NAME')}_{datetime.now().strftime('%d_%m_%Y')}"

    logger.info(f'Starting backup of folder: {backup_path}')
    logger.info(f'Backup name: {backup_name}')

    try:
        api = GoogleDriveAPI()
        api.upload_folder(backup_path, folder_id, backup_name)
        logger.info('Backup completed successfully!')
    except Exception as e:
        logger.error(f'Backup failed with error: {str(e)}')
        raise

if __name__ == '__main__':
    start_scheduler()
