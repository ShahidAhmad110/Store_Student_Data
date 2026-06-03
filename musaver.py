import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm


def plot_harker_clean(csv_file, x_element, y_element):
    """
    Plot a clean, professional Harker diagram with points colored by Rock-type
    and a legend outside the plot.
    """
    # Load CSV and clean columns
    df = pd.read_csv(csv_file)
    df.columns = df.columns.str.strip()

    # Check required columns
    for col in ['Sample', 'Rock-type', x_element, y_element]:
        if col not in df.columns:
            raise ValueError(f"Column '{col}' not found in CSV!")

    # Unique rock types
    rocks = df['Rock-type'].unique()

    # Dynamic colors
    cmap = cm.get_cmap('tab20', len(rocks))
    rock_colors = {rock: cmap(i) for i, rock in enumerate(rocks)}

    # Create figure
    plt.figure(figsize=(10, 7))

    # Plot points by Rock-type
    for rock in rocks:
        rock_data = df[df['Rock-type'] == rock]
        plt.scatter(
            rock_data[x_element], rock_data[y_element],
            s=80, alpha=0.8, edgecolor='k',
            color=rock_colors[rock], label=rock
        )

    # Labels and title
    plt.xlabel(f"{x_element} (wt%)", fontsize=12)
    plt.ylabel(f"{y_element} (wt%)", fontsize=12)
    plt.title(f"Harker Diagram: {x_element} vs {y_element}", fontsize=14)

    # Grid
    plt.grid(True, linestyle='--', alpha=0.4)

    # Legend outside the plot (right side)
    plt.legend(title="Rock-type", bbox_to_anchor=(1.05, 1), loc='upper left')

    # Optional: remove sample annotations for clean view
    # If you want sample names, uncomment the next 3 lines:
    # for i, sample in enumerate(df['Sample']):
    #     plt.text(df[x_element][i]+0.1, df[y_element][i]+0.1, sample, fontsize=7)

    plt.tight_layout()
    plt.show()


# Example usage
plot_harker_clean("/home/musa/Downloads/rcc6.csv", "SiO2", "Al2O3")