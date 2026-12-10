#sha3-384

import hashlib
#imports hashing library for python

test = b"Hello World"
#stores data in bytes

result = hashlib.sha3_384(test, usedforsecurity=True)
#creates sha3-384 of the test data

print(result.hexdigest())
#prints the hash