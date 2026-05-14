import json


def is_enabled_toggle(env_var: str, default: str = "1") -> bool:
    """Return whether an environment-driven toggle is enabled."""
    import os

    raw = os.getenv(env_var, default).strip().lower()
    return raw not in {"0", "false", "off", "no"}


def emit_event(op: str, status: str, elapsed_ms: float, enabled: bool = True, **fields):
    """Emit one structured JSON event line when enabled."""
    if not enabled:
        return

    event = {
        "op": op,
        "status": status,
        "elapsed_ms": round(elapsed_ms, 3),
    }
    event.update(fields)
    print(json.dumps(event, sort_keys=True))
