# Backuper

A Python application that automatically backs up a local folder to Google Drive every day with timestamped folder names.

## Features

- Automated daily backups at 5:00 AM
- Recursive folder upload to Google Drive
- Timestamped backup names (format: `BackupName_DD_MM_YYYY`)
- Comprehensive logging for tracking backup status
- Error handling with detailed error messages

## Prerequisites

- Python 3.7 or higher
- A Google Cloud Project with Drive API enabled
- Google OAuth 2.0 credentials

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Beafowl/Backuper.git
cd Backuper
```

### 2. Create Virtual Environment

```bash
python -m venv env
```

Activate the virtual environment:
- **Windows**: `env\Scripts\activate`
- **Linux/Mac**: `source env/bin/activate`

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Google Drive API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google Drive API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Drive API"
   - Click "Enable"
4. Create OAuth 2.0 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Desktop app" as application type
   - Download the credentials JSON file

### 5. Configure Environment Variables

1. Create a `secrets` folder in the project root:
   ```bash
   mkdir secrets
   ```

2. Place your Google OAuth credentials file in the `secrets` folder

3. Create a `.env` file in the `secrets` folder with the following variables:

```env
CLIENT_SECRET_FILE=./secrets/your-credentials-file.json
BACKUP_PATH=C:\path\to\folder\to\backup
FOLDER_ID=your-google-drive-folder-id
BACKUP_NAME=MyBackup
```

**Environment Variables Explained:**
- `CLIENT_SECRET_FILE`: Path to your Google OAuth credentials JSON file
- `BACKUP_PATH`: Absolute path to the local folder you want to backup
- `FOLDER_ID`: The Google Drive folder ID where backups will be stored (see below)
- `BACKUP_NAME`: Base name for your backup folders (timestamp will be appended)

### 6. Get Your Google Drive Folder ID

1. Open Google Drive in your browser
2. Navigate to the folder where you want to store backups
3. Look at the URL: `https://drive.google.com/drive/folders/FOLDER_ID_HERE`
4. Copy the folder ID from the URL

### 7. First Run Authentication

On the first run, the application will:
1. Open a browser window for Google authentication
2. Ask you to authorize the application
3. Save the token for future use (no need to authenticate again)

## Usage

### Run the Backup Scheduler

```bash
python main.py
```

The scheduler will:
- Start immediately and run continuously
- Execute backups daily at 5:00 AM
- Log all activities to `log.txt` and console

### Manual Backup Test

To test the backup functionality without waiting for the scheduled time, you can modify `main.py` temporarily:

```python
if __name__ == '__main__':
    create_backup()  # Run once for testing
    # start_scheduler()  # Comment out the scheduler
```

### Change Backup Schedule

To modify the backup time, edit line 15 in `main.py`:

```python
schedule.every().day.at("05:00").do(create_backup)  # Change "05:00" to your desired time
```

## Project Structure

```
Backuper/
├── libs/
│   ├── __init__.py
│   ├── google.py       # Google Drive API integration
│   └── logger.py       # Logging configuration
├── secrets/
│   ├── .env            # Environment variables (create this)
│   └── credentials.json # Google OAuth credentials (create this)
├── env/                # Virtual environment (created by setup)
├── main.py             # Main application entry point
├── requirements.txt    # Python dependencies
├── log.txt            # Application logs (auto-generated)
└── README.md          # This file
```

## Logging

The application logs to both:
- Console output (stdout)
- `log.txt` file in the project root

Log levels:
- `INFO`: Backup start, completion, and progress updates
- `DEBUG`: Scheduler status
- `ERROR`: Any errors during backup process

## Troubleshooting

### Authentication Issues
- Ensure your `CLIENT_SECRET_FILE` path is correct
- Delete the `token_drive_v3.pickle` file and re-authenticate
- Verify that Google Drive API is enabled in your Google Cloud Project

### Backup Fails
- Check that `BACKUP_PATH` exists and is accessible
- Verify `FOLDER_ID` is correct and you have write permissions
- Review `log.txt` for detailed error messages

### Scheduler Not Running
- Ensure the application remains running (don't close the terminal)
- Check system time matches expected backup time
- Review logs for any errors

## Security Notes

- Never commit the `secrets/` folder to version control
- The `.env` file contains sensitive information
- Keep your Google OAuth credentials secure
- The `token_drive_v3.pickle` file contains access tokens - keep it private

## License

This project is open source and available for personal use.

## Contributing

Feel free to open issues or submit pull requests for improvements!
