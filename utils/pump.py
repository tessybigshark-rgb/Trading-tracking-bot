from pumpfun_toolkit import bonding_curve_address, decode_bonding_curve
from pumpfun_toolkit.rpc import SolanaRpcClient
from config import SOLANA_RPC_URL

async def get_token_info(mint: str) -> dict | None:
    """Get token bonding curve status"""
    try:
        curve_addr = bonding_curve_address(mint)
        async with SolanaRpcClient(SOLANA_RPC_URL) as rpc:
            owner, data = await rpc.get_account_data(curve_addr)
            curve = decode_bonding_curve(data)
            state = curve.state
            return {
                "mint": mint,
                "price_sol": float(state.price_sol),
                "market_cap_sol": float(state.market_cap_sol),
                "progress_pct": float(state.progress * 100),
                "complete": state.complete,
            }
    except Exception:
        return None
