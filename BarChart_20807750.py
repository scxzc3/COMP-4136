import matplotlib.pyplot as plt
import numpy as np
x=np.array(["Zero-Shot","Few-Shot"])
y=np.array([0,10])
plt.bar(x,y, color="navy")
plt.xlabel("The Type of the Task", color="darkblue")
plt.ylabel("Value", color="darkblue")
plt.title("The Most Number of Shots in 'Zero-Shot' and 'Few-Shot'", color="indigo")
plt.show()
