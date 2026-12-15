"""Generate local credentials without printing or overwriting them."""
import os
import secrets
from pathlib import Path

target = Path(".env")
password = secrets.token_hex(32)
values = {
    "POSTGRES_PASSWORD": password,
    "DATABASE_URL": f"postgresql+psycopg://workflow:{password}@db:5432/workflow",
    "JWT_SECRET": secrets.token_hex(32),
    "WEBHOOK_SIGNING_SECRET": secrets.token_hex(32),
    "BOOTSTRAP_SUBMITTER_PASSWORD": secrets.token_hex(32),
    "BOOTSTRAP_APPROVER_PASSWORD": secrets.token_hex(32),
    "BOOTSTRAP_OPERATOR_PASSWORD": secrets.token_hex(32),
}
fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, "w") as stream:
    for name, value in values.items():
        stream.write(f"{name}={value}\n")
print("Created private .env. Existing files are never overwritten.")
