# Titan: The Autonomous Hedge Fund Agent

This agent uses **BlockRadar** to aggregate and optimize fragmented liquidity.

## 🏗️ Structure
*   `agent.py`: The Main Brain (Titan Persona).
*   `skills/blockradar`: The Hands (Wallet-as-a-Service integration).
*   `.env.example`: Configuration template.
*   `TITAN.md`: The Persona Definition.

## 🚀 Running Titan
1.  **Configure:** Copy `.env.example` -> `.env` and fill in BlockRadar API Key.
2.  **Install:** `pip install -r requirements.txt` (or rely on OmniCoreAgent base).
3.  **Run:** `python3 agent.py`

## 📊 Features
*   **Auto-Sweep:** Consolidates funds from child addresses to Master Wallet.
*   **Smart Deposit:** Generates unique addresses for clients/invoices.
*   **Dashboard:** Outputs real-time Treasury P&L.
