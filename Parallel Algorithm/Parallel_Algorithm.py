import concurrent.futures
import time
import matplotlib.pyplot as plt


# Function to calculate the sum of squares within a given range
def sum_of_squares_chunk(start, end):
    """Returns the sum of squares for numbers in the range [start, end)."""
    print(f"Starting sum of squares: {start} to {end}")
    result = sum(n * n for n in range(start, end))
    print(f"Completed sum of squares: {start} to {end}")
    return result
# Function to divide the problem into smaller chunks
def divide_into_chunks(total_size, num_chunks):
    """Divides the range [0, total_size) into num_chunks subranges."""
    chunk_size = total_size // num_chunks
    chunks = [(i * chunk_size, (i + 1) * chunk_size) for i in range(num_chunks)]
    # Adjust the final chunk to reach the total size
    if total_size % num_chunks != 0:
        chunks[-1] = (chunks[-1][0], total_size)
    
    return chunks
if __name__ == "__main__":
    total_size = 20_000_000  # Total range of numbers
    chunk_list = [ 2, 4, 8, 16,20, 32, 64, 128]

    Seq_Times=[]
    Par_Times=[]
#--------------------------------------------------------------------------------------------------------------------------------------
   
    print("Running Sequential Execution...")
    startTime=time.time()
    resultsSeq= sum_of_squares_chunk(0, total_size)
    endtime=time.time()
    sequentialTime=endtime-startTime
    print(f"Result (Sequential): {resultsSeq}")
    print(f"Time (Sequential): {sequentialTime:.4f} seconds")
    sequential_times = [sequentialTime] * len(chunk_list)


    for num_chunks in chunk_list:
        print(f"\nRunning Parallel Execution with {num_chunks} chunks...")
        chunks = divide_into_chunks(total_size, num_chunks)


        startTime=time.time()

    with concurrent.futures.ProcessPoolExecutor() as executor:
        futures = [executor.submit(sum_of_squares_chunk, start, end) for start, end in chunks]
        result_par = sum(f.result() for f in concurrent.futures.as_completed(futures))
    
        endTime=time.time()
        Partime=endTime-startTime

        print(f"Result (Parallel): {result_par}")
        print(f"Time (Parallel): {Partime:.4f} seconds")
        Par_Times.append(Partime)







plt.figure(figsize=(10, 6))
plt.plot(chunk_list, Seq_Times, label='Sequential Time', linestyle='--', marker='o')
plt.plot(chunk_list, Par_Times, label='Parallel Time', marker='o')
plt.xlabel('Number of Chunks')
plt.ylabel('Execution Time (seconds)')
plt.title('Execution Time vs Number of Chunks')
plt.legend()
plt.grid(True)
plt.show()                          