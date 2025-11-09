#!/usr/bin/env python3
"""Initialize S3 bucket and create necessary folders.

This script should be run after starting the services to ensure
the S3 bucket is created and ready to use.
"""
import logging

from core.storage.s3_service import S3Service

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_s3():
    """Initialize S3 storage."""
    logger.info("Initializing S3 storage...")
    
    s3_service = S3Service()
    
    # Create bucket if it doesn't exist
    if s3_service.create_bucket_if_not_exists():
        logger.info(f"Bucket '{s3_service.bucket_name}' is ready")
    else:
        logger.error("Failed to create bucket")
        return False
    
    # Create initial folder structure
    folders = [
        "contracts/",
        "uploads/",
        "temp/",
        "exports/",
    ]
    
    for folder in folders:
        # Create empty object to represent folder
        s3_service.upload_bytes(
            b"",
            folder,
            content_type="application/x-directory"
        )
        logger.info(f"Created folder: {folder}")
    
    logger.info("S3 initialization complete!")
    return True


if __name__ == "__main__":
    init_s3()

