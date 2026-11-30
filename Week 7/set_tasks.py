def observed_items():
    observations = []
    for count in range(5):
        print("Enter an observation")
        observations.append(input())
    return observations

def remove_observations(observations):
    is_running = True
        while(is_running):
            print("Do you wish to remove an observation (yes/no)?")
            response = input()
    if (response == "yes"):
        print("Please enter the observation you wish to remove")
        observations = input()
        observations.remove(observation)
    else:
        is_running = False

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

