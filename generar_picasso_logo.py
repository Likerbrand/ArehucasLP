import random

def generate_picasso_logo_svg(width=500, height=500):
    svg_elements = []

    # Background
    svg_elements.append(f'<rect x="0" y="0" width="{width}" height="{height}" fill="#2c3e50"/>') # Dark blue-grey background

    # Define a palette inspired by Picasso's cubist period (more earthy/muted, but with some bold accents)
    palette = [
        "#e74c3c", # Accent red
        "#f39c12", # Orange
        "#3498db", # Blue
        "#2ecc71", # Green
        "#9b59b6", # Purple
        "#ecf0f1", # Light grey
        "#bdc3c7", # Medium grey
        "#7f8c8d", # Dark grey
        "#1abc9c", # Turquoise
        "#d35400", # Dark orange
    ]

    # Number of main shapes
    num_shapes = 20

    for _ in range(num_shapes):
        shape_type = random.choice(['rect', 'circle', 'polygon'])
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(50, 200)
        rotation = random.randint(0, 360)
        fill_color = random.choice(palette)
        opacity = random.uniform(0.4, 0.9)
        stroke_color = random.choice(palette)
        stroke_width = random.randint(0, 3)

        if shape_type == 'rect':
            svg_elements.append(
                f'<rect x="{x - size/2}" y="{y - size/2}" width="{size}" height="{size}" '
                f'fill="{fill_color}" opacity="{opacity}" stroke="{stroke_color}" stroke-width="{stroke_width}" '
                f'transform="rotate({rotation}, {x}, {y})" />'
            )
        elif shape_type == 'circle':
            svg_elements.append(
                f'<circle cx="{x}" cy="{y}" r="{size/2}" '
                f'fill="{fill_color}" opacity="{opacity}" stroke="{stroke_color}" stroke-width="{stroke_width}" />'
            )
        elif shape_type == 'polygon':
            # Create a random triangle or more complex polygon
            points = []
            num_points = random.randint(3, 6) # 3 to 6 points for complexity
            for _ in range(num_points):
                px = x + random.randint(-size//2, size//2)
                py = y + random.randint(-size//2, size//2)
                points.append(f"{px},{py}")
            points_str = " ".join(points)

            svg_elements.append(
                f'<polygon points="{points_str}" '
                f'fill="{fill_color}" opacity="{opacity}" stroke="{stroke_color}" stroke-width="{stroke_width}" '
                f'transform="rotate({rotation}, {x}, {y})" />'
            )

    svg_content = f'''
<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
    {"\n    ".join(svg_elements)}
</svg>
    '''
    return svg_content

# Generate the SVG content
svg_code = generate_picasso_logo_svg()

# Save to file
with open("picasso_logo.svg", "w") as f:
    f.write(svg_code)

print("Fichero picasso_logo.svg generado con éxito.")
