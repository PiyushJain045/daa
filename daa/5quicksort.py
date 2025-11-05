import random

# --- Deterministic Quicksort ---
# Uses the last element as the pivot (Lomuto partition scheme)

def deterministic_partition(arr, low, high):
    """
    This function takes the last element as pivot, places
    the pivot element at its correct position in sorted
    array, and places all smaller (smaller than pivot)
    to left of pivot and all greater elements to right
    of pivot.
    """
    pivot = arr[high]  # Pivot is the last element
    i = low - 1        # Index of smaller element

    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i] # Swap

    # Swap the pivot (arr[high]) into its final correct place
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return (i + 1) # Return the pivot's new index

def quicksort_deterministic(arr, low, high):
    """
    The main recursive function to implement Quicksort using
    deterministic_partition().
    """
    if low < high:
        # pi is partitioning index, arr[pi] is now at right place
        pi = deterministic_partition(arr, low, high)

        # Separately sort elements before and after partition
        quicksort_deterministic(arr, low, pi - 1)
        quicksort_deterministic(arr, pi + 1, high)


# --- Randomized Quicksort ---
# Randomly selects a pivot, swaps it to the end, and then partitions.

def randomized_partition(arr, low, high):
    """
    Picks a random element as pivot, moves it to the end,
    and then calls the standard deterministic_partition.
    """
    # Choose a random index between low and high (inclusive)
    rand_pivot_index = random.randint(low, high)

    # Swap the random pivot with the last element
    arr[rand_pivot_index], arr[high] = arr[high], arr[rand_pivot_index]

    # Now, just use the standard partition
    return deterministic_partition(arr, low, high)

def quicksort_randomized(arr, low, high):
    """
    The main recursive function to implement Quicksort using
    randomized_partition().
    """
    if low < high:
        # pi is partitioning index, arr[pi] is now at right place
        pi = randomized_partition(arr, low, high)

        # Separately sort elements before and after partition
        quicksort_randomized(arr, low, pi - 1)
        quicksort_randomized(arr, pi + 1, high)


# --- Main execution ---
# [Code removed]
# Hardcoded array as requested
hardcoded_array = [10, 7, 8, 9, 1, 5, 3, 6, 4, 2]

print(f"Original array: {hardcoded_array}\n")

# --- Test Deterministic Quicksort ---
# We must pass a copy, because sorting happens in-place
arr_deterministic = hardcoded_array.copy()
print("Running Deterministic Quicksort...")
quicksort_deterministic(arr_deterministic, 0, len(arr_deterministic) - 1)
print(f"Sorted array:   {arr_deterministic}\n")


# --- Test Randomized Quicksort ---
arr_randomized = hardcoded_array.copy()
print("Running Randomized Quicksort...")
quicksort_randomized(arr_randomized, 0, len(arr_randomized) - 1)
print(f"Sorted array:   {arr_randomized}\n")

# THEORY



### 📈 Deterministic Quicksort (Lomuto Partition)

# * **Time Complexity:**
#     * **Best Case:** $O(n \log n)$
#         * (When the pivot consistently splits the array into two equal halves.)
#     * **Worst Case:** $O(n^2)$
#         * (Occurs when the input array is **already sorted** or **reverse-sorted**, as the pivot (last element) will always be the worst choice.)
#     * **Average Case:** $O(n \log n)$

# * **Space Complexity (Auxiliary):**
#     * **Average Case:** $O(\log n)$ (Due to the recursion call stack)
#     * **Worst Case:** $O(n)$ (When the recursion stack depth matches the array size, e.g., on a sorted array)

# ---

# ### 🎲 Randomized Quicksort

# * **Time Complexity:**
#     * **Best Case:** $O(n \log n)$
#     * **Worst Case:** $O(n^2)$
#         * (This case **still exists**, but it's **extremely unlikely**. It no longer depends on the *input order* (like a sorted array) but on getting exceptionally "bad luck" with the random pivot choices every time.)
#     * **Average Case:** $O(n \log n)$
#         * (This is the *expected* and highly probable performance, regardless of the initial input order.)

# * **Space Complexity (Auxiliary):**
#     * **Average Case:** $O(\log n)$ (Due to the recursion call stack)
#     * **Worst Case:** $O(n)$ (If the "bad luck" $O(n^2)$ time case occurs)