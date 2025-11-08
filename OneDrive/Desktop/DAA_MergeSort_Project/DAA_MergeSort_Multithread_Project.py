"""
DAA Mini Project
----------------
Title: Merge Sort vs Multithreaded Merge Sort with Performance Analysis
Author: Aashlesha Vijay Sawane.
"""

import threading
import time
import statistics
import matplotlib.pyplot as plt

# ------------------- Merge Sort -------------------
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

# ------------------- Multithreaded Merge Sort -------------------
def threaded_merge_sort(arr, thread_depth=0, max_depth=2):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        if thread_depth < max_depth:
            t1 = threading.Thread(target=threaded_merge_sort, args=(left, thread_depth+1, max_depth))
            t2 = threading.Thread(target=threaded_merge_sort, args=(right, thread_depth+1, max_depth))
            t1.start()
            t2.start()
            t1.join()
            t2.join()
        else:
            merge_sort(left)
            merge_sort(right)

        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

# ------------------- Helper Functions -------------------
def generate_best_case(size):
    return list(range(size))

def generate_worst_case(size):
    return list(range(size, 0, -1))

def measure_time(func, arr):
    start = time.time()
    func(arr)
    return time.time() - start

# ------------------- Main Comparison -------------------
def compare_algorithms(size, trials=3):
    best_merge_times = []
    best_thread_times = []
    worst_merge_times = []
    worst_thread_times = []

    for _ in range(trials):
        arr_best = generate_best_case(size)
        arr_worst = generate_worst_case(size)

        # Best case
        t1 = measure_time(merge_sort, arr_best.copy())
        t2 = measure_time(lambda x: threaded_merge_sort(x), arr_best.copy())
        best_merge_times.append(t1)
        best_thread_times.append(t2)

        # Worst case
        t3 = measure_time(merge_sort, arr_worst.copy())
        t4 = measure_time(lambda x: threaded_merge_sort(x), arr_worst.copy())
        worst_merge_times.append(t3)
        worst_thread_times.append(t4)

    # Calculate average times
    best_merge_avg = statistics.mean(best_merge_times)
    best_thread_avg = statistics.mean(best_thread_times)
    worst_merge_avg = statistics.mean(worst_merge_times)
    worst_thread_avg = statistics.mean(worst_thread_times)

    print(f"\nAverage Time Comparison (seconds) for {size} elements:")
    print(f"Best Case  → Merge Sort: {best_merge_avg:.6f}  |  Multithreaded: {best_thread_avg:.6f}")
    print(f"Worst Case → Merge Sort: {worst_merge_avg:.6f}  |  Multithreaded: {worst_thread_avg:.6f}")

    # Performance evaluation
    print("\nPerformance Evaluation:")
    if best_thread_avg < best_merge_avg:
        print("✅ Multithreaded Merge Sort is faster in the Best Case.")
    else:
        print("⚙️ Merge Sort performs similarly in the Best Case.")

    if worst_thread_avg < worst_merge_avg:
        print("✅ Multithreaded Merge Sort is faster in the Worst Case.")
    else:
        print("⚙️ Merge Sort performs similarly in the Worst Case.")

    return best_merge_avg, best_thread_avg, worst_merge_avg, worst_thread_avg

# ------------------- Plot Results -------------------
def plot_results(best_merge, best_thread, worst_merge, worst_thread):
    labels = ['Best Case', 'Worst Case']
    merge_times = [best_merge, worst_merge]
    thread_times = [best_thread, worst_thread]

    x = range(len(labels))
    width = 0.35

    fig, ax = plt.subplots()
    ax.bar(x, merge_times, width, label='Merge Sort', color='skyblue')
    ax.bar([i + width for i in x], thread_times, width, label='Multithreaded', color='lightgreen')

    ax.set_ylabel('Time (seconds)')
    ax.set_title('Merge Sort vs Multithreaded Merge Sort')
    ax.set_xticks([i + width/2 for i in x])
    ax.set_xticklabels(labels)
    ax.legend()

    for i in range(len(labels)):
        ax.text(i, merge_times[i]+0.001, f'{merge_times[i]:.4f}', ha='center', va='bottom')
        ax.text(i + width, thread_times[i]+0.001, f'{thread_times[i]:.4f}', ha='center', va='bottom')

    plt.tight_layout()
    plt.show()

# ------------------- Main -------------------
if __name__ == "__main__":
    print("DAA Mini Project - Merge Sort vs Multithreaded Merge Sort")
    print("=========================================================")
    n = int(input("Enter number of elements: "))

    best_merge, best_thread, worst_merge, worst_thread = compare_algorithms(n, trials=3)
    plot_results(best_merge, best_thread, worst_merge, worst_thread)

    input("\nPress Enter to exit...")
