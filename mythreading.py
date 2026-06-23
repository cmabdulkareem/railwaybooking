import time
import threading

def walk_dog():
    time.sleep(8)
    print("Finished walking dog")

def take_out_trash():
    time.sleep(2)
    print("Trash emptied")

def get_email(sender, subject):
    time.sleep(4)
    print(f"You got an email from {sender}, about {subject}")

thread1 = threading.Thread(target=walk_dog)
thread1.start()

thread2 = threading.Thread(target=take_out_trash)
thread2.start()


thread3 = threading.Thread(target=get_email, args=("Microsoft", "Updates",))
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("All tasks are done")

