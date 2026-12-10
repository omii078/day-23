import numpy as np
# 
# var[0:5]
# result = var[1] + var[3]
# print(result)

# var = np.array([1, 2, 3, 4, 5])
# result = var * 2
# print(result)


# num = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# print(num[0:9:2])

# var = np.array([[1, 2, 3, 4, 5], [2, 3, 5, 6, 7]])
# print(var.shape)    

# import numpy as np
# var = np.array([1, 2, 3, 4, 5, ])
# hel = np.reshape(var, (2, 3))
# print(hel)

import numpy as np
num1 = np.array([10,20,30,40,50])
num2 = np.array([50,60,70,80,90])
total = np.concatenate((num1 , num2))
print(total)