import hashlib
import json
import time
from datetime import datetime

class Block:
    def __init__(self, index, timestamp, document_hash, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.document_hash = document_hash
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """Calculate SHA-256 hash of the block"""
        block_data = {
            'index': self.index,
            'timestamp': self.timestamp,
            'document_hash': self.document_hash,
            'previous_hash': self.previous_hash,
            'nonce': self.nonce
        }
        block_string = json.dumps(block_data, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def proof_of_work(self, difficulty=2):
        """Simplified Proof-of-Work mechanism"""
        target = '0' * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        return self.hash


class Blockchain:
    def __init__(self, difficulty=2):
        self.chain = []
        self.difficulty = difficulty
        self.pending_documents = []
        # Create genesis block
        self.create_genesis_block()

    def create_genesis_block(self):
        """Create the first block in the blockchain"""
        genesis_block = Block(0, datetime.now().isoformat(), "genesis", "0")
        genesis_block.proof_of_work(self.difficulty)
        self.chain.append(genesis_block)

    def get_latest_block(self):
        """Return the last block in the chain"""
        return self.chain[-1]

    def add_block(self, document_hash):
        """Add a new block to the blockchain"""
        latest_block = self.get_latest_block()
        new_block = Block(
            index=len(self.chain),
            timestamp=datetime.now().isoformat(),
            document_hash=document_hash,
            previous_hash=latest_block.hash
        )
        new_block.proof_of_work(self.difficulty)
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self):
        """Validate the entire blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Verify current block hash
            if current_block.hash != current_block.calculate_hash():
                return False

            # Verify previous hash link
            if current_block.previous_hash != previous_block.hash:
                return False

            # Verify proof of work
            if not current_block.hash.startswith('0' * self.difficulty):
                return False

        return True

    def verify_document(self, document_hash):
        """Check if a document hash exists in the blockchain"""
        for block in self.chain:
            if block.document_hash == document_hash:
                return {
                    'verified': True,
                    'block_index': block.index,
                    'timestamp': block.timestamp,
                    'block_hash': block.hash
                }
        return {'verified': False}

    def get_chain_data(self):
        """Return blockchain data as list of dictionaries"""
        return [
            {
                'index': block.index,
                'timestamp': block.timestamp,
                'document_hash': block.document_hash,
                'block_hash': block.hash,
                'previous_hash': block.previous_hash,
                'nonce': block.nonce
            }
            for block in self.chain
        ]