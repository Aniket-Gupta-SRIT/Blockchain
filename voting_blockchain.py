import hashlib
import time
import json

class Block:
    def __init__(self, index, transaction, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.transaction = transaction  # Storing one vote per block for simplicity
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Create a string representation of the block data to hash
        block_string = f"{self.index}{self.timestamp}{json.dumps(self.transaction)}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block - System Init", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, transaction):
        new_block = Block(len(self.chain), transaction, self.get_latest_block().hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            # Check if current hash is correct
            if current_block.hash != current_block.calculate_hash():
                return False
            # Check if it links to the previous block properly
            if current_block.previous_hash != previous_block.hash:
                return False
        return True

def main():
    blockchain = Blockchain()
    voters = {}      # Format: {voter_id: {"name": name, "has_voted": False}}
    candidates = {}  # Format: {candidate_id: {"name": name}}

    while True:
        print("\n" + "="*40)
        print("🗳️  Voting Management System (Blockchain)")
        print("="*40)
        print("1. Add Candidate")
        print("2. Add Voter")
        print("3. Cast Vote")
        print("4. Print Blockchain")
        print("5. Validate Chain")
        print("6. Exit")
        print("-" * 40)
        
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            c_id = input("Enter Candidate ID: ")
            if c_id in candidates:
                print("❌ Error: Candidate ID already exists!")
            else:
                name = input("Enter Candidate Name: ")
                candidates[c_id] = {"name": name}
                print(f"✅ Candidate '{name}' added successfully.")

        elif choice == '2':
            v_id = input("Enter Voter ID: ")
            if v_id in voters:
                print("❌ Error: Voter ID already exists!")
            else:
                name = input("Enter Voter Name: ")
                voters[v_id] = {"name": name, "has_voted": False}
                print(f"✅ Voter '{name}' added successfully.")

        elif choice == '3':
            v_id = input("Enter your Voter ID: ")
            if v_id not in voters:
                print("❌ Error: Voter ID not found!")
                continue
            
            if voters[v_id]["has_voted"]:
                print("❌ Error: You have already voted! Double-voting is not allowed.")
                continue

            c_id = input("Enter Candidate ID to vote for: ")
            if c_id not in candidates:
                print("❌ Error: Candidate ID not found!")
                continue

            # Process the vote
            voters[v_id]["has_voted"] = True
            transaction = {
                "voter_id": v_id,
                "voter_name": voters[v_id]["name"],
                "candidate_id": c_id,
                "candidate_name": candidates[c_id]["name"]
            }
            blockchain.add_block(transaction)
            print(f"✅ Vote successfully cast for {candidates[c_id]['name']} and added to the blockchain!")

        elif choice == '4':
            print("\n📦 --- Blockchain Contents ---")
            for block in blockchain.chain:
                print(f"Index:         {block.index}")
                print(f"Timestamp:     {block.timestamp}")
                print(f"Transaction:   {block.transaction}")
                print(f"Previous Hash: {block.previous_hash}")
                print(f"Hash:          {block.hash}")
                print("-" * 30)

        elif choice == '5':
            is_valid = blockchain.is_chain_valid()
            if is_valid:
                print("✅ The blockchain is VALID and secure.")
            else:
                print("❌ WARNING: The blockchain has been compromised!")

        elif choice == '6':
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 6.")

if __name__ == "__main__":
    main()