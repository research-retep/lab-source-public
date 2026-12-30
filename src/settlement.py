"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L20BB63A5_SOURCE_PUBLIC_PR_MERGED_CHANGE.b_USKGESA5NCXNEG4D'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
