import utils.transport
import utils.session
tasks = []
def add_task (title):
    tasks.append([title, False])

def complete_task(number):
    if 1 <= number <= len(tasks):
        tasks[number - 1][1] = True
    else:
        print("galat task no.")

def remove_task(number):
    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
    else:
        print("galat task no.")

def show_task():
    for i, (title, done) in enumerate(tasks, start = 1):
        mark = "x" if done else " "
        print(f"{i}. [{mark}] {title}")

add_task("session create at 9 pm")
add_task("gym jaana")
show_task()
complete_task(2)
show_task()
remove_task(1)
show_task()
