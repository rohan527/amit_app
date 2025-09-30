import datetime
import time

# Specify the file to append to
filename = 'output.txt'

try:
    while True:
        current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(filename, 'a') as f:
            f.write(current_time + '\n')
        print(f"Timestamp appended to {filename}: {current_time}")
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopped appending timestamps.")
