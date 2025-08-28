def myfunction(n):
    # First loop
    for i in range(0, n + 1):
        print("first loop")

    # Second loop
    j = 1
    while j <= n + 1:
        print("second loop", j)
        j = j * 2

    # Third loop
    for I in range(0, 100):
        print("third loop")
        #time complexity = O(n) + O(log n) + O(1) → O(n)
