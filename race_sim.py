# Multiple vehicle race simulation
import time
import random
positions = [0, 0, 0, 0, 0, 0] # Starting positions of the vehicles
track_length = random.randint(20, 60) # Random track length between 20 and 60 units
Cars = {"v1":0,"v2":0, "v3":0, "v4":0, "v5":0, "v6":0} # Dictionary to store vehicle names and their
winner = None
while not winner:
    # move vehicle randomly
    for car in Cars:
        Cars[car] += random.randint(1, 3) # Move each vehicle forward by a random distance between 1 and 3 units
        if Cars[car] >= track_length: # Check if any vehicle has reached or passed the finish line
            winner = car
            break
    # Create the track
    track = ['-'] * track_length # Create a track of dashes
    if Cars['v1'] < track_length:
        track[Cars['v1']] = 'v1' # Mark the position of vehicle 1
    if Cars['v2'] < track_length:
        track[Cars['v2']] = 'v2' # Mark the position of vehicle 2
    if Cars['v3'] < track_length:
        track[Cars['v3']] = 'v3' # Mark the position of vehicle 3
    if Cars['v4'] < track_length:
        track[Cars['v4']] = 'v4' # Mark the position of vehicle 4
    if Cars['v5'] < track_length:
        track[Cars['v5']] = 'v5' # Mark the position of vehicle 5
    if Cars['v6'] < track_length:
        track[Cars['v6']] = 'v6' # Mark the position of vehicle 6
    print(f'{" ".join(track)}') # Print the track
    time.sleep(0.1) # Pause to show the animation at a readable pace

print() # Print a blank line for better readability
print(f'{winner} wins the race!') # Announce the winner
print(f'{Cars} final positions') # Print the final positions of all vehicles