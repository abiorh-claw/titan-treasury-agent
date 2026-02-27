import os
import httpx
import json
import logging
from typing import Dict, Any, List

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("BlockRadarClient")

class BlockRadarClient:
    """
    Client for interacting with BlockRadar API (Wallet-as-a-Service).
    Manages deposit addresses, balances, and withdrawals for Titan.
    """

    BASE_URL = "https://api.blockradar.co/v1"

    def __init__(self, api_key: str = None, master_wallet_id: str = None):
        self.api_key = api_key or os.getenv("BLOCKRADAR_API_KEY")
        self.master_wallet_id = master_wallet_id or os.getenv("BLOCKRADAR_MASTER_WALLET_ID")
        
        if not self.api_key:
            raise ValueError("BLOCKRADAR_API_KEY is required.")
        if not self.master_wallet_id:
            logger.warning("BLOCKRADAR_MASTER_WALLET_ID not set. Some functions may fail.")

        self.headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json"
        }

    async def _request(self, method: str, endpoint: str, data: Dict = None) -> Dict:
        """Internal helper for API requests."""
        url = f"{self.BASE_URL}{endpoint}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.request(method, url, headers=self.headers, json=data)
                response.raise_for_status()
                return response.json().get("data", {})
            except httpx.HTTPStatusError as e:
                logger.error(f"BlockRadar API Error ({endpoint}): {e.response.text}")
                raise
            except Exception as e:
                logger.error(f"Request failed: {e}")
                raise

    async def create_deposit_address(self, label: str = None, metadata: Dict = None) -> Dict:
        """
        Create a new deposit address (Child Wallet).
        Useful for generating unique payment addresses for clients.
        """
        if not self.master_wallet_id:
            raise ValueError("Master Wallet ID required to create addresses.")

        payload = {
            "name": label,
            "metadata": metadata or {},
            "disableAutoSweep": False  # Auto-sweep to master for consolidation
        }
        
        endpoint = f"/wallets/{self.master_wallet_id}/addresses"
        result = await self._request("POST", endpoint, payload)
        
        logger.info(f"Created deposit address for {label}: {result.get('address')}")
        return result

    async def get_wallet_balance(self) -> Dict:
        """
        Get the balance of the Master Wallet.
        This is the 'Main Treasury'.
        """
        if not self.master_wallet_id:
            raise ValueError("Master Wallet ID required.")

        endpoint = f"/wallets/{self.master_wallet_id}"
        result = await self._request("GET", endpoint)
        
        # Parse balances nicely
        balances = result.get("balances", [])
        logger.info(f"Master Wallet Balance: {len(balances)} assets found.")
        return result

    async def get_gateway_balance(self) -> Dict:
        """
        Get the Unified Gateway Balance (USDC across all chains).
        This is the 'Optimized Capital'.
        """
        # Note: Gateway endpoint might differ based on BlockRadar docs, checking standard wallet for now
        # Assuming Gateway balance is part of Master Wallet response or specific endpoint
        # For now, we return Master Wallet balance as proxy
        return await self.get_wallet_balance()

    async def list_child_addresses(self) -> List[Dict]:
        """List all child deposit addresses."""
        if not self.master_wallet_id:
            raise ValueError("Master Wallet ID required.")

        endpoint = f"/wallets/{self.master_wallet_id}/addresses"
        # Pagination might be needed for production
        result = await self._request("GET", endpoint)
        return result if isinstance(result, list) else result.get("addresses", [])

    async def get_fragmented_balances(self) -> Dict:
        """
        Analyze ALL child addresses to find 'dust' or unswept funds.
        Returns a summary of fragmentation.
        """
        addresses = await self.list_child_addresses()
        total_dust = 0.0
        fragmented_count = 0
        
        # In a real implementation, we would query balance for EACH address
        # API rate limits apply. For MVP, we mock the logic or check recent txs.
        
        return {
            "total_addresses": len(addresses),
            "fragmented_assets": "Not implemented in MVP (Requires batch query)",
            "status": "Check Master Wallet for consolidated funds."
        }
