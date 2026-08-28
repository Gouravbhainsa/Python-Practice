class counter:
    object_count = 0

    def __init__(self):
        counter.object_count += 1

counter1 = counter()
counter2 = counter()
counter3 = counter()
print("Total:",counter.object_count)
