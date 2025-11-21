from vispy import scene, app
import numpy as np
from .camera import DeterministicCamera
from .scene_primitives import (
    create_point_marker, 
    create_wireframe_box, 
    create_trail_line,
    compute_box_edges_3d,
    get_cluster_colormap,
    brighten_color,
    NEON_COLOR
)

class BaseGraph:
    def __init__(self, view, data: np.ndarray, labels: np.ndarray, use_cluster_colors=True, palette='tab20'):
        """
        Initialize a 3D graph visualization with live progressive plotting.
        
        Args:
            view: VisPy view to render into
            data: 3D position data (n_frames, 3)
            labels: Cluster labels for each frame (n_frames,)
            use_cluster_colors: If True, color by cluster
            palette: Matplotlib colormap name for cluster colors
        """
        self.view = view
        self.data = data
        self.labels = labels
        self.use_cluster_colors = use_cluster_colors
        
        # Set dark gray background
        view.bgcolor = '#1a1a1a'
        
        # Generate cluster color palette
        n_clusters = len(np.unique(labels))
        self.cluster_colors = get_cluster_colormap(max(n_clusters, 20), palette)
        
        # Points rendered progressively
        self.all_points_marker = scene.visuals.Markers(
            pos=np.zeros((1, 3)),
            size=5,
            face_color=(1, 1, 1, 1),
            edge_color=None,
            parent=view.scene,
            scaling=True
        )
        
        # Network connectivity lines (build up progressively)
        self.network_lines = scene.visuals.Line(
            pos=np.zeros((2, 3)),
            color=(1, 1, 1, 0.3),
            width=1.0,
            parent=view.scene,
            method='gl',
            connect='segments'
        )
        
        # Wireframe boxes (build up progressively)
        self.all_boxes_line = scene.visuals.Line(
            pos=np.zeros((2, 3)),
            color=(1, 1, 1, 0.5),
            width=1.0,
            parent=view.scene,
            method='gl',
            connect='segments'
        )
        
        # Current point highlight (glowing)
        self.current_marker = scene.visuals.Markers(
            pos=np.zeros((1, 3)),
            size=20,
            face_color=(1, 1, 1, 1),
            edge_color=(1, 1, 1, 0.5),
            edge_width=3,
            parent=view.scene,
            scaling=True
        )
        
        # Trail line
        self.trail_line = create_trail_line(view.scene)
        
        # Add coordinate grid
        self.grid = scene.visuals.GridLines(parent=view.scene, color=(0.3, 0.3, 0.3, 0.3))
        
        self.camera = DeterministicCamera(view)
        self.current_frame = 0
        self.trail_length = 100
        self.point_size = 0.01  # Tiny points
        self.box_size_base = 0.5
        self.plotted_frames = []  # Track frames with sound

    def update(self, frame_idx: int):
        """Update visualization - LIVE progressive plotting."""
        self.current_frame = frame_idx
        if frame_idx >= len(self.data):
            return

        # Get all points UP TO current frame (progressive)
        if frame_idx not in self.plotted_frames:
            self.plotted_frames.append(frame_idx)
        visible_indices = sorted(self.plotted_frames)
        visible_data = self.data[visible_indices]
        visible_labels = self.labels[visible_indices]
        n_visible = len(visible_data)
        
        # Generate colors for visible points
        if self.use_cluster_colors:
            point_colors = np.array([
                self.cluster_colors[visible_labels[i] % len(self.cluster_colors)]
                for i in range(n_visible)
            ])
        else:
            point_colors = np.array([NEON_COLOR] * n_visible)
        
        # Microscopic points
        point_size = self.point_size * 0.2  # Absolute minimum
        
        # Render visible points - NO EDGES
        self.all_points_marker.set_data(
            pos=visible_data,
            size=point_size,
            face_color=point_colors,
            edge_color=None,  # No edge/outline
            edge_width=0
        )
        
        # Generate wireframe boxes for visible points
        all_box_edges = []
        for i in range(n_visible):
            box_size = self.box_size_base * 1.2
            edges = compute_box_edges_3d(visible_data[i], box_size)
            all_box_edges.append(edges)
        
        if all_box_edges:
            all_edges = np.vstack(all_box_edges)
            self.all_boxes_line.set_data(
                pos=all_edges,
                color=(1.0, 1.0, 1.0, 0.3),
                width=1.0
            )
        
        # Build network connections progressively
        connection_edges = []
        connection_colors = []
        
        # Connect nearby points in same cluster (only for visible points)
        for i in range(n_visible):
            cluster_i = visible_labels[i]
            pos_i = visible_data[i]
            color_i = self.cluster_colors[cluster_i % len(self.cluster_colors)]
            
            # Check next few points
            for j in range(i + 1, min(i + 15, n_visible)):
                if visible_labels[j] == cluster_i:
                    pos_j = visible_data[j]
                    distance = np.linalg.norm(pos_i - pos_j)
                    
                    if distance < 2.5:
                        connection_edges.append(pos_i)
                        connection_edges.append(pos_j)
                        
                        line_color = tuple(color_i[:3]) + (0.4,)
                        connection_colors.append(line_color)
                        connection_colors.append(line_color)
        
        # Temporal connections (sequential points)
        for i in range(0, n_visible - 1, 3):
            pos_i = visible_data[i]
            pos_j = visible_data[i + 1]
            cluster_i = visible_labels[i]
            color_i = self.cluster_colors[cluster_i % len(self.cluster_colors)]
            
            connection_edges.append(pos_i)
            connection_edges.append(pos_j)
            
            line_color = tuple(color_i[:3]) + (0.3,)
            connection_colors.append(line_color)
            connection_colors.append(line_color)
        
        # Render network
        if connection_edges:
            edges_array = np.array(connection_edges)
            colors_array = np.array(connection_colors)
            self.network_lines.set_data(
                pos=edges_array,
                color=colors_array,
                width=1.5
            )
        
        # Highlight current point with glow
        pos = self.data[frame_idx:frame_idx+1]
        label = self.labels[frame_idx]
        
        if self.use_cluster_colors:
            point_color = self.cluster_colors[label % len(self.cluster_colors)]
        else:
            point_color = NEON_COLOR
        
        # Large glowing marker
        self.current_marker.set_data(
            pos=pos,
            size=self.point_size * 5.0,
            face_color=point_color,
            edge_color=tuple(point_color[:3]) + (0.5,),
            edge_width=4
        )
        
        # Bright trail
        start = max(0, frame_idx - self.trail_length)
        trail_pos = self.data[start:frame_idx+1]
        if len(trail_pos) > 1:
            trail_color = tuple(point_color[:3]) + (0.8,)
            self.trail_line.set_data(pos=trail_pos, color=trail_color, width=3.0)
        else:
            self.trail_line.set_data(pos=np.zeros((2, 3)), color=(0, 0, 0, 0))
        
        self.camera.update()

    def set_params(self, point_size, speed, trail_length):
        """Update visualization parameters."""
        self.point_size = point_size
        self.camera.set_speed(speed)
        self.trail_length = trail_length
    
    def reset(self):
        """Reset plotted frames for restart."""
        self.plotted_frames = []
    
    def toggle_color_mode(self, use_cluster_colors):
        """Toggle between cluster colors and unified neon."""
        self.use_cluster_colors = use_cluster_colors

