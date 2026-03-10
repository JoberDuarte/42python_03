def list_examples(players, scores):

    print("=== List Comprehension Examples ===")

    high_scores = [p for p, s in zip(players, scores) if s > 2000]
    print(f"High scorers (>2000): {high_scores}")

    doubled_scores = [s * 2 for s in scores]
    print(f"Scores doubled: {doubled_scores}")

    active_players = [p for p in players if len(p) > 3]
    print(f"Active players: {active_players}")


def dict_examples(players, scores, achievements):

    print("\n=== Dict Comprehensdion Examples ===")

    player_scores = {p: s for p, s in zip(players, scores)}
    print(f"Player scores: {player_scores}")

    achievement_counts = {p: len(a) for p, a in achievements.items()}
    print(f"Achievement counts: {achievement_counts}")


def set_examples(players, achievements, regions):

    print("\n=== Set Comprehension Examples ===")

    unique_players = {p for p in players}
    print(f"Unique players: {unique_players}")

    unique_achievements = {ach for a in achievements.values() for ach in a}
    print(f"Unique achievements: {unique_achievements}")

    active_regions = {r for r in regions}
    print(f"Active regions {active_regions}")


def combined_analysis(players, scores, achievements):

    print("\n=== Combined Analysis ===")

    total_players = len(players)
    print(f"Total Players: {total_players}")

    unique_achievements = {ach for a in achievements.values() for ach in a}
    print(f"Total unique achievements: {len(unique_achievements)}")

    avg_score = sum(scores) / len(scores)
    print(f"Average score: {avg_score}")

    top_score = max(scores)
    index = scores.index(top_score)
    top_player = players[index]

    print(f"Top performer: {top_player} ({top_score} points)")


if __name__ == "__main__":

    print("=== Game Analytics Dashboard ===\n")

    players = ["alice", "bob", "charlie", "diana"]
    scores = [2300, 1800, 2150, 2050]

    achievements = {
        "alice": ["first_kill", "level_10", "boss_slayer"],
        "bob": ["first_kill"],
        "charlie": ["level_10", "treasure_hunter"],
        "diana": ["boss_slayer"]
    }

    regions = ["north", "east", "north", "central"]

    list_examples(players, scores)
    dict_examples(players, scores, achievements)
    set_examples(players, achievements, regions)
    combined_analysis(players, scores, achievements)
