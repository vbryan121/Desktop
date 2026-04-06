Here is a racing simulator in vscode that I created using a random track length of 20,60 units involving 6 vehicles. 
Using a for loop inside a while loop to determine the winner "Cars" using "v1....v6" and breaking that code once that line becomes true breaking the for loop not the while loop.
 for car in Cars:
        Cars[car] += random.randint(1, 3) # Move each vehicle forward by a random distance between 1 and 3 units
        if Cars[car] >= track_length: # Check if any vehicle has reached or passed the finish line
            winner = car
            break
Creating a track with the set amount of dashes thats randomly imported.
printing the track and allowing the winners and vehicles to be displayed in the terminal.
