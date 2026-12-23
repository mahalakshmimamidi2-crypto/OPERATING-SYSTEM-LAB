# FCFS CPU Scheduling Algorithm

processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort processes by arrival time.
# Python's sort is stable, so equal arrival times keep input order.
processes.sort(key=lambda process: process[1])

current_time = 0
total_wt = 0
total_tat = 0

print("FCFS CPU Scheduling")
print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for process in processes:
    pid, at, bt, priority = process

    # CPU remains idle until the process arrives, if necessary.
    if current_time < at:
        current_time = at

    ct = current_time + bt
    tat = ct - at
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(f"{pid}\t{at}\t{bt}\t{priority}\t{ct}\t{wt}\t{tat}")

    current_time = ct

n = len(processes)

if n > 0:
    average_wt = total_wt / n
    average_tat = total_tat / n

    print(f"Average WT: {average_wt:.2f}")
    print(f"Average TAT: {average_tat:.2f}")
else:
    print("No processes to schedule.")
