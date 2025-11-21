with open('vis/renderer.py', 'r') as f:
    lines = f.readlines()

# Find the line with toggle_color_mode and insert reset method before it
new_lines = []
for i, line in enumerate(lines):
    if 'def toggle_color_mode' in line:
        # Insert reset method before toggle_color_mode
        new_lines.append('    def reset(self):\n')
        new_lines.append('        """Reset plotted frames for restart."""\n')
        new_lines.append('        self.plotted_frames = []\n')
        new_lines.append('    \n')
    new_lines.append(line)

with open('vis/renderer.py', 'w') as f:
    f.writelines(new_lines)

print("Added reset method")
