import hashlib
import random

def crack_this_md5(hash_to_crack):
    for _ in range(100000):
        candidate = str(random.randint(1000000000, 9999999999)).zfill(10)
        hashed = hashlib.md5(candidate.encode()).hexdigest()
        if hashed == hash_to_crack:
            return candidate
    return None

password = "1234567890"   # 10 siffror (placeholder)
md5_hash = hashlib.md5(password.encode()).hexdigest()
print(f"MD5: {md5_hash}")
