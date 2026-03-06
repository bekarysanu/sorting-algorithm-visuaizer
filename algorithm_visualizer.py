# Author: Bekarys Anuarbek

import random
import matplotlib.pyplot as plt
import time

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):

            yield arr, j, j+1

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

            yield arr, j, j+1

        
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i +1, n):

            yield arr, min_idx, j

            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

        yield arr, i, min_idx

        
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:

            yield arr, j, j+1

            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        
        yield arr, j+1, i

       
def visualize_sort():
    print("Choose sorting algorithm:")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    
    choice = input("Enter your choice (1-3): ")

    size = int(input("Enter the number of elements to sort: "))
    data = [random.randint(1, 100) for _ in range(size)]
    start_time = time.time()
    if choice == "1":
        generator = bubble_sort(data)
    elif choice == "2":
        generator = selection_sort(data)
    elif choice == "3":
        generator = insertion_sort(data)
    else:
        print("Invalid choice.")
        return

    plt.ion()
    fig, ax = plt.subplots()

    for step, idx1, idx2 in generator:
        ax.clear()
        colors = ["skyblue"] * len(step)

        colors[idx1] = "red"
        colors[idx2] = "red"

        ax.bar(range(len(step)), step, color=colors)

        elapsed_time = time.time() - start_time
            
        if choice == "1":
            ax.set_title("Bubble Sort Visualization")
        elif choice == "2":
            ax.set_title("Selection Sort Visualization")
        elif choice == "3":
            ax.set_title("Insertion Sort Visualization")

        ax.set_xlabel(f"Time: {elapsed_time:.2f} seconds")   
        plt.pause(0.2)

    plt.ioff()
    plt.show()

visualize_sort()