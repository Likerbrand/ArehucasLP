

import math

def generate_complex_mandala_svg(num_lines=100, radius=200, line_length=150, stroke_width=1, center_x=250, center_y=250):
    svg_elements = []
    
    # Add a central circle
    svg_elements.append(f'<circle cx="{center_x}" cy="{center_y}" r="30" fill="#FFD700" opacity="0.8"/>')

    for i in range(num_lines):
        angle = (360 / num_lines) * i
        
        # Calculate start and end points for the line
        # Start point is closer to the center
        x1 = center_x + (radius - line_length) * math.cos(math.radians(angle))
        y1 = center_y + (radius - line_length) * math.sin(math.radians(angle))
        
        # End point is further from the center
        x2 = center_x + radius * math.cos(math.radians(angle))
        y2 = center_y + radius * math.sin(math.radians(angle))
        
        # Vary color based on angle
        hue = (angle + 180) % 360 # Shift hue for more vibrant colors
        color = f"hsl({hue}, 70%, 60%)"
        
        # Vary opacity
        opacity = 0.3 + (i / num_lines) * 0.7 # Lines further along the loop are more opaque
        
        svg_elements.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{color}" stroke-width="{stroke_width}" opacity="{opacity}" '
            f'transform="rotate({angle}, {center_x}, {center_y})" />'
        )

    svg_content = f'''
<svg width="500" height="500" viewBox="0 0 500 500" xmlns="http://www.w3.org/2000/svg">
    <rect x="0" y="0" width="500" height="500" fill="#2c3e50"/> <!-- Dark background -->
    {"\n    ".join(svg_elements)}
</svg>
    '''
    return svg_content

# Generate the SVG content
svg_code = generate_complex_mandala_svg()

# Save to file
with open("mandala_abstracta.svg", "w") as f:
    f.write(svg_code)

print("Fichero mandala_abstracta.svg generado con éxito.")

