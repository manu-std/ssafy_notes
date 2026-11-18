import sys

sys.stdin = open('input.txt')
T = int(input())
for tc in range(1, T+1):
    N = int(input())
    A = list(map(int, input().split()))

    candidates = []
    for i in range(N):
        new_val = max(A[i]+i+1, i+1)
        gain = new_val - A[i]
        candidates.append((gain,new_val,i))

    candidates.sort(reverse=True)
    count = 0
    for _, new_val, i in candidates:
        if sum(A) >= 2 * N:
            break
        else:
            A[i] = new_val
            count += 1

    print(f'#{tc} {count}')