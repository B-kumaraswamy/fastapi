import asyncio
from timeit import default_timer as timer 

async def async_func(name, seconds):
    print(f'{name} started at {timer()}')
    await asyncio.sleep(seconds)
    print(f'{name} finished at {timer()}') 
    
    
async def main():
    start = timer() 
    await asyncio.gather(
        async_func("Task 1", 2),
        async_func("Task 2", 3),
        async_func("Task 3", 1)
    )
    end = timer()

    print(f'Total time taken: {(end - start):.2f} seconds')

asyncio.run(main())