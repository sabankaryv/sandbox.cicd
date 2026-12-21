# import threading
# import time

# def FetchCustomerDetails(name):
#     print(f"Fetching The Customer Details for {name}")
#     time.sleep(5)
#     print("Customer fetched...")


# def DownloadReport(name):
#     print(f"Downloading The Report for Customer: {name}")
#     time.sleep(5)
#     print("Report Downloaded...")


# def EmailReport(name):
#     print(f"Emailing Report to Customer: {name}")
#     time.sleep(5)
#     print("Report Emailed....")

# def deamonThread(name):
#     print(f"This is Deamon Thread Work Main Programm Will Not wait to finish it:{name}")
#     time.sleep(10)
#     print("Deamon Working in Backgound....=======>>>>>") #Main Programm Will not Wait 


# t1=threading.Thread(target=FetchCustomerDetails,name="Worker-1",args=("Yogesh",))
# t2=threading.Thread(target=DownloadReport,name="Worker-2",args=("Yogesh",))
# t3=threading.Thread(target=EmailReport,name="Worker-3",args=("Yogesh",))
# t4=threading.Thread(target=deamonThread,args=("Yogesh",),daemon=True)
# print("Check is t1 thread is started or alive",t1.is_alive())
# print("Check is t2 thread is started or alive",t2.is_alive())
# print("Check is t3 thread is started or alive",t3.is_alive())


# t1.start()
# t2.start()
# t3.start()
# t4.start()

# print("Check is t1 thread is started or alive after start method: ",t1.is_alive())
# print("Check is t2 thread is started or alive after start method: ",t2.is_alive())
# print("Check is t3 thread is started or alive after start method: ",t3.is_alive())

# t1.join()
# t2.join()
# t3.join()


# print(t1.name)
# print(t2.name)
# print(t3.name)
# print("Main program completed")


# ==================================== ThreadPoolExecutor ==========================================
import time
from concurrent.futures import ThreadPoolExecutor
def fetch_customer_details(name):
    print(f"Fetching The Customer Details For {name}")
    time.sleep(10)
    return f"{name} details are fetched.."


names = ["Yogesh", "Rahul", "Amit", "Neha", "Priya", "Raj"]

with ThreadPoolExecutor(max_workers=3) as executor:
    results=executor.map(fetch_customer_details,names)

for r in results:
    print(r)

print("Main Programm Completed....")