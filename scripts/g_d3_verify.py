"""Independent check (plain Python sets) of counterexamples to |A-A| + |A| - 1 <= |3A|."""
import sys, ast
for line in sys.stdin:
    if 'COUNTEREXAMPLE' not in line: continue
    A = ast.literal_eval(line.split('COUNTEREXAMPLE', 1)[1].strip())
    D = {a - b for a in A for b in A}; S3 = {a + b + c for a in A for b in A for c in A}
    print(f'A = {A}\n  |A| = {len(A)}, span = {max(A) - min(A)}, |A-A| = {len(D)}, |3A| = {len(S3)}, |A-A|+|A|-1 = {len(D) + len(A) - 1}, |3A| < |A-A|: {len(S3) < len(D)}')
