"""Storage/file upload router."""
from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from pydantic import BaseModel

from core.storage.s3_service import S3Service

router = APIRouter()


class UploadResponse(BaseModel):
    """Response model for file upload."""
    success: bool
    key: str
    message: str


class PresignedUrlResponse(BaseModel):
    """Response model for presigned URL."""
    url: str
    expires_in: int


def get_s3_service() -> S3Service:
    """Dependency to get S3 service."""
    service = S3Service()
    service.create_bucket_if_not_exists()
    return service


S3Svc = Annotated[S3Service, Depends(get_s3_service)]


@router.post("/upload", response_model=UploadResponse)
async def upload_file(
    file: UploadFile = File(...),
    s3: S3Svc = None,
):
    """Upload a file to S3 storage.
    
    Args:
        file: File to upload
        s3: S3 service dependency
        
    Returns:
        UploadResponse with upload status
    """
    try:
        # Generate a unique key for the file
        key = f"uploads/{file.filename}"
        
        # Upload to S3
        success = s3.upload_file(
            file.file,
            key,
            content_type=file.content_type,
            metadata={"original_filename": file.filename}
        )
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to upload file")
        
        return UploadResponse(
            success=True,
            key=key,
            message=f"File {file.filename} uploaded successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/download/{path:path}")
async def download_file(
    path: str,
    s3: S3Svc = None,
):
    """Download a file from S3 storage.
    
    Args:
        path: File path/key in S3
        s3: S3 service dependency
        
    Returns:
        File bytes
    """
    try:
        file_data = s3.download_file(path)
        
        if file_data is None:
            raise HTTPException(status_code=404, detail="File not found")
        
        return file_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/presigned-url/{path:path}", response_model=PresignedUrlResponse)
async def get_presigned_url(
    path: str,
    expiration: int = 3600,
    s3: S3Svc = None,
):
    """Get a presigned URL for temporary file access.
    
    Args:
        path: File path/key in S3
        expiration: URL expiration in seconds (default 1 hour)
        s3: S3 service dependency
        
    Returns:
        PresignedUrlResponse with temporary URL
    """
    try:
        url = s3.get_presigned_url(path, expiration=expiration)
        
        if url is None:
            raise HTTPException(status_code=404, detail="File not found or error generating URL")
        
        return PresignedUrlResponse(url=url, expires_in=expiration)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{path:path}")
async def delete_file(
    path: str,
    s3: S3Svc = None,
):
    """Delete a file from S3 storage.
    
    Args:
        path: File path/key in S3
        s3: S3 service dependency
        
    Returns:
        Success message
    """
    try:
        success = s3.delete_file(path)
        
        if not success:
            raise HTTPException(status_code=404, detail="File not found or error deleting")
        
        return {"success": True, "message": "File deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/list")
async def list_files(
    prefix: str = "",
    max_keys: int = 100,
    s3: S3Svc = None,
):
    """List files in S3 storage.
    
    Args:
        prefix: Optional prefix to filter files
        max_keys: Maximum number of files to return
        s3: S3 service dependency
        
    Returns:
        List of file keys
    """
    try:
        files = s3.list_files(prefix=prefix, max_keys=max_keys)
        return {"files": files, "count": len(files)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

