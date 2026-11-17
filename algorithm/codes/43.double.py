import sys

sys.stdin = open('input.txt')
T = int(input())
for tc in range(1, T+1):
    N = int(input())
    A = list(map(int, input().split()))

    list_of_tuples = []
    for i in range(N):
        change_num = max(A[i]+i+1, i+1)
        effect = change_num - A[i]
        list_of_tuples.append((effect,change_num,i))

    list_of_tuples.sort(reverse=True)
    count = 0
    for _, cn, i in list_of_tuples:
        if sum(A) >= 2 * N:
            break
        else:
            A[i] = cn
            count += 1

    print(f'#{tc} {count}')