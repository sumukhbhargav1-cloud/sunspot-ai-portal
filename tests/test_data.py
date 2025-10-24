import pytest
import os
import tempfile
import numpy as np
from src.data.preprocess import DataPreprocessor, SunspotDataset
import torch

class TestDataPreprocessing:
    def test_sunspot_dataset_creation(self):
        """Test SunspotDataset creation and basic functionality"""
        # Create dummy data
        images = [np.random.rand(224, 224, 3).astype(np.uint8) for _ in range(10)]
        labels = [0 if i < 5 else 1 for i in range(10)]
        
        dataset = SunspotDataset(images, labels, task='classification')
        
        assert len(dataset) == 10
        image, label = dataset[0]
        assert image.shape == (224, 224, 3)
        assert label in [0, 1]
    
    def test_preprocessor_initialization(self):
        """Test DataPreprocessor initialization"""
        preprocessor = DataPreprocessor(image_size=224, random_seed=42)
        
        assert preprocessor.image_size == 224
        assert preprocessor.random_seed == 42
        assert hasattr(preprocessor, 'normalize')
    
    def test_augmentation_transforms(self):
        """Test data augmentation transforms"""
        preprocessor = DataPreprocessor(image_size=224)
        
        train_transform = preprocessor.create_augmentation_transform(is_training=True)
        val_transform = preprocessor.create_augmentation_transform(is_training=False)
        
        # Test that transforms are created
        assert train_transform is not None
        assert val_transform is not None
        
        # Test transform composition
        dummy_image = np.random.rand(224, 224, 3).astype(np.uint8)
        transformed = train_transform(dummy_image)
        assert transformed.shape == (3, 224, 224)  # CHW format
    
    def test_fits_loading_error_handling(self):
        """Test error handling for invalid FITS files"""
        preprocessor = DataPreprocessor()
        
        # Test with non-existent file
        result = preprocessor.load_fits_to_image('/invalid/path/file.fits')
        assert result is None

class TestModelTraining:
    def test_regression_model_architecture(self):
        """Test regression model architecture"""
        from src.models.train_regression import RegressionCNN
        
        model = RegressionCNN('resnet50')
        assert model is not None
        assert hasattr(model, 'backbone')
        assert hasattr(model, 'regressor')
        
        # Test forward pass with dummy data
        dummy_input = torch.randn(2, 3, 224, 224)
        output = model(dummy_input)
        assert output.shape == (2,)  # Batch size 2
    
    def test_classification_model_architecture(self):
        """Test classification model architecture"""
        from src.models.train_classification import ClassificationCNN
        
        model = ClassificationCNN('resnet50', num_classes=2)
        assert model is not None
        assert hasattr(model, 'backbone')
        assert hasattr(model, 'classifier')
        
        # Test forward pass with dummy data
        dummy_input = torch.randn(2, 3, 224, 224)
        output = model(dummy_input)
        assert output.shape == (2, 2)  # Batch size 2, 2 classes

class TestAPIEndpoints:
    def test_health_endpoint(self, test_client):
        """Test health check endpoint"""
        response = test_client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
    
    def test_runs_count_endpoint(self, test_client):
        """Test runs count endpoint"""
        response = test_client.get("/runs/count")
        assert response.status_code == 200
        data = response.json()
        assert "total_reports" in data
        assert isinstance(data["total_reports"], int)

@pytest.fixture
def test_client():
    """Create test client for FastAPI"""
    from src.app.main import app
    from fastapi.testclient import TestClient
    return TestClient(app)

@pytest.fixture
def sample_image():
    """Create a sample image for testing"""
    import io
    from PIL import Image
    
    image = Image.new('RGB', (224, 224), color='red')
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='JPEG')
    img_byte_arr.seek(0)
    return img_byte_arr.getvalue()