"""S3 storage service for file and object management."""
import logging
from io import BytesIO
from typing import BinaryIO, Optional

import boto3
from botocore.exceptions import ClientError

from core.settings import Settings, get_settings

logger = logging.getLogger(__name__)


class S3Service:
    """Service for interacting with S3-compatible object storage."""
    
    def __init__(self, settings: Optional[Settings] = None):
        """Initialize S3 service with settings.
        
        Args:
            settings: Application settings. If None, will use get_settings()
        """
        self.settings = settings or get_settings()
        self.client = self._create_client()
        self.bucket_name = self.settings.S3_BUCKET_NAME
    
    def _create_client(self):
        """Create and configure S3 client."""
        config = {
            "service_name": "s3",
            "region_name": self.settings.S3_REGION,
        }
        
        # Add credentials if provided
        if self.settings.S3_ACCESS_KEY_ID and self.settings.S3_SECRET_ACCESS_KEY:
            config["aws_access_key_id"] = self.settings.S3_ACCESS_KEY_ID
            config["aws_secret_access_key"] = self.settings.S3_SECRET_ACCESS_KEY
        
        # Add endpoint URL for MinIO or custom S3
        if self.settings.S3_ENDPOINT_URL:
            config["endpoint_url"] = self.settings.S3_ENDPOINT_URL
            config["use_ssl"] = self.settings.S3_USE_SSL
        
        return boto3.client(**config)
    
    def create_bucket_if_not_exists(self) -> bool:
        """Create bucket if it doesn't exist.
        
        Returns:
            bool: True if bucket was created or already exists
        """
        try:
            self.client.head_bucket(Bucket=self.bucket_name)
            logger.info(f"Bucket {self.bucket_name} already exists")
            return True
        except ClientError as e:
            error_code = e.response.get("Error", {}).get("Code")
            if error_code == "404":
                try:
                    self.client.create_bucket(Bucket=self.bucket_name)
                    logger.info(f"Created bucket {self.bucket_name}")
                    return True
                except ClientError as create_error:
                    logger.error(f"Error creating bucket: {create_error}")
                    return False
            else:
                logger.error(f"Error checking bucket: {e}")
                return False
    
    def upload_file(
        self,
        file_obj: BinaryIO,
        key: str,
        content_type: Optional[str] = None,
        metadata: Optional[dict] = None,
    ) -> bool:
        """Upload a file to S3.
        
        Args:
            file_obj: File-like object to upload
            key: S3 object key (path)
            content_type: MIME type of the file
            metadata: Additional metadata to store with the file
            
        Returns:
            bool: True if upload successful
        """
        try:
            extra_args = {}
            if content_type:
                extra_args["ContentType"] = content_type
            if metadata:
                extra_args["Metadata"] = metadata
            
            self.client.upload_fileobj(
                file_obj,
                self.bucket_name,
                key,
                ExtraArgs=extra_args if extra_args else None
            )
            logger.info(f"Uploaded file to s3://{self.bucket_name}/{key}")
            return True
        except ClientError as e:
            logger.error(f"Error uploading file: {e}")
            return False
    
    def upload_bytes(
        self,
        data: bytes,
        key: str,
        content_type: Optional[str] = None,
        metadata: Optional[dict] = None,
    ) -> bool:
        """Upload bytes data to S3.
        
        Args:
            data: Bytes data to upload
            key: S3 object key (path)
            content_type: MIME type of the data
            metadata: Additional metadata to store
            
        Returns:
            bool: True if upload successful
        """
        return self.upload_file(
            BytesIO(data),
            key,
            content_type=content_type,
            metadata=metadata
        )
    
    def download_file(self, key: str) -> Optional[bytes]:
        """Download a file from S3.
        
        Args:
            key: S3 object key (path)
            
        Returns:
            bytes: File contents, or None if error
        """
        try:
            buffer = BytesIO()
            self.client.download_fileobj(self.bucket_name, key, buffer)
            buffer.seek(0)
            return buffer.read()
        except ClientError as e:
            logger.error(f"Error downloading file: {e}")
            return None
    
    def download_to_file(self, key: str, file_obj: BinaryIO) -> bool:
        """Download a file from S3 to a file object.
        
        Args:
            key: S3 object key (path)
            file_obj: File-like object to write to
            
        Returns:
            bool: True if download successful
        """
        try:
            self.client.download_fileobj(self.bucket_name, key, file_obj)
            logger.info(f"Downloaded s3://{self.bucket_name}/{key}")
            return True
        except ClientError as e:
            logger.error(f"Error downloading file: {e}")
            return False
    
    def delete_file(self, key: str) -> bool:
        """Delete a file from S3.
        
        Args:
            key: S3 object key (path)
            
        Returns:
            bool: True if deletion successful
        """
        try:
            self.client.delete_object(Bucket=self.bucket_name, Key=key)
            logger.info(f"Deleted s3://{self.bucket_name}/{key}")
            return True
        except ClientError as e:
            logger.error(f"Error deleting file: {e}")
            return False
    
    def file_exists(self, key: str) -> bool:
        """Check if a file exists in S3.
        
        Args:
            key: S3 object key (path)
            
        Returns:
            bool: True if file exists
        """
        try:
            self.client.head_object(Bucket=self.bucket_name, Key=key)
            return True
        except ClientError:
            return False
    
    def list_files(self, prefix: str = "", max_keys: int = 1000) -> list[str]:
        """List files in S3 bucket with optional prefix.
        
        Args:
            prefix: Prefix to filter files
            max_keys: Maximum number of keys to return
            
        Returns:
            list[str]: List of file keys
        """
        try:
            response = self.client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix,
                MaxKeys=max_keys
            )
            
            if "Contents" not in response:
                return []
            
            return [obj["Key"] for obj in response["Contents"]]
        except ClientError as e:
            logger.error(f"Error listing files: {e}")
            return []
    
    def get_presigned_url(
        self,
        key: str,
        expiration: int = 3600,
        method: str = "get_object"
    ) -> Optional[str]:
        """Generate a presigned URL for temporary access to an S3 object.
        
        Args:
            key: S3 object key (path)
            expiration: URL expiration time in seconds (default 1 hour)
            method: S3 method (get_object, put_object, etc.)
            
        Returns:
            str: Presigned URL, or None if error
        """
        try:
            url = self.client.generate_presigned_url(
                method,
                Params={"Bucket": self.bucket_name, "Key": key},
                ExpiresIn=expiration
            )
            return url
        except ClientError as e:
            logger.error(f"Error generating presigned URL: {e}")
            return None
    
    def copy_file(self, source_key: str, dest_key: str) -> bool:
        """Copy a file within S3.
        
        Args:
            source_key: Source S3 object key
            dest_key: Destination S3 object key
            
        Returns:
            bool: True if copy successful
        """
        try:
            copy_source = {"Bucket": self.bucket_name, "Key": source_key}
            self.client.copy_object(
                CopySource=copy_source,
                Bucket=self.bucket_name,
                Key=dest_key
            )
            logger.info(f"Copied s3://{self.bucket_name}/{source_key} to {dest_key}")
            return True
        except ClientError as e:
            logger.error(f"Error copying file: {e}")
            return False
    
    def get_file_metadata(self, key: str) -> Optional[dict]:
        """Get metadata for an S3 object.
        
        Args:
            key: S3 object key (path)
            
        Returns:
            dict: Object metadata, or None if error
        """
        try:
            response = self.client.head_object(Bucket=self.bucket_name, Key=key)
            return {
                "content_type": response.get("ContentType"),
                "content_length": response.get("ContentLength"),
                "last_modified": response.get("LastModified"),
                "metadata": response.get("Metadata", {}),
                "etag": response.get("ETag"),
            }
        except ClientError as e:
            logger.error(f"Error getting file metadata: {e}")
            return None

