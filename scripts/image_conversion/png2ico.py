import sys
from PIL import Image

def png_to_ico(png_path, ico_path, sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256), (512, 512)]):
    """
    Convert a PNG image to an ICO file with specified sizes.

    :param png_path: Path to the input PNG file.
    :param ico_path: Path to the output ICO file.
    :param sizes: List of tuples indicating the resolutions to include in the ICO file.
    """
    img = Image.open(png_path)
    img.save(ico_path, format='ICO', sizes=sizes)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_png_to_ico.py <input_png_file> <output_ico_file>")
        sys.exit(1)
    
    png_path = sys.argv[1]
    ico_path = sys.argv[2]
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256), (512, 512)]  # Resolutions you want in the ICO file

    try:
        png_to_ico(png_path, ico_path, sizes)
        print(f"Converted {png_path} to {ico_path} with sizes {sizes}")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)