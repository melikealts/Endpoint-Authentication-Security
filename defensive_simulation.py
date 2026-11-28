"""Offline defensive illustration using synthetic events only."""
from collections import Counter

def alerts(events, threshold=5):
    failures = Counter(e['account'] for e in events if e['event'] == 'login_failed')
    return sorted(account for account, count in failures.items() if count >= threshold)

if __name__ == '__main__':
    synthetic = [{'account': 'demo', 'event': 'login_failed'} for _ in range(5)]
    assert alerts(synthetic) == ['demo']
    assert alerts(synthetic[:4]) == []
    print('Synthetic threshold checks passed.')
