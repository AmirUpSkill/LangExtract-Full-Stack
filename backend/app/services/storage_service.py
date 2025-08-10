from minio import Minio 
from minio.error import S3Error
from fastapi import UploadFile 
from app.core.config import settings 
import uuid 

class StorageService:
    def __init__(self):
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=False
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self.initialize_bucket()
    def initialize_bucket(self):
        """
            Initialize the Minio bucket if it does not exist . 
        """
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
        except S3Error as e :
            print(f"Error initializing bucket: {e}")
    def upload_file(self, file: UploadFile)-> str:
        """
            Uploads a file to Minio and returns a unique document ID 
        """
        document_id = str(uuid.uuid4())
        try:
            self.client.put_object(
                self.bucket_name,
                document_id,
                file.file,
                file.content_length,
                metadata={"original_filename": file.filename}
            )
        except S3Error as e:
            raise Exception(f"File upload failed: {e}")
        return document_id
    def get_file_content(self , document_id: str) -> str:
        """
            Retrives the content of a file from Minio 
        """
        try:
            response = self.client.get_object(self.bucket_name , document_id)
            content = response.read().decode("utf-8")
            return content
        except S3Error as e:
            raise Exception(f"File retrieval failed: {e}")