import matplotlib.pyplot as plt
import numpy as np
x=np.array(["Zero-Shot","Few-Shot"])
y=np.array([0,10])
plt.bar(x,y, color="darkviolet")
plt.xlabel("The Type of the Prompting Approach", color="darkblue")
plt.ylabel("Value", color="darkblue")
plt.title("The Highest Number of Shots in 'Zero-Shot' and 'Few-Shot'", color="midnightblue")
plt.show()
