# S3 Storage Setup

This project uses S3-compatible object storage for file management. For local development, we use MinIO (an S3-compatible server), and for production, you can use AWS S3 or any other S3-compatible service.

## Local Development (MinIO)

MinIO is automatically started when you run `docker-compose up`.

### Environment Variables

Add these to your `.env` file:

```env
# S3/Object Storage - Local Development (MinIO)
S3_ENDPOINT_URL=http://localhost:9000
S3_ACCESS_KEY_ID=minioadmin
S3_SECRET_ACCESS_KEY=minioadmin
S3_REGION=us-east-1
S3_BUCKET_NAME=contract-ai
S3_USE_SSL=false
```

### Initialize S3 Bucket

After starting the services, initialize the S3 bucket:

```bash
make init-s3
```

This will:
- Create the bucket if it doesn't exist
- Set up the initial folder structure (contracts/, uploads/, temp/, exports/)

### Access MinIO Console

- URL: http://localhost:9001
- Username: `minioadmin`
- Password: `minioadmin`

## Production (AWS S3)

### Environment Variables

For AWS S3, update your `.env` file with:

```env
# S3/Object Storage - AWS S3 Production
# Leave S3_ENDPOINT_URL empty for AWS S3
S3_ENDPOINT_URL=
S3_ACCESS_KEY_ID=your-aws-access-key-id
S3_SECRET_ACCESS_KEY=your-aws-secret-access-key
S3_REGION=us-east-1
S3_BUCKET_NAME=your-bucket-name
S3_USE_SSL=true
```

### AWS IAM Permissions

Your IAM user/role needs the following permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:DeleteObject",
        "s3:ListBucket",
        "s3:HeadObject",
        "s3:CreateBucket"
      ],
      "Resource": [
        "arn:aws:s3:::your-bucket-name",
        "arn:aws:s3:::your-bucket-name/*"
      ]
    }
  ]
}
```

### Create S3 Bucket

You can either:

1. Create the bucket manually in AWS Console
2. Run the initialization script (requires appropriate permissions):

```bash
python scripts/init_s3.py
```

## Using S3 Service

### In Your Code

```python
from core.storage.s3_service import S3Service

# Initialize service
s3_service = S3Service()

# Upload a file
with open("contract.pdf", "rb") as f:
    s3_service.upload_file(
        f,
        "contracts/contract-001.pdf",
        content_type="application/pdf",
        metadata={"client": "acme-corp"}
    )

# Download a file
file_data = s3_service.download_file("contracts/contract-001.pdf")

# Get presigned URL (temporary public access)
url = s3_service.get_presigned_url("contracts/contract-001.pdf", expiration=3600)

# List files
files = s3_service.list_files(prefix="contracts/")

# Delete a file
s3_service.delete_file("contracts/contract-001.pdf")
```

### Via API

The API includes storage endpoints:

**Upload File:**
```bash
curl -X POST "http://localhost:8000/storage/upload" \
  -F "file=@contract.pdf"
```

**Get Presigned URL:**
```bash
curl "http://localhost:8000/storage/presigned-url/contracts/contract-001.pdf"
```

**List Files:**
```bash
curl "http://localhost:8000/storage/list?prefix=contracts/"
```

**Delete File:**
```bash
curl -X DELETE "http://localhost:8000/storage/contracts/contract-001.pdf"
```

## Folder Structure

The following folder structure is created by default:

```
contract-ai/
├── contracts/     # Legal contract files
├── uploads/       # User uploads
├── temp/          # Temporary files
└── exports/       # Generated exports
```

## Troubleshooting

### Cannot connect to MinIO

1. Check if MinIO container is running:
   ```bash
   docker ps | grep minio
   ```

2. Check MinIO logs:
   ```bash
   docker logs contract_ai_minio
   ```

3. Verify environment variables are set correctly

### AWS S3 Access Denied

1. Verify IAM credentials are correct
2. Check IAM user has required permissions
3. Verify bucket name and region are correct
4. Ensure bucket exists or you have CreateBucket permission

### File Upload Fails

1. Check bucket exists (run `make init-s3`)
2. Verify credentials and permissions
3. Check file size limits
4. Review application logs for detailed error messages

## Best Practices

1. **Use Presigned URLs** for client-side uploads/downloads to avoid proxying large files through your API
2. **Set Expiration** on presigned URLs (default: 1 hour)
3. **Use Metadata** to store additional file information
4. **Organize Files** using prefixes (folders) for better management
5. **Enable Versioning** in production to prevent accidental deletions
6. **Set Lifecycle Policies** to automatically delete old temporary files
7. **Enable Encryption** at rest for sensitive documents
8. **Use CloudFront/CDN** for frequently accessed public files

## Security Considerations

- Never commit AWS credentials to version control
- Use IAM roles when running on AWS (EC2, ECS, Lambda)
- Implement proper access controls at the application level
- Use presigned URLs with short expiration times
- Enable S3 bucket logging for audit trails
- Consider enabling S3 Object Lock for compliance requirements

