import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set random seed
np.random.seed(42)

# Generate synthetic data
n_samples = 200
data = []

# Email: Longer response times
email_times = np.random.gamma(shape=2, scale=10, size=n_samples) + 5
# Phone: Medium response times
phone_times = np.random.normal(loc=15, scale=4, size=n_samples)
# Chat: Short response times
chat_times = np.random.normal(loc=5, scale=2, size=n_samples)

for t in email_times:
    data.append({'Support Channel': 'Email', 'Response Time (mins)': t})
for t in phone_times:
    data.append({'Support Channel': 'Phone', 'Response Time (mins)': abs(t)})
for t in chat_times:
    data.append({'Support Channel': 'Chat', 'Response Time (mins)': abs(t)})

df = pd.DataFrame(data)

# Set style
sns.set_style("whitegrid")
sns.set_context("talk")

# Initialize figure (8x64 = 512 pixels)
plt.figure(figsize=(8, 8))

# Create violin plot
sns.violinplot(x='Support Channel', y='Response Time (mins)', data=df, palette="viridis", inner="quartile")

# Labels
plt.title('Support Response Time Distribution')
plt.xlabel('Support Channel')
plt.ylabel('Response Time (Minutes)')

# Save plot
# Note: omit bbox_inches='tight' to ensure exact 512x512 dimensions
plt.savefig('chart.png', dpi=64)
