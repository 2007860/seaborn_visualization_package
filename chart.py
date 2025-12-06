import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_style("whitegrid")
sns.set_context("talk")

np.random.seed(42)

channels = ["Email", "Chat", "Phone", "Social Media"]

data = {
    "Channel": np.repeat(channels, 200),
    "Response_Time": np.concatenate([
        np.random.normal(40, 10, 200),
        np.random.normal(10, 4, 200),
        np.random.normal(5, 2, 200),
        np.random.normal(20, 8, 200)
    ])
}

df = pd.DataFrame(data)

plt.figure(figsize=(8, 8))

sns.violinplot(
    data=df,
    x="Channel",
    y="Response_Time",
    palette="Set2",
    cut=0,
    inner="quartile"
)

plt.title("Customer Support Response Time Distribution by Channel")
plt.xlabel("Support Channel")
plt.ylabel("Response Time (minutes)")

plt.savefig("chart.png", dpi=64, bbox_inches='tight')
plt.close()
