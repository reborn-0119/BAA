import hashlib
import time

class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.timestamp = time.time()
        self.nonce = 0
        self.hash = self.mine_block()

    def calculate_hash(self):
        text = str(self.index) + str(self.data) + str(self.prev_hash) + str(self.timestamp) + str(self.nonce)
        return hashlib.sha256(text.encode()).hexdigest()

    def mine_block(self, difficulty=4):
        target = "0" * difficulty
        while True:
            current_hash = self.calculate_hash()
            if current_hash[:difficulty] == target:
                return current_hash
            self.nonce += 1


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        last_block = self.get_last_block()
        new_block = Block(len(self.chain), data, last_block.hash)
        self.chain.append(new_block)

    def display_chain(self):
        for block in self.chain:
            print("Block No:", block.index)
            print("Data:", block.data)
            print("Previous Hash:", block.prev_hash)
            print("Nonce:", block.nonce)
            print("Hash:", block.hash)
            print("-" * 40)


# Example usage
bc = Blockchain()
bc.add_block("First transaction")
bc.add_block("Second transaction")
bc.display_chain()