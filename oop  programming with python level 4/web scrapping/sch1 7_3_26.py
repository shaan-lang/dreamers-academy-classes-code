import schedule
import time


def job():
    print("Hello World")

schedule.every(5).second.do(job)

while True:

    schedule.run_pending()
    time.sleep(1)