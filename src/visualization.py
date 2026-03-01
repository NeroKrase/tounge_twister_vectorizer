import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def generate_3d_plots(data_dict: dict, output_dir: str = "plots"):
    """
    Generates 3D surface plots mapping the sequence of phonemes to their coordinates.
    Includes multiple camera angles and a Z-axis color legend.
    """
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    print(f"Generating 3D plots in directory: '{out_path.absolute()}'...")

    for idx, (sentence, words) in enumerate(data_dict.items()):
        # Extract Z values (the coordinates x3-x7)
        z_data = []
        for word_group in words:
            for row in word_group:
                coords = row[3:8]
                z_data.append(coords)

        if not z_data:
            continue

        # Convert to numpy array for Matplotlib
        Z = np.array(z_data, dtype=float)
        Y_len, X_len = Z.shape

        # Create meshgrid for X (1 to 5) and Y (1 to N sounds)
        X, Y = np.meshgrid(np.arange(1, X_len + 1), np.arange(1, Y_len + 1))

        # Setup a wider figure to hold two subplots side-by-side
        fig = plt.figure(figsize=(16, 7))

        # Define the camera angles: (elevation, azimuth)
        # Angle 1: Standard isometric (shows sequence well)
        # Angle 2: Rotated 90 degrees (shows parameter distribution)
        angles = [(30, -60), (30, 30)]
        axes = []

        for i, (elev, azim) in enumerate(angles, start=1):
            ax = fig.add_subplot(1, 2, i, projection='3d')

            # Plot the surface
            surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='k', alpha=0.9)

            # Axis labels
            ax.set_xlabel('Номер координати (x3-x7)')
            ax.set_ylabel('Порядковий номер звуку')
            ax.set_zlabel('Значення')

            # Enforce integer ticks
            ax.set_xticks(np.arange(1, 6, 1))
            ax.set_zticks(np.arange(0, int(Z.max()) + 1, 1))

            # Set camera angle
            ax.view_init(elev=elev, azim=azim)
            axes.append(ax)

        # Add the Z-axis color legend (colorbar) shared across both plots
        cbar = fig.colorbar(surf, ax=axes, shrink=0.6, aspect=15, pad=0.05)
        cbar.set_label('Значення координати')

        # Add the sentence as a master title for the whole image
        display_title = sentence if len(sentence) < 70 else sentence[:67] + "..."
        fig.suptitle(f'Залежність координат фонем\n{display_title}', fontsize=14, y=0.95)

        # Save high-quality plot
        safe_name = f"plot_twister_{idx+1}.png"
        plt.savefig(out_path / safe_name, bbox_inches='tight', dpi=300)
        plt.close(fig)

    print("Plot generation complete.")
