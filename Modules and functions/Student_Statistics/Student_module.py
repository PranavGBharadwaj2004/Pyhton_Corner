import statistics
marks=list(map(int,input("Enter marks seperated by spaces:").split()))
print("\n-----Statistical Analysis-------")
print("Marks:",marks)
print("Mean:",statistics.mean(marks))
print("Median:",statistics.median(marks))
print("Mode:",statistics.mode(marks))
print("Standard deviation:",statistics.stdev(marks))
