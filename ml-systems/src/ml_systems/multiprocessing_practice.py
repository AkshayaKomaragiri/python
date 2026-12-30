from multiprocessing import Process, cpu_count
from line_profiler import LineProfiler
# multiprocessing = running tasks in parallel on different cpu cores, bypasses GIL used for threading
# multiprocessing - better for cpu bound tasks (heavy cpu usage)
# multithreading = better for io bound tasks (waiting around)
import time
def counter(num):
    count = 0
    while count < num:
        count += 1

def main():

    # having more processes than cpu count will decrease performance
    print(cpu_count())

    
    # one process - 48.48532010009512  seconds
    # 2 processes - 13.344965000054799  seconds
    # 3 processes - 6.207931199925952  seconds
    start = time.perf_counter()
    a = Process(target=counter, args=(250000000,))
    b = Process(target=counter, args=(250000000,))
    c = Process(target=counter, args=(250000000,))
    d = Process(target=counter, args=(250000000,))

    a.start()
    b.start()
    c.start()
    d.start()

    a.join()
    b.join()
    c.join()
    d.join()
    
    print("finished in:", time.perf_counter()-start," seconds")


if __name__ == '__main__':
    main()