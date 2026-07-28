from web3 import Web3
from solcx import compile_standard, install_solc
import json
import os

install_solc("0.8.0")

ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

print("Connected to Ganache:", web3.is_connected())

contract_path = os.path.join(os.path.dirname(__file__), "../contracts/EvidenceStorage.sol")

with open(contract_path, "r") as file:
    contract_source = file.read()

compiled_sol = compile_standard({
    "language": "Solidity",
    "sources": {
        "EvidenceStorage.sol": {
            "content": contract_source
        }
    },
    "settings": {
        "outputSelection": {
            "*": {
                "*": ["abi", "evm.bytecode"]
            }
        }
    }
}, solc_version="0.8.0")

abi = compiled_sol["contracts"]["EvidenceStorage.sol"]["EvidenceStorage"]["abi"]
bytecode = compiled_sol["contracts"]["EvidenceStorage.sol"]["EvidenceStorage"]["evm"]["bytecode"]["object"]

account = web3.eth.accounts[0]
web3.eth.default_account = account

EvidenceStorage = web3.eth.contract(abi=abi, bytecode=bytecode)

tx_hash = EvidenceStorage.constructor().transact()
tx_receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

contract_address = tx_receipt.contractAddress

print("Contract deployed successfully!")
print("Contract address:", contract_address)

contract_data = {
    "abi": abi,
    "contract_address": contract_address
}

with open("contract_data.json", "w") as file:
    json.dump(contract_data, file, indent=4)

print("contract_data.json created")