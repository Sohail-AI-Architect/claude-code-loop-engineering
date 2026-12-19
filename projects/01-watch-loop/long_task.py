import time

print("Task started. Sleeping for 2 minutes...")
time.sleep(120)

with open("done.txt", "w") as f:
    f.write("Task Finished!")

print("Done! 'done.txt' has been created.")
