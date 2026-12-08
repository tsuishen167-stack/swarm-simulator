import random

LOCATIONS = 10000
AGENTS = 100
ROUNDS = 100

# Two ways to search:
#   False = agents do NOT share locations.
#           Each agent searches alone and does not know which
#           locations the others already checked, so the same
#           location can be checked twice. Wasted work.
#   True  = agents share locations on one common map.
#           Every agent knows every checked location, so no
#           location is ever checked twice.
SHARED_MAP = True

target = random.randrange(LOCATIONS)
explored = set()
unexplored = list(range(LOCATIONS))
random.shuffle(unexplored)

found = False
operations = 0

for round_num in range(1, ROUNDS + 1):

    for agent in range(AGENTS):

        if SHARED_MAP:
            position = unexplored.pop()
        else:
            position = random.randrange(LOCATIONS)

        explored.add(position)
        operations += 1

        if position == target:
            found = True
            print("Target discovered!")
            print("Agent:", agent + 1)
            print("Round:", round_num)
            break

    if found:
        break

print("\n--- Simulation Results ---")
print("Agents:", AGENTS)
print("Shared map:", SHARED_MAP)
print("Target found:", found)
print("Operations:", operations)
print("Unique cells explored:", len(explored))

coverage = len(explored) / LOCATIONS * 100

if SHARED_MAP:
    # every operation checks a new cell, so the chance was exact
    probability = operations / LOCATIONS
else:
    probability = 1 - (1 - 1 / LOCATIONS) ** operations

print(f"Coverage: {coverage:.2f}%")
print(f"Theoretical probability: {probability * 100:.2f}%")
