import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(16, 9))

ax.set_facecolor("white")

ax.plot([0, 10], [0, 0], color="blue", linewidth=3)

plt.savefig("first_frame.png", dpi=150, bbox_inches="tight")


