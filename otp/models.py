from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
import secrets
import hashlib

class OTP(models.Model):
    """
    One-Time Password for email or phone verification.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        null=True, blank=True, related_name="otps"
    )
    target = models.CharField(max_length=255)  # phone number or email
    hashed_code = models.CharField(max_length=128)
    salt = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    attempts = models.PositiveSmallIntegerField(default=0)
    used = models.BooleanField(default=False)

    class Meta:
        indexes = [
            models.Index(fields=["target"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"OTP for {self.target} (used={self.used})"

    def is_expired(self):
        return timezone.now() > self.expires_at

    def check_code(self, plain_code: str) -> bool:
        h = hashlib.sha256((plain_code + self.salt).encode()).hexdigest()
        return (not self.used) and (not self.is_expired()) and (h == self.hashed_code)

    @classmethod
    def create_otp(cls, target, user=None, ttl_seconds=300, length=6):
        """
        Creates an OTP and returns (otp_instance, plain_code)
        """
        code = ''.join(secrets.choice("0123456789") for _ in range(length))
        salt = secrets.token_hex(16)
        hashed = hashlib.sha256((code + salt).encode()).hexdigest()
        expires_at = timezone.now() + timedelta(seconds=ttl_seconds)
        otp = cls.objects.create(
            user=user,
            target=target,
            hashed_code=hashed,
            salt=salt,
            expires_at=expires_at,
        )
        return otp, code


# Create your models here.
