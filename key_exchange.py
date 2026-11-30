
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import hashes

# Generate Diffie-Hellman parameters
parameters = dh.generate_parameters(generator=2, key_size=2048)

def generate_key_pair():
    private_key = parameters.generate_private_key()
    public_key = private_key.public_key()
    return private_key, public_key

def generate_shared_secret(private_key, peer_public_key):
    shared_key = private_key.exchange(peer_public_key)

    # Derive a fixed-length key using SHA-256
    digest = hashes.Hash(hashes.SHA256())
    digest.update(shared_key)

    return digest.finalize()

if __name__ == "__main__":
    alice_private, alice_public = generate_key_pair()
    bob_private, bob_public = generate_key_pair()

    alice_secret = generate_shared_secret(alice_private, bob_public)
    bob_secret = generate_shared_secret(bob_private, alice_public)

    print("Alice Shared Key:", alice_secret.hex())
    print("Bob Shared Key:  ", bob_secret.hex())
    print("Keys Match:", alice_secret == bob_secret)
