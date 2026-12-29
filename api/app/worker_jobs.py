import os
import random
import time
from rq import get_current_job
from app.store import finalize_credits, get_job, refund_credits, save_job
from app.telemetry import JOB_EVENTS, logger

SLEEP_MIN = int(os.getenv("JOB_SLEEP_MIN", "30"))
SLEEP_MAX = int(os.getenv("JOB_SLEEP_MAX", "90"))
MAX_RETRIES = int(os.getenv("JOB_MAX_RETRIES", "2"))


def generate_video_job(job_id: str) -> None:
    rq_job = get_current_job()
    attempt = 1
    if rq_job is not None:
        attempt = int(rq_job.meta.get("attempt", 0)) + 1
        rq_job.meta["attempt"] = attempt
        rq_job.save_meta()

    job = get_job(job_id)
    if not job or job["status"] == "completed":
        return

    job["status"] = "processing"
    job["attempt"] = attempt
    save_job(job)
    JOB_EVENTS.labels("started").inc()
    logger.info("job_started", extra={"job_id": job_id, "user_id": job["user_id"], "attempt": attempt})

    try:
        time.sleep(random.uniform(SLEEP_MIN, SLEEP_MAX))
        if job.get("force_fail_once") and attempt == 1:
            raise RuntimeError("Simulated transient renderer failure")

        finalize_credits(job["user_id"], job["cost_credits"], job_id)
        job["status"] = "completed"
        job["video_url"] = f"/mock-assets/{job_id}.mp4"
        job["error"] = None
        save_job(job)
        JOB_EVENTS.labels("completed").inc()
        logger.info("job_completed", extra={"job_id": job_id, "user_id": job["user_id"], "attempt": attempt})
    except Exception as exc:
        logger.error(
            "job_failed_attempt",
            extra={"job_id": job_id, "user_id": job["user_id"], "attempt": attempt, "error": str(exc)},
        )
        if attempt <= MAX_RETRIES:
            job["status"] = "retrying"
            job["error"] = str(exc)
            save_job(job)
            JOB_EVENTS.labels("retry_scheduled").inc()
            raise

        refund_credits(job["user_id"], job["cost_credits"], job_id)
        job["status"] = "failed"
        job["error"] = str(exc)
        save_job(job)
        JOB_EVENTS.labels("failed_refunded").inc()
        logger.info("job_refunded", extra={"job_id": job_id, "user_id": job["user_id"], "attempt": attempt})
