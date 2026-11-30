def observed_items():
    observations = []
    for count in range(7):
        print("Enter an observation")
        observations.append(input())
    return observations

def run():
    print("Counting Observations...")
    observations = observed_items()

    counted_obv = set()
    for observation in observations:
        data = (observation, observations.count(observation))
        counted_obv.add(data)

    for data in counted_obv:
        print(f"{data[0]} observed {data[1]} times")

run()

