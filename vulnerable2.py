import os
import hashlib

password = "admin123"

def run(cmd):
    os.system(cmd)
def hash_pass(p):
    return hashlib.md5(p.encode()).hexdigest()
