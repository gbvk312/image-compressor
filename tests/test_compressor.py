import os
import pytest
from PIL import Image
from src.utils.compressor import ImageCompressor

@pytest.fixture
def sample_image(tmp_path):
    """
    Creates a sample image for testing.
    """
    image_path = tmp_path / "test_image.jpg"
    # Create a large image to compress later
    img = Image.new("RGB", (1000, 1000), color="red")
    img.save(image_path, "JPEG", quality=95)
    return str(image_path)

def test_compress_single_image(sample_image, tmp_path):
    """
    Tests compressing a single image to a target size.
    """
    compressor = ImageCompressor(step=5, max_iterations=20)
    target_size_kb = 50.0 # Target 50KB
    output_path = str(tmp_path / "compressed_test.jpg")
    
    # Run compression
    final_path, final_size_kb = compressor.compress(sample_image, target_size_kb, output_path=output_path)
    
    # Check if file exists
    assert os.path.exists(final_path)
    # Final size should be close to or less than target (depending on PIL quality constraints)
    # The iterative compressor should try to get as close as possible
    assert final_size_kb <= target_size_kb * 1.5 # Allow some margin for very small targets

def test_get_images_in_folder(tmp_path):
    """
    Tests recursive folder scanning for images.
    """
    # Create some mock images in subfolders
    (tmp_path / "subdir").mkdir()
    (tmp_path / "img1.jpg").touch()
    (tmp_path / "subdir" / "img2.png").touch()
    (tmp_path / "subdir" / "not_an_image.txt").touch()

    images = ImageCompressor.get_images_in_folder(str(tmp_path))
    
    assert len(images) == 2
    assert any("img1.jpg" in img for img in images)
    assert any("img2.png" in img for img in images)
    assert not any("not_an_image.txt" in img for img in images)
