
import multiprocessing as mp import time  
  
def square(x):     
return x * x  
  
def main():  
     
    numbers = list(range(1, 1_000_001))    
      
start = time.perf_counter()     with mp.Pool(processes=mp.cpu_count()) as pool:            results = pool.map(square, numbers)     end 
= time.perf_counter()  
      
print(f"First 10 results: {results[:10]}")  
   print(f"Time taken with Pool & {mp.cpu_count()} processes: {end -  start:.2f} seconds")  
  
if __name__ == "__main__":  
    main()  
 ouTpuT:  
   
Task No 3:  
Compute days until your birthday.  
Code:  from datetime import datetime  
  
def days_until_birthday(birthday_str):  
    
    today = datetime.today().date()     bday = datetime.strptime(birthday_str, "%Y-%m-%d").date()  
  
    bday_this_year = bday.replace(year=today.year)  
  
    if bday_this_year < today:  
        bday_this_year = bday.replace(year=today.year + 1)  
  
delta = bday_this_year - today     return delta.days  
  
my_birthday = "2000-12-25"   # change to your actual birthday print(f"Days until birthday: {days_until_birthday(my_birthday)}")  
