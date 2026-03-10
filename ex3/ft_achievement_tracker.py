if __name__ == "__main__":

    print("=== Achievement Tracker System ===\n")

    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {"level_10", "treasure_hunter", "boss_slayer",
               "speed_demon", "perfectionist"}

    print("Player alice achievements:", alice)
    print("Player bob achievements:", bob)
    print("Player charlie achievements:", charlie)

    print("\n=== Achievement Analytics ===")

    all_achievements = alice.union(bob).union(charlie)

    print("All unique achievements:", all_achievements)
    print("Total unique achievements:", len(all_achievements))

    common = alice.intersection(bob).intersection(charlie)

    print("\nCommon to all players:", common)

    players = [alice, bob, charlie]

    rare = set()
    for ach in all_achievements:
        count = sum(1 for p in players if ach in p)
        if count == 1:
            rare.add(ach)

    print("Rare achievements (1 player):", rare)

    alice_bob_common = alice.intersection(bob)

    print("\nAlice vs Bob common:", alice_bob_common)

    alice_unique = alice.difference(bob)
    bob_unique = bob.difference(alice)

    print("Alice unique:", alice_unique)
    print("Bob unique:", bob_unique)
