from .renderer import BaseGraph

class CentroidAmpGraph(BaseGraph):
    def __init__(self, view, data, labels):
        # Use 'tab20' palette for centroid-amplitude space
        super().__init__(view, data, labels, use_cluster_colors=True, palette='tab20')
        self.data = (self.data - 0.5) * 10
