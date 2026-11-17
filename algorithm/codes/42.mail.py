import sys
from collections import deque
sys.stdin = open('input.txt')

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    # friends[i][j] == 1 이면 i번 학생이 j번 학생에게 편지를 보낼 수 있음 (행 = 보내는 쪽)
    friends_adj = [list(map(int, input().split())) for _  in range(N)]

    sent = [False]*N  # 이미 보낸 학생 (큐에 넣을 때 표시). 각자 딱 한 번만 보냄
    received_counts = [0]*N

    q = deque([])
    sent[0] = True  # 1번은 처음에만 보냄. 다시 받아도 또 보내지 않음
    q.append(0)

    while q:
        sender = q.popleft()

        # 꺼낸 학생이 친구 전원에게 한 통씩 보냄
        # 받는 쪽이 이미 받았는지는 확인 안 함 → N은 여러 통 받을 수 있음
        for receiver in range(N):
           if friends_adj[sender][receiver]== 1:
            received_counts[receiver] += 1

        # 처음 받은 학생만 큐에 넣음 (= 다음에 보낼 차례)
        # N은 받기만 하므로 제외. 넣으면 N이 보낸 편지를 받은 학생이
        # 다시 N에게 보내서 개수가 늘어남
        for receiver in range(N):
           if friends_adj[sender][receiver]==1 and receiver != N-1 and not sent[receiver]:
              q.append(receiver)
              sent[receiver] = True

    print(f'#{tc} {received_counts[N-1]}')
