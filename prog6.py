import hashlib
import json
from datetime import datetime

class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.transactions = transactions
        self.timestamp = str(datetime.now())
        self.previous_hash = previous_hash
        self.hash = self.generate_hash()

    def generate_hash(self):
        data = {
            "index": self.index,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash
        }
        block_string = json.dumps(data, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, ["Genesis Block"], "0")

    def add_block(self, transactions):
        previous_block = self.chain[-1]
        new_block = Block(len(self.chain), transactions, previous_block.hash)
        self.chain.append(new_block)

    def display_chain(self):
        for block in self.chain:
            print("Block Index:", block.index)
            print("Transactions:", block.transactions)
            print("Time of Creation:", block.timestamp)
            print("Previous Hash:", block.previous_hash)
            print("Block Hash:", block.hash)
            print("-" * 40)

# Example usage
bc = Blockchain()
bc.add_block(["Alice sends 10 BTC to Bob", "Bob sends 5 BTC to Carol"])
bc.add_block(["Carol sends 2 BTC to David"])

bc.display_chain()