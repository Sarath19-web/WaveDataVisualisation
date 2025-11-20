from .renderer import BaseGraph

class TimbreGraph(BaseGraph):
    def __init__(self, view, data, labels):
        # Use 'viridis' palette for timbre space
        super().__init__(view, data, labels, use_cluster_colors=True, palette='viridis')
        # Scale to reasonable 3D range
        self.data = (self.data - 0.5) * 10
