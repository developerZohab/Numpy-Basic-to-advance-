import numpy as np
import time

v = [12, 1, 3, 4]
i = np.array(v)

start = time.time()
print(i)
end = time.time()

print("Time:", end - start, "sec")