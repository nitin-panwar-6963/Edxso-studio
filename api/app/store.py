import json
import os
import redis

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
DEFAULT_CREDITS = int(os.getenv("DEFAULT_CREDITS", "10"))

r = redis.Redis.from_url(REDIS_URL, decode_responses=True)


def _user_key(user_id: str) -> str:
    return f"user:{user_id}:wallet"


def _job_key(job_id: str) -> str:
    return f"job:{job_id}"


def _idem_key(user_id: str, idem_key: str) -> str:
    return f"idem:{user_id}:{idem_key}"


def _default_wallet() -> dict:
    return {"available": DEFAULT_CREDITS, "reserved": 0, "spent": 0}


def _load_wallet(raw: str | None) -> dict:
    if not raw:
        return _default_wallet()
    return json.loads(raw)


def ensure_wallet(user_id: str) -> dict:
    key = _user_key(user_id)
    raw = r.get(key)
    if raw is None:
        data = _default_wallet()
        r.set(key, json.dumps(data))
        return data
    return json.loads(raw)


def reserve_credits(user_id: str, amount: int) -> tuple[bool, dict]:
    key = _user_key(user_id)
    with r.pipeline() as pipe:
        while True:
            try:
                pipe.watch(key)
                wallet = _load_wallet(pipe.get(key))
                if wallet["available"] < amount:
                    pipe.unwatch()
                    return False, wallet
                wallet["available"] -= amount
                wallet["reserved"] += amount
                pipe.multi()
                pipe.set(key, json.dumps(wallet))
                pipe.execute()
                return True, wallet
            except redis.WatchError:
                continue


def finalize_credits(user_id: str, amount: int, job_id: str) -> None:
    ledger_key = f"ledger:finalized:{job_id}"
    if not r.set(ledger_key, "1", nx=True):
        return
    key = _user_key(user_id)
    with r.pipeline() as pipe:
        while True:
            try:
                pipe.watch(key)
                wallet = _load_wallet(pipe.get(key))
                wallet["reserved"] = max(0, wallet["reserved"] - amount)
                wallet["spent"] += amount
                pipe.multi()
                pipe.set(key, json.dumps(wallet))
                pipe.execute()
                return
            except redis.WatchError:
                continue


def refund_credits(user_id: str, amount: int, job_id: str) -> None:
    ledger_key = f"ledger:refunded:{job_id}"
    if not r.set(ledger_key, "1", nx=True):
        return
    key = _user_key(user_id)
    with r.pipeline() as pipe:
        while True:
            try:
                pipe.watch(key)
                wallet = _load_wallet(pipe.get(key))
                wallet["reserved"] = max(0, wallet["reserved"] - amount)
                wallet["available"] += amount
                pipe.multi()
                pipe.set(key, json.dumps(wallet))
                pipe.execute()
                return
            except redis.WatchError:
                continue


def save_job(job: dict) -> None:
    r.set(_job_key(job["job_id"]), json.dumps(job))


def get_job(job_id: str) -> dict | None:
    raw = r.get(_job_key(job_id))
    return json.loads(raw) if raw else None


def get_idempotent_job(user_id: str, idem_key: str) -> str | None:
    return r.get(_idem_key(user_id, idem_key))


def set_idempotent_job(user_id: str, idem_key: str, job_id: str) -> None:
    r.set(_idem_key(user_id, idem_key), job_id, ex=86400)
