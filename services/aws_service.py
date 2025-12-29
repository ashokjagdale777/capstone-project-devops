import boto3
from datetime import datetime, timezone, timedelta
 

def get_bucket_ino():
    """Fetch S3 bucket information."""
    s3_client = boto3.client('s3')
    

    buckets = s3_client.list_buckets()['Buckets']
    current_date = datetime.now(timezone.utc).astimezone()
    current_datetime = datetime.now()
    print("Current Date:", current_date)
    old_buckets = []
    new_buckets = []
    for bucket in buckets:
        bucket_name = bucket['Name']
        creation_date = bucket['CreationDate'] # This is in UTC
        days_ago_90 = current_date - timedelta(days=90)
        if creation_date < days_ago_90:
            old_buckets.append(bucket_name)
        else:
            new_buckets.append(bucket_name)

    return {
        "total_buckets": len(buckets),
        "new_buckets": len(new_buckets),
        "old_buckets": len(old_buckets),
        "old_buckets_names": old_buckets,
        "new_buckets_names": new_buckets
    }