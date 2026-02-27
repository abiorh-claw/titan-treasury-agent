# BlockRadar Skill - Titan's Hands

## 🛠️ Overview
This skill gives Titan the ability to interact with the BlockRadar Financial OS.
It manages wallets, checks balances, and executes withdrawals/sweeps.

## 📦 Dependencies
- `httpx` (Async HTTP Client)
- `python-dotenv` (Configuration)

## 🔑 Configuration
- **API Key:** `BLOCKRADAR_API_KEY` (Required in `.env`)
- **Master Wallet:** `BLOCKRADAR_MASTER_WALLET_ID` (Required)

## 🚀 Functions
1.  **`create_deposit_address(label: str, metadata: dict)`**
    - Generates a unique deposit address for a specific client/invoice.
    - *Example:* `create_deposit_address("client_acme_corp", {"invoice_id": "881"})`
    
2.  **`get_fragmented_balances()`**
    - Scans ALL child addresses across ALL chains.
    - Returns a JSON summary of "Dust vs Unified" funds.
    - *Output:* `{"total_usdc": 5000.0, "fragmented_dust": 120.0, "chains": ["BASE", "TRON"]}`

3.  **`execute_sweep(address_id: str, asset_id: str)`**
    - Triggers a manual sweep if auto-sweep failed or was disabled.
    - *Constraint:* Checks gas cost first.

4.  **`get_gateway_balance()`**
    - Checks the **Unified Gateway Balance** (USDC on Base).
    - This is the "Main Account" Titan optimizes.

## 📝 Usage
```python
from skills.blockradar import BlockRadarClient
client = BlockRadarClient()
address = await client.create_deposit_address("new_user")
print(f"Send funds to: {address['address']}")
```
