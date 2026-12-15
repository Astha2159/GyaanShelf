"""
Auto-generate book cover images with title, author, and category
"""

import os
from PIL import Image, ImageDraw, ImageFont
import random
from datetime import datetime

# Color schemes for different categories
CATEGORY_COLORS = {
    'Fiction': {'bg': '#1a472a', 'accent': '#ff6b6b'},
    'Non-Fiction': {'bg': '#1a3a52', 'accent': '#4ecdc4'},
    'Science': {'bg': '#2d1b4e', 'accent': '#a29bfe'},
    'History': {'bg': '#4a2c2a', 'accent': '#ffa502'},
    'Biography': {'bg': '#1b3a4e', 'accent': '#74b9ff'},
    'Mystery': {'bg': '#0d0d0d', 'accent': '#e84393'},
    'Romance': {'bg': '#4a1a2e', 'accent': '#ff006e'},
    'Self-Help': {'bg': '#1a4d2e', 'accent': '#95d5b2'},
    'Technology': {'bg': '#0b2d45', 'accent': '#00d4ff'},
    'Children': {'bg': '#d4a574', 'accent': '#f77f00'},
    'Comics': {'bg': '#ffbe0b', 'accent': '#000000'},
    'Other': {'bg': '#2d2d2d', 'accent': '#FFD700'},
}

def generate_book_cover(title, author, category, book_id, upload_folder):
    """
    Generate a beautiful book cover image automatically
    
    Args:
        title: Book title
        author: Author name
        category: Book category
        book_id: Book ID for filename
        upload_folder: Path to uploads folder
    
    Returns:
        filename: Generated image filename
    """
    try:
        # Get colors for category
        colors = CATEGORY_COLORS.get(category, CATEGORY_COLORS['Other'])
        bg_color = colors['bg']
        accent_color = colors['accent']
        
        # Convert hex to RGB
        bg_rgb = tuple(int(bg_color[i:i+2], 16) for i in (1, 3, 5))
        accent_rgb = tuple(int(accent_color[i:i+2], 16) for i in (1, 3, 5))
        
        # Create image (standard book cover ratio 3:4)
        width, height = 300, 400
        img = Image.new('RGB', (width, height), color=bg_rgb)
        draw = ImageDraw.Draw(img)
        
        # Add decorative gradient-like effect
        for i in range(10):
            y_pos = i * (height // 10)
            alpha = int(40 + (i * 5))
            overlay_color = (
                min(255, bg_rgb[0] + alpha),
                min(255, bg_rgb[1] + alpha),
                min(255, bg_rgb[2] + alpha)
            )
            draw.rectangle(
                [(0, y_pos), (width, y_pos + (height // 10))],
                fill=overlay_color
            )
        
        # Add accent color bars at top and bottom
        bar_height = 30
        draw.rectangle([(0, 0), (width, bar_height)], fill=accent_rgb)
        draw.rectangle([(0, height - bar_height), (width, height)], fill=accent_rgb)
        
        # Add category badge
        badge_padding = 10
        badge_x = badge_padding
        badge_y = bar_height + badge_padding
        draw.rectangle(
            [(badge_x, badge_y), (badge_x + 120, badge_y + 25)],
            fill=accent_rgb
        )
        
        try:
            # Try to use system fonts, fallback to default
            category_font = ImageFont.truetype("arial.ttf", 12)
        except:
            category_font = ImageFont.load_default()
        
        draw.text(
            (badge_x + 8, badge_y + 5),
            category.upper(),
            fill='white',
            font=category_font
        )
        
        # Add title (wrap text)
        try:
            title_font = ImageFont.truetype("arial.ttf", 14)
            author_font = ImageFont.truetype("arial.ttf", 10)
        except:
            title_font = ImageFont.load_default()
            author_font = ImageFont.load_default()
        
        # Wrap title text
        title_lines = wrap_text(title, 25)
        title_y = 100
        for line in title_lines:
            draw.text(
                (20, title_y),
                line,
                fill='white',
                font=title_font
            )
            title_y += 35
        
        # Add author name
        author_y = height - bar_height - 50
        draw.text(
            (20, author_y),
            f"by {author}",
            fill='#cccccc',
            font=author_font
        )
        
        # Add GyaanShelf branding
        try:
            brand_font = ImageFont.truetype("arial.ttf", 11)
        except:
            brand_font = ImageFont.load_default()
        
        draw.text(
            (20, height - bar_height + 8),
            "GyaanShelf",
            fill='white',
            font=brand_font
        )
        
        # Save image
        filename = f'book_{book_id}_{datetime.now().timestamp()}.jpg'
        filepath = os.path.join(upload_folder, filename)
        
        img.save(filepath, 'JPEG', quality=85, optimize=True)
        
        return filename
        
    except Exception as e:
        print(f"Error generating cover: {str(e)}")
        import traceback
        traceback.print_exc()
        return None


def wrap_text(text, max_length):
    """Wrap text to fit within max_length characters per line"""
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        if len(' '.join(current_line + [word])) <= max_length:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines
