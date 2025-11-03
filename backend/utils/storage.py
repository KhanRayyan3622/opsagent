"""
S3 Storage Utilities for OpsAgent
"""

import os
import logging
from typing import List, Tuple

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

logger = logging.getLogger(__name__)


def get_s3_client():
    region = os.getenv("AWS_REGION", "us-east-1")
    return boto3.client("s3", region_name=region)


def list_text_objects(bucket: str, prefix: str = "") -> List[str]:
    try:
        s3 = get_s3_client()
        keys: List[str] = []
        continuation_token = None
        while True:
            params = {"Bucket": bucket, "Prefix": prefix}
            if continuation_token:
                params["ContinuationToken"] = continuation_token
            resp = s3.list_objects_v2(**params)
            for obj in resp.get("Contents", []):
                key = obj.get("Key", "")
                if key.endswith((".md", ".txt", ".log", ".json")):
                    keys.append(key)
            if resp.get("IsTruncated"):
                continuation_token = resp.get("NextContinuationToken")
            else:
                break
        return keys
    except (ClientError, NoCredentialsError) as e:
        logger.error(f"S3 list error: {e}")
        return []


def get_text_object(bucket: str, key: str) -> str:
    try:
        s3 = get_s3_client()
        obj = s3.get_object(Bucket=bucket, Key=key)
        data = obj["Body"].read()
        try:
            return data.decode("utf-8")
        except Exception:
            return data.decode("latin-1", errors="ignore")
    except (ClientError, NoCredentialsError) as e:
        logger.error(f"S3 get error for {key}: {e}")
        return ""


def put_text_object(bucket: str, key: str, content: str) -> bool:
    try:
        s3 = get_s3_client()
        s3.put_object(Bucket=bucket, Key=key, Body=content.encode("utf-8"), ContentType="text/plain")
        return True
    except (ClientError, NoCredentialsError) as e:
        logger.error(f"S3 put error for {key}: {e}")
        return False


