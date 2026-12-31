import tracemalloc

# Generator function
def read_file_line_by_line(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line


# Measure generator memory usage
tracemalloc.start()

for line in read_file_line_by_line("large.txt"):
    pass

current, peak = tracemalloc.get_traced_memory()
print("Generator peak memory:", peak, "bytes")

tracemalloc.stop()


# Measure readlines() memory usage
tracemalloc.start()

with open("large.txt", "r") as file:
    lines = file.readlines()

current, peak = tracemalloc.get_traced_memory()
print("readlines() peak memory:", peak, "bytes")

tracemalloc.stop()