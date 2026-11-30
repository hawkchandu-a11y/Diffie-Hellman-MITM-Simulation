
from key_exchange import (
    generate_key_pair,
    generate_shared_secret
)

print("\n===== MITM ATTACK SIMULATION =====\n")

# Alice and Bob generate their key pairs
alice_private, alice_public = generate_key_pair()
bob_private, bob_public = generate_key_pair()

# Attacker generates two key pairs
attacker_private_1, attacker_public_1 = generate_key_pair()
attacker_private_2, attacker_public_2 = generate_key_pair()

# Attacker intercepts and replaces public keys
# Alice thinks she is communicating with Bob
alice_secret = generate_shared_secret(
    alice_private,
    attacker_public_1
)

# Attacker establishes a separate key with Alice
attacker_secret_1 = generate_shared_secret(
    attacker_private_1,
    alice_public
)

# Bob thinks he is communicating with Alice
bob_secret = generate_shared_secret(
    bob_private,
    attacker_public_2
)

# Attacker establishes another key with Bob
attacker_secret_2 = generate_shared_secret(
    attacker_private_2,
    bob_public
)

print("Alice Shared Key == Attacker Key 1:",
      alice_secret == attacker_secret_1)

print("Bob Shared Key == Attacker Key 2:",
      bob_secret == attacker_secret_2)

print("Alice Key == Bob Key:",
      alice_secret == bob_secret)

print("\nMITM Attack Successful!")
print("Attacker can establish separate encrypted sessions.")
