"""Unit tests for S3 service."""
from io import BytesIO
from unittest.mock import MagicMock, patch

import pytest

from core.storage.s3_service import S3Service


@pytest.fixture
def mock_s3_client():
    """Mock boto3 S3 client."""
    with patch("boto3.client") as mock_client:
        yield mock_client.return_value


@pytest.fixture
def s3_service(mock_s3_client):
    """S3 service with mocked client."""
    with patch("core.storage.s3_service.boto3.client", return_value=mock_s3_client):
        service = S3Service()
        service.client = mock_s3_client
        return service


def test_upload_file(s3_service, mock_s3_client):
    """Test file upload."""
    # Arrange
    file_obj = BytesIO(b"test data")
    key = "test/file.txt"
    
    # Act
    result = s3_service.upload_file(file_obj, key)
    
    # Assert
    assert result is True
    mock_s3_client.upload_fileobj.assert_called_once()


def test_download_file(s3_service, mock_s3_client):
    """Test file download."""
    # Arrange
    key = "test/file.txt"
    expected_data = b"test data"
    
    def mock_download(bucket, key, file_obj):
        file_obj.write(expected_data)
    
    mock_s3_client.download_fileobj.side_effect = mock_download
    
    # Act
    result = s3_service.download_file(key)
    
    # Assert
    assert result == expected_data
    mock_s3_client.download_fileobj.assert_called_once()


def test_delete_file(s3_service, mock_s3_client):
    """Test file deletion."""
    # Arrange
    key = "test/file.txt"
    
    # Act
    result = s3_service.delete_file(key)
    
    # Assert
    assert result is True
    mock_s3_client.delete_object.assert_called_once_with(
        Bucket=s3_service.bucket_name,
        Key=key
    )


def test_file_exists(s3_service, mock_s3_client):
    """Test checking if file exists."""
    # Arrange
    key = "test/file.txt"
    
    # Act
    result = s3_service.file_exists(key)
    
    # Assert
    assert result is True
    mock_s3_client.head_object.assert_called_once_with(
        Bucket=s3_service.bucket_name,
        Key=key
    )


def test_list_files(s3_service, mock_s3_client):
    """Test listing files."""
    # Arrange
    prefix = "test/"
    mock_s3_client.list_objects_v2.return_value = {
        "Contents": [
            {"Key": "test/file1.txt"},
            {"Key": "test/file2.txt"},
        ]
    }
    
    # Act
    result = s3_service.list_files(prefix=prefix)
    
    # Assert
    assert len(result) == 2
    assert "test/file1.txt" in result
    assert "test/file2.txt" in result

