import os


class DhanReadOnlyClient:
    """Read-only Dhan market-data wrapper. No order methods are exposed."""

    def __init__(self):
        client_id = os.getenv("DHAN_CLIENT_ID")
        access_token = os.getenv("DHAN_ACCESS_TOKEN")

        if not client_id or not access_token:
            raise RuntimeError(
                "Set DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN "
                "as environment variables first."
            )

        try:
            from dhanhq import DhanContext, dhanhq
        except ImportError as exc:
            raise RuntimeError(
                "Install the Dhan SDK using: python3 -m pip install dhanhq"
            ) from exc

        context = DhanContext(client_id, access_token)
        self._client = dhanhq(context)

    def ticker(self, exchange_segment: str, security_ids: list[int]):
        return self._client.ticker_data({
            exchange_segment: security_ids
        })

    def ohlc(self, exchange_segment: str, security_ids: list[int]):
        return self._client.ohlc_data({
            exchange_segment: security_ids
        })

    def quote(self, exchange_segment: str, security_ids: list[int]):
        return self._client.quote_data({
            exchange_segment: security_ids
        })
