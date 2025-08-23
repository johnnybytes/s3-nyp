#!/usr/bin/env python3
import boto3
from botocore.exceptions import ClientError
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ECS S3 configuration
ECS_ENDPOINT = "https://s3.nyp.org"  # e.g., This is the NYP S3 endpoint VIP 
ACCESS_KEY = "cornell_vna"  # ECS Object user's Access Key ID
SECRET_KEY = "xxxxxxxxxxxxxxxxxxxxxxxxxxx"  # Object user's Secret Access Key
BUCKET_NAME = "vna"  # Target bucket
NAMESPACE = "drt-ecs01-vna"  # ECS namespace (optional, depending on setup)

# Initialize S3 client for ECS
s3_client = boto3.client(
    "s3",
    endpoint_url=ECS_ENDPOINT,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY
)

def list_buckets():
    """List all buckets in the namespace."""
    try:
        response = s3_client.list_buckets()
        logger.info("Available buckets:")
        for bucket in response["Buckets"]:
            logger.info(f"  - {bucket['Name']}")
    except ClientError as e:
        logger.error(f"Error listing buckets: {e}")

def read_object(bucket_name, object_key):
    """Read an object from the specified bucket."""
    try:
        response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
        data = response["Body"].read().decode("utf-8")
        logger.info(f"Content of {object_key}:\n{data}")
        s3_client.download_file(Bucket='vna', Key='LibECS1/test.txt', Filename='test.txt')
        return data
    except ClientError as e:
        logger.error(f"Error reading object {object_key}: {e}")
        return None

def write_object(bucket_name, object_key, content):
    """Write content to an object in the specified bucket."""
    try:
        s3_client.put_object(Bucket=bucket_name, Key=object_key, Body=content)
        logger.info(f"Successfully wrote {object_key} to bucket {bucket_name}")
    except ClientError as e:
        logger.error(f"Error writing object {object_key}: {e}")

def main():
    # List all buckets
    list_buckets()
    
    # Example: Read an existing object and also download the object
    object_key = "LibECS1/test.txt"  # Replace with your object key
    read_object(BUCKET_NAME, object_key)
    
    # Example: Write a new object
    #new_object_key = "test_upload.txt"
    #content = "Hello, this is a test file uploaded to ECS!"
    #write_object(BUCKET_NAME, new_object_key, content)

if __name__ == "__main__":
    main()