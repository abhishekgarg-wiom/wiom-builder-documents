# Synthetic renderer fixture; no production API or policy.
def label(state):
    return {"pending": "Done", "confirmed": "Done", "failed": "Failed"}[state]

refund_amount = 100
