from flask import request
from flask.sessions import SecureCookieSessionInterface


class WorkerSessionInterface(SecureCookieSessionInterface):
    def get_signing_serializer(self, app):
        env = request.environ["workers.env"]
        secret = getattr(env, "EVALORA_SECRET", None)

        if not secret or len(str(secret)) < 32:
            raise RuntimeError("Worker session secret is missing or invalid")

        from itsdangerous import URLSafeTimedSerializer

        return URLSafeTimedSerializer(
            str(secret),
            salt=self.salt,
            serializer=self.serializer,
            signer_kwargs={
                "key_derivation": self.key_derivation,
                "digest_method": self.digest_method
            }
        )
