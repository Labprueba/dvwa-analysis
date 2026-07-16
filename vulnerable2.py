import os
import hashlib

password = "admin123"
api_key = "sk-1234567890abcdef"
AWS_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE"

def run(cmd):
    os.system(cmd)

def hash_pass(p):
    return hashlib.md5(p.encode()).hexdigest()
