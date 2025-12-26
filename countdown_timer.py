import time

# How long will the user want to set the timer for
my_time=int(input("Enter the amount of time in seconds: "))



for x in range(my_time,0,-1): # The format in range() ensures that I have a reversed countdown
    time.sleep(1) # Allows a pause inbetween the countdown
    hours = int(x / 3600)
    minutes = int(x / 60) % 60 # Ensures the time doesn't exceed over 60 minutes
    seconds = x % 60 # Ensure that the seconds counter doesn't go above 60 seconds
    print(f"{hours:02}:{minutes:02}:{seconds:02}") # format specifier ensure we have two decimal places

print("Pencils Down!")

