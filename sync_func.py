import time 
from timeit import default_timer as timer 

def sync_func(name, seconds):
    print(f'{name} started at {timer()}')
    time.sleep(seconds)
    print(f'{name} finished at {timer()}') 
    
    
start = timer() 
sync_func("Task 1", 2)
sync_func("Task 2", 3)
sync_func("Task 3", 1)
end = timer()

print(f'Total time taken: {(end - start):.2f} seconds')