import os
import secrets

# Set before test modules import application settings; never use deployment credentials.
password = secrets.token_hex(32)
os.environ["DATABASE_URL"] = f"postgresql+psycopg://workflow:{password}@db:5432/workflow"
for name in (
    "JWT_SECRET",
    "WEBHOOK_SIGNING_SECRET",
    "BOOTSTRAP_SUBMITTER_PASSWORD",
    "BOOTSTRAP_APPROVER_PASSWORD",
    "BOOTSTRAP_OPERATOR_PASSWORD",
):
    os.environ[name] = secrets.token_hex(32)
