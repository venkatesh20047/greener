import timeit
import sys

NUM_WORDS = 100000
TARGET_ID = 500001
LARGE_DATA_SIZE = 1000000

#QUICK WIN 1: STRING CONCATENATION

def inefficient_string_concat(words):
    result = ""
    for word in words:
        result +=word+" "
    return result

def efficient_string_join(words):
    #result_parts = []
    #for word in words:
    #    result_parts.append(word+" ")
    #return " ".join(result_parts)
    return " ".join(words)# the most concise way

if __name__ == "__main__":
    # --- Data Setup ---
    # Create a list of sample words for string tests
    words = ["word"] * NUM_WORDS
    # Create large data structures for lookup tests
    large_list = list(range(LARGE_DATA_SIZE))
    large_set = set(range(LARGE_DATA_SIZE))

print(f"\n--- Testing String Concatenation with {NUM_WORDS} words ---")
# Time inefficient function
time_ineff = timeit.timeit(lambda: inefficient_string_concat(words), number=10)
print(f"Inefficient '+' concat time: {time_ineff:.4f} seconds")
# Time efficient function
time_eff = timeit.timeit(lambda: efficient_string_join(words), number=10)
print(f"Efficient '.join()' time:   {time_eff:.4f} seconds")
print(f"Efficient function is {time_ineff / time_eff:.1f}x faster.")

#QUICK WIN 2 : DATA STRUCUTURES(LIST VS SET LOOKUP)

def check_list(large_list,target_id):
    return target_id in large_list
def check_set(large_set,target_id):
    return target_id in large_set

print(f"\n--- Testing Data Structure Lookup with {LARGE_DATA_SIZE} items (Target ID: {TARGET_ID}) ---")
# Time list lookup
time_list = timeit.timeit(lambda: check_list(large_list, TARGET_ID), number=100)
print(f"List lookup time: {time_list:.6f} seconds")
# Time set lookup
time_set = timeit.timeit(lambda: check_set(large_set, TARGET_ID), number=100)
print(f"Set lookup time:  {time_set:.6f} seconds")
print(f"Set lookup is {time_list / time_set:.1f}x faster (approx).")

#QUICK WIN 3:Generators vs Lists

def create_list_squares(n):
    return [i* i for i in range(n)]

def create_generator_squares(n):
    for i in range(n):
        yield i*i

print(f"\n--- Testing Memory Efficiency with {LARGE_DATA_SIZE} integers ---")
print(f"List comprehension (memory): {sys.getsizeof(create_list_squares(LARGE_DATA_SIZE))} bytes")
print(f"Generator expression (memory): {sys.getsizeof(create_generator_squares(LARGE_DATA_SIZE))} bytes")
print("Generators use significantly less memory by not storing everything at once.")\





