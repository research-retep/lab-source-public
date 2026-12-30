"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L20BB63A5_SOURCE_PUBLIC_PR_MERGED_CHANGE.a_PAOK47W2T5M4RKB6'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
