from itsdangerous import URLSafeTimedSerializer
from flask import current_app


def _serializer() -> URLSafeTimedSerializer:
    secret = current_app.config["SECRET_KEY"]
    return URLSafeTimedSerializer(secret_key=secret)


def generate_token(data: str, salt: str) -> str:
    return _serializer().dumps(data, salt=salt)


def verify_token(token: str, salt: str, max_age: int):
    return _serializer().loads(token, salt=salt, max_age=max_age)
