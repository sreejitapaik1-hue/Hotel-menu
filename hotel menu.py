menu = {
    "pizza": 45,
    "burger":36,
    "pasta":49,
    "cofee":80,
    "salad":40,
    "sandwich":90,
    "fries":30,    
}
print("WELCOME TO OUR HOTEL ZARA")
a=("pizza:45\n burger:36\n pasta:49\n cofee:80\n salad:40\n sandwich:90\n fries:30")
print("   menu\n",a)
sum=0 
print("enter 'exit' to finish your order") 
try:   
 while True:
  j=input("Enter your order:")
  if j in menu :
    p = int(input("number of quantity:"))
    sum=sum+(menu[j]*p)
  elif j=="exit":
    print("your total bill:",sum)
    break
  else:
    print("your order is not available")
except ValueError:
  print("enter only numbers for quantity please")
 # ch = input("Wish to continue?:[y/n]")
 # if ch=='y':
    #continue
  #else:
   # print("your total bill is:",sum)
   # break
   
    
    
    
    
    
    
    
    
     
    
    
    
    
    
    
    
    
            
        
        
        
        
    
    


