#Custom Iterator

class Counter:
    def __init__(self,start,end):
        self.cuurent=start
        self.end=end

    def __iter__(self):
        return self

    def __next__(self):
        if self.cuurent<=self.end:
            value=self.cuurent
            self.cuurent+=1
            return value
        raise StopIteration
counter=Counter(10,15)#-----------> Giving the range
print(next(counter))

#with iterable object using loop
print("With iteratable object using loop")
for number in counter:
    print(number)

#Using next() manually instead of loop
print("\nUsing next() manually instead of loop")
counter=Counter(1,5)

print(next(counter))
print(next(counter))
print(next(counter))