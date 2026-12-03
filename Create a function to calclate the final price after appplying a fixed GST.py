from functools import partial
def calculate_price(price,tax_rate):
    return price+(price*tax_rate/100)

gst_18=partial(calculate_price,tax_rate=18)

print("Laptop price",gst_18(50000))
print("Mobile price",gst_18(20000))

#O/P:
#Laptop price 59000.0
#Mobile price 23600.0