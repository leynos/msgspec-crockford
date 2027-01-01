"""Type stubs for the Rust extension module."""

import uuid

class CrockfordUUID:
    """UUID held as 16 raw bytes, rendered as Crockford Base32."""

    def __init__(self, value: str | bytes | uuid.UUID) -> None:
        """Build from a Crockford Base32 string, 16 bytes or a ``uuid.UUID``."""
    @property
    def bytes(self) -> bytes:
        """The UUID as 16 raw bytes."""
    @property
    def uuid(self) -> uuid.UUID:
        """The UUID as a ``uuid.UUID``."""
    def __bytes__(self) -> bytes:
        """Return the UUID as 16 raw bytes."""
    @classmethod
    def generate_v4(cls) -> CrockfordUUID:
        """Generate a random (version 4) UUID."""
    @classmethod
    def generate_v7(cls) -> CrockfordUUID:
        """Generate a time-ordered (version 7) UUID."""

def encode_crockford(b: bytes) -> str:
    """Encode 16 bytes as Crockford Base32."""

def decode_crockford(s: str) -> bytes:
    """Decode a Crockford Base32 string to 16 bytes."""
