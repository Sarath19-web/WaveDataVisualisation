from vispy import scene
import numpy as np
import matplotlib.pyplot as plt

# Default unified neon green color
NEON_COLOR = (0.2, 1.0, 0.2, 1.0)
LINE_WIDTH = 1.5

def get_cluster_colormap(n_clusters=20, palette='tab20'):
    """
    Generate a scientific color palette for cluster visualization.
    
    Args:
        n_clusters: Number of distinct colors needed
        palette: Matplotlib colormap name ('tab20', 'viridis', 'plasma', 'Spectral', etc.)
    
    Returns:
        numpy array of shape (n_clusters, 4) with RGBA colors
    """
    cmap = plt.get_cmap(palette)
    colors = []
    for i in range(n_clusters):
        rgba = cmap(i / n_clusters if palette in ['viridis', 'plasma', 'Spectral'] else i % n_clusters)
        colors.append(rgba)
    return np.array(colors)

def brighten_color(color, factor=1.3):
    """
    Brighten a color for edge/box contrast.
    
    Args:
        color: RGBA tuple
        factor: Brightness multiplier (>1 brightens, <1 darkens)
    
    Returns:
        Brightened RGBA color
    """
    r, g, b, a = color
    return (min(r * factor, 1.0), min(g * factor, 1.0), min(b * factor, 1.0), a)

def create_point_marker(parent):
    """Create a marker for rendering colored points."""
    marker = scene.visuals.Markers(
        pos=np.zeros((1, 3)),
        size=10,
        face_color=NEON_COLOR,
        edge_color=None,
        parent=parent,
        scaling=True
    )
    return marker

def create_wireframe_box(parent):
    """Create a line visual for rendering wireframe boxes around points."""
    line = scene.visuals.Line(
        pos=np.zeros((2, 3)),
        color=NEON_COLOR,
        width=LINE_WIDTH,
        parent=parent,
        method='gl',
        connect='segments'
    )
    return line

def create_trail_line(parent):
    """Create a line visual for rendering point trails."""
    line = scene.visuals.Line(
        pos=np.zeros((2, 3)),
        color=NEON_COLOR,
        width=LINE_WIDTH,
        parent=parent,
        method='gl',
        connect='strip'
    )
    return line

def compute_box_edges_3d(center, size):
    """
    Compute the 12 edges of a wireframe cube centered at 'center' with side length 'size'.
    Returns an array of shape (24, 3) for 12 line segments (2 points each).
    """
    x, y, z = center
    s = size / 2.0
    
    # 8 corners of the cube
    corners = np.array([
        [x - s, y - s, z - s],  # 0
        [x + s, y - s, z - s],  # 1
        [x + s, y + s, z - s],  # 2
        [x - s, y + s, z - s],  # 3
        [x - s, y - s, z + s],  # 4
        [x + s, y - s, z + s],  # 5
        [x + s, y + s, z + s],  # 6
        [x - s, y + s, z + s],  # 7
    ])
    
    # 12 edges connecting the corners
    edge_indices = [
        # Bottom face
        (0, 1), (1, 2), (2, 3), (3, 0),
        # Top face
        (4, 5), (5, 6), (6, 7), (7, 4),
        # Vertical edges
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]
    
    edges = []
    for i, j in edge_indices:
        edges.append(corners[i])
        edges.append(corners[j])
    
    return np.array(edges)
