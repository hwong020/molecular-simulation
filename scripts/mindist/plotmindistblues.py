import matplotlib.pyplot as plt
import numpy as np
import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
xvg_dir = os.path.join(root_dir, "data", "xvg")
results_dir = os.path.join(root_dir, "results", "mindist")
os.makedirs(results_dir, exist_ok=True)

# Load .xvg files for bound and unbound states
data_bound = np.loadtxt(os.path.join(xvg_dir, 'mindist_bluepairs.xvg'), comments=['#', '@'])
data_unbound = np.loadtxt(os.path.join(xvg_dir, 'mindist_bluepairs_gr_only.xvg'), comments=['#', '@'])

# Extract time (ns) and distance (nm)
times_bound = data_bound[:, 0] / 1000  # Convert ps to ns
distance_bound = data_bound[:, 1]
times_unbound = data_unbound[:, 0] / 1000  # Convert ps to ns
distance_unbound = data_unbound[:, 1]

# Compute average and standard deviation
avg_distance_bound = np.mean(distance_bound)
std_distance_bound = np.std(distance_bound)
avg_distance_unbound = np.mean(distance_unbound)
std_distance_unbound = np.std(distance_unbound)

# Compute contact occupancy for 0.4 nm threshold
cutoff = 0.4
occupancy_bound = np.mean(distance_bound <= cutoff) * 100
occupancy_unbound = np.mean(distance_unbound <= cutoff) * 100

# Print metrics
print(f"Bound state occupancy (<= {cutoff} nm): {occupancy_bound:.1f}%")
print(f"Unbound state occupancy (<= {cutoff} nm): {occupancy_unbound:.1f}%")
print(f"Bound state std dev: {std_distance_bound:.3f} nm")
print(f"Unbound state std dev: {std_distance_unbound:.3f} nm")

# Plot 1: Combined time series
plt.figure(figsize=(10, 6))
plt.plot(times_bound, distance_bound, label="Bound State (TRP39-TYR69)", color='blue')
plt.plot(times_unbound, distance_unbound, label="Unbound State (TRP39-TYR69)", color='green')
plt.axhline(y=avg_distance_bound, color='blue', linestyle='--', label=f"Bound Avg = {avg_distance_bound:.3f} nm (σ = {std_distance_bound:.3f})")
plt.axhline(y=avg_distance_unbound, color='green', linestyle='--', label=f"Unbound Avg = {avg_distance_unbound:.3f} nm (σ = {std_distance_unbound:.3f})")
plt.axhline(y=0.4, color='red', linestyle=':', label="Contact Cutoff (0.4 nm)")
plt.fill_between(times_bound, avg_distance_bound - std_distance_bound, avg_distance_bound + std_distance_bound, 
                 color='blue', alpha=0.1, label="Bound ±1σ")
plt.fill_between(times_unbound, avg_distance_unbound - std_distance_unbound, avg_distance_unbound + std_distance_unbound, 
                 color='green', alpha=0.1, label="Unbound ±1σ")
plt.xlabel("Time (ns)", fontsize=20)
plt.ylabel("Minimum Distance (nm)", fontsize=20)
plt.title("Minimum Distance Between TRP39 and TYR69: Bound vs Unbound", fontsize=20)
plt.legend(fontsize=12, loc='upper right')
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(results_dir, "mindist_timeseries.png"), dpi=400)
plt.close()

# Plot 2: Combined histogram
plt.figure(figsize=(10, 6))
plt.hist(distance_bound, bins=50, alpha=0.5, label="Bound State", color='blue')
plt.hist(distance_unbound, bins=50, alpha=0.5, label="Unbound State", color='green')
plt.axvline(x=0.4, color='red', linestyle=':', label="Contact Cutoff (0.4 nm)")
plt.xlabel("Minimum Distance (nm)", fontsize=20)
plt.ylabel("Frequency", fontsize=20)
plt.title("Distance Distribution Between TRP39 and TYR69", fontsize=20)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(results_dir, "mindist_histogram.png"), dpi=400)
plt.close()