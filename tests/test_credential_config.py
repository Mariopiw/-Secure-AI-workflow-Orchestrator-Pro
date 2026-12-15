import secrets

import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_reject_weak_signing_secret():
    with pytest.raises(ValidationError, match="unique random credential"):
        Settings(jwt_secret="change-me")


def test_reject_demo_database_password():
    with pytest.raises(ValidationError, match="database password"):
        Settings(database_url="postgresql+psycopg://workflow:workflow@db:5432/workflow")


def test_accept_generated_credentials():
    secret = secrets.token_hex(32)
    assert Settings(jwt_secret=secret).jwt_secret == secret


def test_reject_empty_bootstrap_password():
    with pytest.raises(ValidationError, match="unique random credential"):
        Settings(bootstrap_submitter_password="")
