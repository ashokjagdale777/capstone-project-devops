from fastapi import FastAPI  # Import FastAPI class
from routers import metrics, aws

app = FastAPI(
    title="Internal DevOps Utilities API",
    description="This is an Internal API for utilities App for Monitoring, Metrics, AWS Usage, Log Analysis, etc.",
    version="1.0.0",
    doc_url="/docs",
    redoc_url="/redoc"
)

@app.get("/") 
def hello():
    """
    This is a Hello API , Just for Testing.    
    """
    return {"message" : "Hello, Dosto..!, This is DevOps Utilities API"}

app.include_router(metrics.router)
app.include_router(aws.router, prefix="/aws")