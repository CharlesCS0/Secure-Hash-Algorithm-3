#sha3-224

import hashlib
#imports hashing library for python

test = b"Hello World"
#stores data in bytes

result = hashlib.sha3_224(test, usedforsecurity=True)
#creates sha3-224 of the test data

print(result.hexdigest())
#prints the hash