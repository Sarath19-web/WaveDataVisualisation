from .renderer import BaseGraph

class PitchClassGraph(BaseGraph):
    def __init__(self, view, data, labels):
        # Use 'Spectral' palette for pitch-class space
        super().__init__(view, data, labels, use_cluster_colors=True, palette='Spectral')
        self.data = (self.data - 0.5) * 10
