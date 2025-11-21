import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('flights.csv')

print("Summary of Departure Delay:")
print(df['DepDelay'].describe())

print("\nAverage delay by airline:")
print(df.groupby('Airline')['ArrDelay'].mean())

df['DepDelay'].hist(bins=30)
plt.title("Distribution of Departure Delays")
plt.xlabel("Minutes")
plt.ylabel("Count")
plt.savefig("dep_delay_hist.png")
plt.close()
