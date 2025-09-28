from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from dotenv import load_dotenv
from google_auth_oauthlib.flow import Flow, InstalledAppFlow
from google.auth.transport.requests import Request
import pickle

import os

load_dotenv(dotenv_path='./secrets/.env')

class GoogleDriveAPI:

    def __init__(self):

        API_SERVICE_NAME = 'drive'
        API_VERSION = 'v3'
        SCOPES = ['https://www.googleapis.com/auth/drive']
        CLIENT_SECRET_FILE = os.environ.get("CLIENT_SECRET_FILE")

        cred = None
        pickle_file = f'token_{API_SERVICE_NAME}_{API_VERSION}.pickle'

        if os.path.exists(pickle_file):
            with open(pickle_file, 'rb') as token:
                cred = pickle.load(token)

        if not cred or not cred.valid:
            if cred and cred.expired and cred.refresh_token:
                cred.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
                cred = flow.run_local_server()

            with open(pickle_file, 'wb') as token:
                pickle.dump(cred, token)
        self.creds = cred
        self.service = build(API_SERVICE_NAME, API_VERSION, credentials=self.creds)

    def upload_file(self, file_path, folder_id):

        folder_metadata = {
            'name': os.path.basename(file_path),
            'parents': [folder_id]
        }
        media = MediaFileUpload(file_path, resumable=True)
        file = self.service.files().create(
            body=folder_metadata,
            media_body=media,
            fields='id'
        ).execute()

    def create_folder(self, folder_name, parent_id=None):
        file_metadata = {
            'name': folder_name,
            'mimeType': 'application/vnd.google-apps.folder',
        }
        if parent_id:
            file_metadata['parents'] = [parent_id]
        folder = self.service.files().create(body=file_metadata, fields='id').execute()
        return folder.get('id')

    def upload_folder(self, local_path, parent_id, foldername):
        
        folder_id = self.create_folder(foldername, parent_id)
        self.upload_folder_rec(local_path, folder_id)

    def upload_folder_rec(self, local_path, parent_id=None):
        for item in os.listdir(local_path):
            item_path = os.path.join(local_path, item)
            if os.path.isdir(item_path):
                folder_id = self.create_folder(item, parent_id)
                self.upload_folder_rec(self.service, item_path, folder_id)
            else:
                print(f"uploading {item_path}")
                self.upload_file(item_path, parent_id)