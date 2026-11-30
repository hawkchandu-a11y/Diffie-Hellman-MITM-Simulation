
from cryptography.hazmat.primitives.asymmetric import (
    x25519,
    ed25519
)
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Alice and Bob's trusted identity keys
alice_identity = ed25519.Ed25519PrivateKey.generate()
bob_identity = ed25519.Ed25519PrivateKey.generate()

# Ephemeral X25519 key pairs
alice_private = x25519.X25519PrivateKey.generate()
bob_private = x25519.X25519PrivateKey.generate()

alice_public = alice_private.public_key()
bob_public = bob_private.public_key()

# Serialize public keys
alice_public_bytes = alice_public.public_bytes(
    serialization.Encoding.Raw,
    serialization.PublicFormat.Raw
)

bob_public_bytes = bob_public.public_bytes(
    serialization.Encoding.Raw,
    serialization.PublicFormat.Raw
)

# Digital signatures
alice_signature = alice_identity.sign(alice_public_bytes)
bob_signature = bob_identity.sign(bob_public_bytes)

print("\n===== AUTHENTICATED KEY EXCHANGE =====")

# Verify Alice's public key
bob_identity_verification = alice_identity.public_key()

try:
    bob_identity_verification.verify(
        alice_signature,
        alice_public_bytes
    )
    print("Alice Authentication: SUCCESS")
except Exception:
    print("Alice Authentication: FAILED")

# Verify Bob's public key
try:
    bob_identity.public_key().verify(
        bob_signature,
        bob_public_bytes
    )
    print("Bob Authentication: SUCCESS")
except Exception:
    print("Bob Authentication: FAILED")

# MITM attempts to replace Alice's public key
attacker_private = x25519.X25519PrivateKey.generate()

attacker_public_bytes = attacker_private.public_key().public_bytes(
    serialization.Encoding.Raw,
    serialization.PublicFormat.Raw
)

print("\n===== MITM PREVENTION TEST =====")

try:
    bob_identity_verification.verify(
        alice_signature,
        attacker_public_bytes
    )
    print("MITM NOT DETECTED")
except Exception:
    print("MITM DETECTED!")
    print("Authentication FAILED: Public key was modified.")

# Generate shared secret
alice_secret = alice_private.exchange(bob_public)
bob_secret = bob_private.exchange(alice_public)

def derive_key(secret):
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b"DH-MITM-Simulation"
    ).derive(secret)

alice_key = derive_key(alice_secret)
bob_key = derive_key(bob_secret)

print("\nShared Keys Match:", alice_key == bob_key)
