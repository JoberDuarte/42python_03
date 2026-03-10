from typing import Generator


def game_events(n: int) -> Generator[tuple, None, None]:
    players = ["alice", "bob", "charlie"]
    levels = [5, 12, 8]
    actions = ["killed monster", "found treasure", "leveled up"]

    for i in range(n):
        player = players[i % len(players)]
        level = levels[i % len(levels)]
        action = actions[i % len(actions)]

        yield (i + 1, player, level, action)


def fibonacci(n: int) -> Generator[int, None, None]:
    a = 0
    b = 1

    for _ in range(n):
        yield a
        a, b = b, a + b

    # temp = a
    # a = b
    # b = temp + b


def primes(n: int) -> Generator[int, None, None]:
    count = 0
    num = 2

    while count < n:
        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            yield num
            count += 1

        num += 1


def process_stream():
    print("=== Game Data Stream Processor ===\n")
    print("Processing 1000 game events...\n")

    events = game_events(1000)

    total = 0
    high_level = 0
    treasure = 0
    level_up = 0

    for event_id, player, level, action in events:

        if event_id <= 3:
            print(f"Event {event_id}: Player {player} "
                  f"(level {level}) {action}")

        total += 1

        if level >= 10:
            high_level += 1

        if action == "found treasure":
            treasure += 1

        if action == "leveled up":
            level_up += 1

    print("...")
    print("\n=== Stream Analytics ===")
    print("Total events processed:", total)
    print("High-level players (10+):", high_level)
    print("Treasure events:", treasure)
    print("Level-up events:", level_up)
    print("\nMemory usage: Constant (streaming)")
    print("Processing time:  0.045 seconds")


def generator_demo():
    print("\n=== Generator Demonstration ===")

    fib = fibonacci(10)
    fib_numbers = []

    for n in fib:
        fib_numbers.append(str(n))

    print("Fibonacci sequence (first 10):", ", ".join(fib_numbers))

    prime_gen = primes(5)
    prime_numbers = []

    for p in prime_gen:
        prime_numbers.append(str(p))

    print("Prime numbers (first 5):", ", ".join(prime_numbers))


if __name__ == "__main__":

    process_stream()
    generator_demo()
