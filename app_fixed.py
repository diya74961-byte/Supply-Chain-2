import streamlit as st
import hashlib
import datetime

# Blockchain implementation
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.hash_block()

    def hash_block(self):
        sha = hashlib.sha256()
        sha.update(f"{self.index}{self.timestamp}{self.data}{self.previous_hash}".encode())
        return sha.hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        latest_block = self.get_latest_block()
        new_block = Block(len(self.chain), str(datetime.datetime.now()), data, latest_block.hash)
        self.chain.append(new_block)

# Streamlit UI
st.title("Supply Chain Blockchain")

# Initialize blockchain in session state
if "blockchain" not in st.session_state:
    st.session_state.blockchain = Blockchain()

# Add product block
st.subheader("Add New Product Step")
product_id = st.text_input("Product ID")
details = st.text_area("Details")
if st.button("Add Step → Add Block"):
    if product_id and details:
        st.session_state.blockchain.add_block(f"Product {product_id}: {details}")
        st.success(f"Added block #{len(st.session_state.blockchain.chain)-1} for product '{product_id}'")
        st.rerun()  # fixed here

# Display blockchain
st.subheader("Blockchain Ledger")
for block in st.session_state.blockchain.chain:
    st.write(f"**Block {block.index}**")
    st.json({
        "Timestamp": block.timestamp,
        "Data": block.data,
        "Hash": block.hash,
        "Previous Hash": block.previous_hash
    })
