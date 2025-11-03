"""
Initialize vector store with sample data
"""

import sys
import os
import asyncio
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.retrieval import RetrievalEngine
from utils.storage import list_text_objects, get_text_object
import os

# Sample runbooks and incident reports
SAMPLE_DOCUMENTS = [
    {
        "content": """
        Runbook: High CPU Utilization
        Symptoms: CPU usage exceeds 80% for more than 5 minutes
        Common Causes:
        1. Memory leaks causing garbage collection spikes
        2. Inefficient database queries
        3. Missing connection pool limits
        4. Background job processing overload
        
        Remediation Steps:
        1. Check application logs for errors
        2. Review database query performance
        3. Scale horizontally by adding more instances
        4. Investigate memory usage patterns
        5. Consider upgrading instance types if consistently high
        """,
        "source": "runbooks/high_cpu_utilization.md",
        "metadata": {"category": "performance", "severity": "high"}
    },
    {
        "content": """
        Incident Report: Error Log Spike - Service A
        Date: 2024-01-15
        Duration: 2 hours
        
        Symptoms:
        - Error rate increased from 0.1% to 15%
        - Primary errors: 500 Internal Server Error
        - Affected endpoint: /api/v1/users
        
        Root Cause:
        Database connection pool exhausted due to unclosed connections
        in new feature deployment.
        
        Resolution:
        - Rolled back deployment
        - Fixed connection handling
        - Added connection pool monitoring
        - Redeployed with fix
        
        Prevention:
        - Mandatory connection pool size review in PR process
        - Automated alerts for connection pool usage > 80%
        """,
        "source": "incidents/2024-01-15_service_a_errors.md",
        "metadata": {"category": "errors", "severity": "critical"}
    },
    {
        "content": """
        Runbook: Memory Pressure Issues
        Symptoms: 
        - High memory usage (>90%)
        - Frequent garbage collection
        - OOM (Out of Memory) kills
        
        Investigation:
        1. Check for memory leaks using heap dumps
        2. Review recent code changes
        3. Monitor memory allocation patterns
        4. Check for unbounded data structures
        
        Immediate Actions:
        1. Restart affected service (if safe)
        2. Scale up instance memory
        3. Enable aggressive garbage collection
        4. Route traffic away from affected instances
        
        Long-term Fixes:
        1. Fix memory leaks in application code
        2. Optimize data structures
        3. Implement memory limits per request
        4. Add memory monitoring alerts
        """,
        "source": "runbooks/memory_pressure.md",
        "metadata": {"category": "performance", "severity": "high"}
    },
    {
        "content": """
        Error Code Documentation: HTTP 500 Internal Server Error
        
        Meaning: The server encountered an unexpected condition that prevented
        it from fulfilling the request.
        
        Common Causes:
        1. Application code exceptions (unhandled)
        2. Database connection failures
        3. External API timeouts
        4. Configuration errors
        5. Resource exhaustion
        
        Troubleshooting:
        1. Check application logs for stack traces
        2. Verify database connectivity
        3. Check external service status
        4. Review recent deployments
        5. Check system resources (CPU, memory, disk)
        
        When occurring in spikes:
        - Likely infrastructure issue (database, cache)
        - Check for cascading failures
        - Review load balancer health checks
        """,
        "source": "docs/error_codes/http_500.md",
        "metadata": {"category": "errors", "severity": "high"}
    },
    {
        "content": """
        Runbook: Service Degradation
        Symptoms:
        - Increased response times
        - Higher latency
        - Timeout errors
        
        Quick Checks:
        1. CPU utilization
        2. Memory usage
        3. Network latency
        4. Database query performance
        5. Cache hit rates
        
        Diagnostic Commands:
        - Check service metrics: aws cloudwatch get-metric-statistics
        - Query logs: aws logs filter-log-events
        - Check database: SELECT * FROM pg_stat_activity
        
        Resolution Strategy:
        1. Identify bottleneck
        2. Apply quick fix if available
        3. Scale resources if needed
        4. Investigate root cause for permanent fix
        """,
        "source": "runbooks/service_degradation.md",
        "metadata": {"category": "performance", "severity": "medium"}
    },
    {
        "content": """
        Incident Report: Configuration Drift
        Date: 2024-02-10
        
        Issue: Service configuration changed without deployment, causing
        authentication failures.
        
        Symptoms:
        - 403 Forbidden errors for valid users
        - Authentication service returning unexpected responses
        
        Root Cause:
        Environment variable was modified in AWS console, breaking
        JWT token validation.
        
        Resolution:
        - Restored correct configuration value
        - Implemented configuration change approval process
        - Added configuration drift detection
        
        Lessons Learned:
        - Never modify production configs directly
        - Use infrastructure as code (IaC)
        - Implement configuration audit logging
        """,
        "source": "incidents/2024-02-10_config_drift.md",
        "metadata": {"category": "configuration", "severity": "high"}
    },
    {
        "content": """
        Cloud Metrics Dashboard Guide
        
        Key Metrics to Monitor:
        1. CPU Utilization - Alert if > 80% for 5 min
        2. Memory Usage - Alert if > 90%
        3. Request Rate - Track spikes
        4. Error Rate - Alert if > 1%
        5. Response Time (p95) - Alert if > 1s
        6. Database Connections - Alert if > 80% of pool
        
        AWS CloudWatch Alarms:
        - CPUUtilization > 80
        - NetworkIn > threshold
        - HTTPCode_Target_5XX_Count > 10
        
        Interpretation:
        - Sudden spikes: Usually traffic or code issue
        - Gradual increases: Resource exhaustion or leak
        - Correlated metrics: Look for root cause in related services
        """,
        "source": "docs/cloudwatch_metrics.md",
        "metadata": {"category": "monitoring", "severity": "info"}
    }
]


async def main():
    """Initialize vector store with sample documents and optional S3 content"""
    print("Initializing OpsAgent vector store...")

    retrieval_engine = RetrievalEngine()

    # 1) Add local sample documents
    print(f"Adding {len(SAMPLE_DOCUMENTS)} local documents...")
    for i, doc in enumerate(SAMPLE_DOCUMENTS, 1):
        print(f"  [{i}/{len(SAMPLE_DOCUMENTS)}] Adding: {doc['source']}")
        await retrieval_engine.add_document(
            content=doc["content"],
            source=doc["source"],
            metadata=doc.get("metadata", {})
        )

    # 2) Optionally ingest from S3 bucket
    bucket = os.getenv("S3_BUCKET")
    prefix = os.getenv("S3_PREFIX", "")
    if bucket:
        print(f"\nScanning S3 bucket '{bucket}' for documents (prefix='{prefix}')...")
        keys = list_text_objects(bucket, prefix)
        print(f"Found {len(keys)} S3 objects")
        for idx, key in enumerate(keys, 1):
            content = get_text_object(bucket, key)
            if content:
                print(f"  [{idx}/{len(keys)}] Adding S3 object: {key}")
                await retrieval_engine.add_document(
                    content=content,
                    source=f"s3://{bucket}/{key}",
                    metadata={"bucket": bucket, "key": key}
                )
            else:
                print(f"  Skipped (empty): {key}")

    print("\n✅ Vector store initialized successfully!")
    print(f"Total documents: {len(retrieval_engine.documents)}")
    print(f"Index size: {retrieval_engine.index.ntotal if retrieval_engine.index else 0}")


if __name__ == "__main__":
    asyncio.run(main())

