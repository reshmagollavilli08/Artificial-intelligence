import sys
import random

def solve():
    data = sys.stdin.read().strip().splitlines()
    t = int(data[0])
    idx = 1

    random.seed(42)

    for _ in range(t):
        probs = list(map(float, data[idx].split(',')))
        idx += 1

        l, s = map(int, data[idx].split(','))
        idx += 1

        board = {}

        if data[idx].strip():
            for pair in data[idx].split():
                a, b = map(int, pair.split(','))
                board[a] = b
        idx += 1

        if data[idx].strip():
            for pair in data[idx].split():
                a, b = map(int, pair.split(','))
                board[a] = b
        idx += 1

        cumulative = []
        total = 0

        for p in probs:
            total += p
            cumulative.append(total)

        rolls_total = 0
        completed = 0

        for game in range(5000):
            pos = 1

            for roll in range(1000):
                r = random.random()

                dice = 1
                for j in range(6):
                    if r < cumulative[j]:
                        dice = j + 1
                        break

                nxt = pos + dice

                if nxt <= 100:
                    pos = board.get(nxt, nxt)

                if pos == 100:
                    rolls_total += roll + 1
                    completed += 1
                    break

        if completed:
            answer = round(rolls_total / completed)
        else:
            answer = 0

        print(answer)


if __name__ == "__main__":
    solve()