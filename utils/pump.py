import base64
import struct
import httpx
from config import SOLANA_RPC_URL

PUMP_PROGRAM_ID = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
TOTAL_SUPPLY = 1_000_000_000


def _curve_pda(mint: str) -> str:
    """Derive the bonding curve PDA. Requires the solders library."""
    from solders.pubkey import Pubkey
    program = Pubkey.from_string(PUMP_PROGRAM_ID)
    seeds = [b"bonding-curve", bytes(Pubkey.from_string(mint))]
    return str(Pubkey.find_program_address(seeds, program)[0])


async def get_token_info(mint: str) -> dict | None:
    try:
        curve_addr = _curve_pda(mint)
        payload = {
            "jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
            "params": [curve_addr, {"encoding": "base64"}],
        }
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.post(SOLANA_RPC_URL, json=payload)
            r.raise_for_status()
            value = r.json()["result"]["value"]

        if value is None:
            return None

        data = base64.b64decode(value["data"][0])
        # Skip 8-byte discriminator, read five u64 fields
        v_token, v_sol, _r_token, _r_sol, _supply = struct.unpack_from("<QQQQQ", data, 8)
        complete = bool(data[48])

        if v_token == 0:
            return None

        price_sol = (v_sol / 1e9) / (v_token / 1e6)
        market_cap_sol = price_sol * TOTAL_SUPPLY

        return {
            "mint": mint,
            "price_sol": price_sol,
            "market_cap_sol": market_cap_sol,
            "progress_pct": 100.0 if complete else 0.0,  # simplified; actual progress needs initial reserves
            "complete": complete,
        }
    except Exception:
        return None


