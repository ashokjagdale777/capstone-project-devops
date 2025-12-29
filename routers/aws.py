from fastapi import APIRouter, HTTPException
from services.aws_service import get_bucket_ino

router = APIRouter()


@router.get("/s3", status_code=200)
def get_buckets():

    try:
        """API endpoint to get S3 bucket information."""
        bucket_info = get_bucket_ino()
        return bucket_info
    except:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.get("/ec2", status_code=200)
def get_instances():

    try:                
        """API endpoint to get EC2 instance information."""
        return {"message": "EC2 Utilities in progress..."}
    except:
        raise HTTPException(status_code=500, detail="Internal server Error")
