import hashlib
import json
from datetime import datetime

class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.timestamp = str(datetime.now())
        self.prev_hash = prev_hash
        self.hash = self.get_hash()

    def get_hash(self):
        block_data = {
            "index": self.index,
            "data": self.data,
            "timestamp": self.timestamp,
            "prev_hash": self.prev_hash
        }
        block_string = json.dumps(block_data, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def add_block(self, data):
        last_block = self.chain[-1]
        new_block = Block(len(self.chain), data, last_block.hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.get_hash():
                return False

            if current.prev_hash != previous.hash:
                return False

        return True

# Create blockchain with 5 nodes
bc = Blockchain()
bc.add_block("Block 1 Data")
bc.add_block("Block 2 Data")
bc.add_block("Block 3 Data")
bc.add_block("Block 4 Data")

# Check validity
if bc.is_chain_valid():
    print("Blockchain is valid")
else:
    print("Blockchain is invalid")