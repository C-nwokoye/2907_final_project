import numpy as np
import matplotlib.pyplot as plt


def clues(line):
    """[1,1,0,1] -> [2, 1]"""
    runs = [len(r) for r in "".join(map(str, line)).split("0") if r]
    return runs or [0]


def plot(end):
    start, end = np.zeros_like(end), np.asarray(end)
    row_clues = [clues(r) for r in end]
    col_clues = [clues(c) for c in end.T]

    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    for ax, m, title in zip(axes, [start, end], ["Start", "End"]):
        ax.imshow(m, cmap="Greys", vmin=0, vmax=1)
        ax.set_title(title)

        ax.set_yticks(range(len(row_clues)), [" ".join(map(str, c)) for c in row_clues])
        ax.set_xticks(
            range(len(col_clues)), ["\n".join(map(str, c)) for c in col_clues]
        )

        ax.xaxis.tick_top()
        ax.tick_params(length=0)

        ax.set_xticks(np.arange(-0.5, m.shape[1]), minor=True)
        ax.set_yticks(np.arange(-0.5, m.shape[0]), minor=True)
        ax.grid(which="minor", color="gray", linewidth=0.5)

    fig.tight_layout()
    plt.savefig("plot.png", dpi=150)
    plt.show()
