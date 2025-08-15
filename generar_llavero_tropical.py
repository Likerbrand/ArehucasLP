import random

def generate_tropical_keychain_svg_pro(text="TROPICAL", width=120, height=50, corner_radius=15, hole_radius=4):
    # Define IDs for gradients
    bg_gradient_id = "tropicalGradient"
    text_gradient_id = "textGradient"

    # Define colors for a richer tropical feel
    color1 = "#1abc9c"  # Turquoise
    color2 = "#2ecc71"  # Emerald Green
    color3 = "#f1c40f"  # Sunflower Yellow
    color4 = "#e67e22"  # Carrot Orange
    color5 = "#e74c3c"  # Alizarin Red

    # Calculate text position (centered)
    text_x = width / 2
    text_y = height / 2 + 7 # Adjust for vertical centering of text

    # Calculate hole position (top-left corner, slightly more integrated)
    hole_cx = hole_radius + 8
    hole_cy = hole_radius + 8

    # Base shape path (a rounded rectangle with a slight organic curve)
    # This is a simplified organic shape, for true organic, a designer would draw it.
    # For code, we can make a rounded rect and add a subtle wave effect if desired.
    # Let's stick to a rounded rect for simplicity in code, but with larger radius.
    base_path = f'M {corner_radius},0 H {width - corner_radius} A {corner_radius},{corner_radius} 0 0 1 {width},{corner_radius} V {height - corner_radius} A {corner_radius},{corner_radius} 0 0 1 {width - corner_radius},{height} H {corner_radius} A {corner_radius},{corner_radius} 0 0 1 0,{height - corner_radius} V {corner_radius} A {corner_radius},{corner_radius} 0 0 1 {corner_radius},0 Z'

    svg_content = f'''
<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <!-- Linear Gradient for Background -->
        <linearGradient id="{bg_gradient_id}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:{color1};stop-opacity:1" />
            <stop offset="100%" style="stop-color:{color2};stop-opacity:1" />
        </linearGradient>

        <!-- Linear Gradient for Text -->
        <linearGradient id="{text_gradient_id}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:{color3};stop-opacity:1" />
            <stop offset="100%" style="stop-color:{color4};stop-opacity:1" />
        </linearGradient>

        <!-- Simple Tropical Pattern (e.g., a subtle palm leaf) - as a path -->
        <path id="palmLeaf" d="M 0,0 C 10,5 5,15 15,20 C 10,15 15,5 0,0 Z" fill="{color5}" opacity="0.1"/>
    </defs>

    <!-- Keychain Base with Gradient -->
    <rect x="0" y="0" width="{width}" height="{height}" rx="{corner_radius}" ry="{corner_radius}" fill="url(#{bg_gradient_id})"/>

    <!-- Subtle Tropical Pattern Overlay (repeated) -->
    <use href="#palmLeaf" x="10" y="10" transform="scale(0.8) rotate(20)"/>
    <use href="#palmLeaf" x="{width - 20}" y="{height - 20}" transform="scale(0.6) rotate(150)"/>
    <use href="#palmLeaf" x="{width / 2}" y="{height / 2}" transform="scale(0.7) rotate(90)"/>

    <!-- Text with Gradient and Stroke -->
    <text x="{text_x}" y="{text_y}" font-family="'Arial Black', Arial, sans-serif" font-size="28" font-weight="bold" 
          fill="url(#{text_gradient_id})" stroke="{color5}" stroke-width="1.5" 
          text-anchor="middle" alignment-baseline="middle">{text}</text>

    <!-- Hole for the ring -->
    <circle cx="{hole_cx}" cy="{hole_cy}" r="{hole_radius}" fill="#34495e"/>
</svg>
    '''
    return svg_content

# Generate the SVG content for the improved keychain
svg_code = generate_tropical_keychain_svg_pro()

# Save to file
with open("llavero_tropical_mejorado.svg", "w") as f:
    f.write(svg_code)

print("Fichero llavero_tropical_mejorado.svg generado con éxito.")