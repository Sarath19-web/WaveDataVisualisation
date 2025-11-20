# Lucio Arese Birdsong Visualization - Implementation Guide

## Current Implementation Status

### ✅ What We Have Implemented Correctly

1. **Colored Markers (Points)**
   - Each point colored by cluster label using scientific palettes
   - Timbre Space: `viridis` palette
   - Pitch-Class Space: `Spectral` palette  
   - Centroid-Amplitude: `tab20` palette
   - Points render progressively as audio plays

2. **White Wireframe Boxes**
   - Pure white (1.0, 1.0, 1.0, 1.0) cubic wireframes
   - Centered around each point
   - Deterministic sizing (scales with point size parameter)
   - Sharp edges, no glow or blur

3. **Colored Trail Lines**
   - Lines match the point's cluster color
   - Full opacity (1.0) for visibility
   - 3px width for clarity
   - Connect recent points (configurable trail length)

4. **Pure Black Background**
   - No gradients, textures, or borders
   - Three horizontal panels with clean separation

5. **Progressive Rendering**
   - Points and boxes appear one-by-one as audio plays
   - Builds up visualization over time
   - Current point highlighted (2x size)

### Current Visual Structure

```
For each frame:
  1. Render all points UP TO current frame (colored by cluster)
  2. Render white wireframe boxes around each point
  3. Render colored trail connecting recent points
  4. Highlight current point (larger, same cluster color)
  5. Update camera position (deterministic orbit)
```

### Rendering Order (Back to Front)
1. **Trail lines** (colored, behind everything)
2. **All previous points** (colored markers)
3. **All wireframe boxes** (white, around each point)
4. **Current point highlight** (larger colored marker)

### Configuration
- Point size: 5 (default), adjustable 1-20
- Box size: 1.5 * point_size * 2.5
- Trail width: 3.0px
- Trail length: 50 frames (default), adjustable 0-500
- Camera speed: Deterministic orbit

### Technical Details

**File Structure:**
- `vis/scene_primitives.py` - Color palette generation, box edge computation
- `vis/renderer.py` - BaseGraph with progressive rendering
- `vis/graph_timbre.py` - Viridis palette
- `vis/graph_pitch_class.py` - Spectral palette
- `vis/graph_centroid_amp.py` - Tab20 palette

**Key Functions:**
- `compute_box_edges_3d(center, size)` - Generates 12 edges for cube wireframe
- `get_cluster_colormap(n_clusters, palette)` - Scientific color palettes
- `update(frame_idx)` - Progressive rendering of points up to current frame

### What Matches Lucio Arese's Style

✅ Vivid, multi-colored markers (cluster-based)
✅ Pure white wireframe boxes around each point
✅ Colored trail lines (not white)
✅ Pure black background
✅ Three horizontal panels
✅ Minimalist, scientific aesthetic
✅ Deterministic sizing and coloring
✅ Progressive frame-by-frame rendering
✅ No glow, blur, or transparency effects (except trail at 1.0 opacity)

### Current Parameters

```python
# Default values
point_size = 5
box_size_base = 1.5
box_multiplier = 2.5  # Makes boxes larger than points
trail_width = 3.0
trail_opacity = 1.0  # Full opacity
```

### Color Palettes by Panel

1. **Timbre Space** (Left panel)
   - Palette: `viridis`
   - Colors: Blue → Green → Yellow gradient
   - Maps cluster labels to continuous color scale

2. **Pitch-Class Space** (Center panel)
   - Palette: `Spectral`
   - Colors: Rainbow spectrum (Red → Orange → Yellow → Green → Blue → Purple)
   - Maps cluster labels to spectral colors

3. **Centroid-Amplitude** (Right panel)
   - Palette: `tab20`
   - Colors: 20 distinct categorical colors
   - Maps cluster labels to discrete color set

### Usage

```bash
# Generate test audio
python make_chirp.py

# Analyze audio file
python run_app.py --analyze data/audio/bulbul_1.wav

# Run visualization demo
python run_app.py --demo data/audio/bulbul_1.wav
```

### Controls

- **PLAY** - Start audio playback and progressive visualization
- **PAUSE** - Pause playback
- **RESTART** - Reset to beginning
- **Point Size** - Adjust marker and box size (1-20)
- **Camera Speed** - Adjust orbit speed (0-5.0)
- **Trail Length** - Number of recent points to connect (0-500)

## Summary

The implementation now correctly matches Lucio Arese's aesthetic:
- **Colored points** (cluster-based scientific palettes)
- **White wireframe boxes** (pure white, centered on each point)
- **Colored trails** (matching point colors, not white)
- **Progressive rendering** (builds up as audio plays)
- **Pure black background** (no effects)
- **Minimalist scientific UI** (clean controls, no clutter)
