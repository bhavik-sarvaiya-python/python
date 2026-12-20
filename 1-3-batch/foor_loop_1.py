order = [250,-1,400,300,0,100]

for i in order:
   #print(" i = ",i)
   if i < 0 :
      print ("Skip the order.")
      continue
   if i == 0 :
      print("order is found. End the task.")
      break 
   print("processing the order.")    


# val = 1
# while val<=10 :
#    if val==5:
#     val+=1
#     continue
#    elif val==9:
#       break
#    else:
#      val+=1
#      print("val = ",val)

fruit = ["mango","apple","banana"]
price = [100,250,50]

for f in fruit :
   print("f =",f)

for p in price :
   print("p =",p)

for f,p in zip(fruit,price):
   print(f"{f} = {p}")
