import os
import uuid
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel, Field
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from rq import Queue, Retry

from app.store import (
    ensure_wallet,
    get_idempotent_job,
    get_job,
    r as redis_client,
    refund_credits,
    reserve_credits,
    save_job,
    set_idempotent_job,
)
from app.telemetry import JOB_EVENTS, logger, logging_middleware
from app.worker_jobs import generate_video_job

JOB_COST_CREDITS = int(os.getenv("JOB_COST_CREDITS", "2"))
MAX_RETRIES = int(os.getenv("JOB_MAX_RETRIES", "2"))

app = FastAPI(title="EDXSO Video Studio API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:100",
        "http://127.0.0.1:100",
        "http://localhost:8080",
        "http://127.0.0.1:8080",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(logging_middleware)

queue = Queue("video_jobs", connection=redis_client)


class GenerateRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=64)
    product_name: str = Field(min_length=1, max_length=120)
    force_fail_once: bool = False


@app.get("/health")
def health():
    return {"status": "ok", "queue_length": len(queue)}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/api/wallet/{user_id}")
def wallet_status(user_id: str):
    return {"user_id": user_id, "wallet": ensure_wallet(user_id)}


@app.post("/api/generate", status_code=202)
def create_job(
    payload: GenerateRequest,
    request: Request,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    req_id = request.state.request_id

    if idempotency_key:
        existing_id = get_idempotent_job(payload.user_id, idempotency_key)
        if existing_id:
            existing_job = get_job(existing_id)
            if existing_job:
                return {
                    "job_id": existing_id,
                    "status": existing_job["status"],
                    "idempotent_replay": True,
                }

    ok, wallet = reserve_credits(payload.user_id, JOB_COST_CREDITS)
    if not ok:
        raise HTTPException(status_code=402, detail={"error": "insufficient_credits", "wallet": wallet})

    job_id = str(uuid.uuid4())
    job = {
        "job_id": job_id,
        "request_id": req_id,
        "user_id": payload.user_id,
        "product_name": payload.product_name,
        "cost_credits": JOB_COST_CREDITS,
        "force_fail_once": payload.force_fail_once,
        "status": "queued",
        "attempt": 0,
        "video_url": None,
        "error": None,
    }
    save_job(job)
    if idempotency_key:
        set_idempotent_job(payload.user_id, idempotency_key, job_id)

    try:
        queue.enqueue(
            generate_video_job,
            job_id,
            retry=Retry(max=MAX_RETRIES, interval=[5, 15]),
            job_id=job_id,
        )
    except Exception: # noqa: BLE001 — refund reserved credits on any enqueue failure
        refund_credits(payload.user_id, JOB_COST_CREDITS, job_id)
        job["status"] = "failed"
        job["error"] = "enqueue_failed_refunded"
        save_job(job)
        logger.error(
            "job_enqueue_failed_refunded",
            extra={"request_id": req_id, "job_id": job_id, "user_id": payload.user_id},
        )
        raise HTTPException(status_code=503, detail="queue_unavailable_refunded")

    JOB_EVENTS.labels("queued").inc()
    logger.info("job_queued", extra={"request_id": req_id, "job_id": job_id, "user_id": payload.user_id})
    return {"job_id": job_id, "status": "queued", "reserved_credits": JOB_COST_CREDITS}


@app.get("/api/jobs/{job_id}")
def job_status(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="job_not_found")
    return job
