# An online store has a list of product prices
# The system must:
# -Add 18% GST to every product
# -Consider only products costing more than 500 after GST
#- Calculatethe total using reduce()

from functools import reduce
price=list(map(float,input("Enter product prizes:").split()))
# Add 18% GST
p_gst=list(map(lambda x: x*1.18,price))
# Select products above 500
f_p=list(filter(lambda x: x>500, p_gst))
#Calculate Total
t=reduce(lambda x,y:x+y,f_p,0)
print("Original Prices:",price)
print("Prices with GST:",p_gst)
print("Products above 500:",f_p)
print("Total:",round(t,2))