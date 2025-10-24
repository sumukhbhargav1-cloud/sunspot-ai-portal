#!/usr/bin/env python3
"""
Enhanced training with proper validation and metrics
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report, confusion_matrix
import os
import json
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ModelValidator:
    def __init__(self, task='regression'):
        self.task = task
        self.metrics_history = {}

    def calculate_regression_metrics(self, y_true, y_pred):
        """Calculate comprehensive regression metrics"""
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(y_true - y_pred))
        r2 = r2_score(y_true, y_pred)

        # Calculate error percentages
        mean_true = np.mean(y_true)
        rmse_percentage = (rmse / mean_true) * 100 if mean_true != 0 else float('inf')
        mae_percentage = (mae / mean_true) * 100 if mean_true != 0 else float('inf')

        return {
            'mse': float(mse),
            'rmse': float(rmse),
            'mae': float(mae),
            'r2': float(r2),
            'rmse_percentage': float(rmse_percentage),
            'mae_percentage': float(mae_percentage),
            'predictions_vs_actual': {
                'true': y_true.tolist(),
                'predicted': y_pred.tolist()
            }
        }

    def calculate_classification_metrics(self, y_true, y_pred, y_proba=None):
        """Calculate comprehensive classification metrics"""
        accuracy = accuracy_score(y_true, y_pred)
        report = classification_report(y_true, y_pred, output_dict=True)
        cm = confusion_matrix(y_true, y_pred)

        metrics = {
            'accuracy': float(accuracy),
            'precision': float(report['weighted avg']['precision']),
            'recall': float(report['weighted avg']['recall']),
            'f1_score': float(report['weighted avg']['f1-score']),
            'confusion_matrix': cm.tolist(),
            'class_report': report
        }

        if y_proba is not None:
            metrics['confidence_scores'] = y_proba.tolist()

        return metrics

    def plot_training_history(self, history, model_name, save_path='logs/'):
        """Plot comprehensive training history"""
        os.makedirs(save_path, exist_ok=True)

        if self.task == 'regression':
            fig, axes = plt.subplots(2, 2, figsize=(15, 10))

            # Loss curves
            axes[0, 0].plot(history['train_loss'], label='Training Loss')
            axes[0, 0].plot(history['val_loss'], label='Validation Loss')
            axes[0, 0].set_title(f'{model_name} - Loss Curves')
            axes[0, 0].set_xlabel('Epoch')
            axes[0, 0].set_ylabel('MSE Loss')
            axes[0, 0].legend()
            axes[0, 0].grid(True)

            # R² score
            axes[0, 1].plot(history['train_r2'], label='Training R²')
            axes[0, 1].plot(history['val_r2'], label='Validation R²')
            axes[0, 1].set_title(f'{model_name} - R² Score')
            axes[0, 1].set_xlabel('Epoch')
            axes[0, 1].set_ylabel('R² Score')
            axes[0, 1].legend()
            axes[0, 1].grid(True)

            # MAE
            axes[1, 0].plot(history['train_mae'], label='Training MAE')
            axes[1, 0].plot(history['val_mae'], label='Validation MAE')
            axes[1, 0].set_title(f'{model_name} - MAE')
            axes[1, 0].set_xlabel('Epoch')
            axes[1, 0].set_ylabel('MAE (Gauss)')
            axes[1, 0].legend()
            axes[1, 0].grid(True)

            # Learning rate
            if 'learning_rate' in history:
                axes[1, 1].plot(history['learning_rate'])
                axes[1, 1].set_title(f'{model_name} - Learning Rate')
                axes[1, 1].set_xlabel('Epoch')
                axes[1, 1].set_ylabel('Learning Rate')
                axes[1, 1].grid(True)

        else:  # classification
            fig, axes = plt.subplots(2, 2, figsize=(15, 10))

            # Loss curves
            axes[0, 0].plot(history['train_loss'], label='Training Loss')
            axes[0, 0].plot(history['val_loss'], label='Validation Loss')
            axes[0, 0].set_title(f'{model_name} - Loss Curves')
            axes[0, 0].set_xlabel('Epoch')
            axes[0, 0].set_ylabel('Cross Entropy Loss')
            axes[0, 0].legend()
            axes[0, 0].grid(True)

            # Accuracy
            axes[0, 1].plot(history['train_accuracy'], label='Training Accuracy')
            axes[0, 1].plot(history['val_accuracy'], label='Validation Accuracy')
            axes[0, 1].set_title(f'{model_name} - Accuracy')
            axes[0, 1].set_xlabel('Epoch')
            axes[0, 1].set_ylabel('Accuracy')
            axes[0, 1].legend()
            axes[0, 1].grid(True)

            # F1 Score
            axes[1, 0].plot(history['train_f1'], label='Training F1')
            axes[1, 0].plot(history['val_f1'], label='Validation F1')
            axes[1, 0].set_title(f'{model_name} - F1 Score')
            axes[1, 0].set_xlabel('Epoch')
            axes[1, 0].set_ylabel('F1 Score')
            axes[1, 0].legend()
            axes[1, 0].grid(True)

            # Learning rate
            if 'learning_rate' in history:
                axes[1, 1].plot(history['learning_rate'])
                axes[1, 1].set_title(f'{model_name} - Learning Rate')
                axes[1, 1].set_xlabel('Epoch')
                axes[1, 1].set_ylabel('Learning Rate')
                axes[1, 1].grid(True)

        plt.tight_layout()
        plt.savefig(f'{save_path}/{model_name}_training_metrics.png', dpi=300, bbox_inches='tight')
        plt.close()

    def plot_predictions_vs_actual(self, y_true, y_pred, model_name, save_path='logs/'):
        """Plot predictions vs actual values"""
        os.makedirs(save_path, exist_ok=True)

        if self.task == 'regression':
            plt.figure(figsize=(10, 8))

            # Scatter plot
            plt.subplot(2, 2, 1)
            plt.scatter(y_true, y_pred, alpha=0.6)
            plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--', lw=2)
            plt.xlabel('Actual Values')
            plt.ylabel('Predicted Values')
            plt.title(f'{model_name} - Predictions vs Actual')

            # Residuals plot
            plt.subplot(2, 2, 2)
            residuals = y_true - y_pred
            plt.scatter(y_pred, residuals, alpha=0.6)
            plt.axhline(y=0, color='r', linestyle='--')
            plt.xlabel('Predicted Values')
            plt.ylabel('Residuals')
            plt.title(f'{model_name} - Residuals')

            # Error distribution
            plt.subplot(2, 2, 3)
            plt.hist(residuals, bins=20, alpha=0.7, edgecolor='black')
            plt.xlabel('Prediction Error')
            plt.ylabel('Frequency')
            plt.title(f'{model_name} - Error Distribution')

            # Q-Q plot for normality
            plt.subplot(2, 2, 4)
            from scipy import stats
            stats.probplot(residuals, dist="norm", plot=plt)
            plt.title(f'{model_name} - Q-Q Plot')

        else:  # classification
            plt.figure(figsize=(12, 5))

            # Confusion matrix
            plt.subplot(1, 2, 1)
            cm = confusion_matrix(y_true, y_pred)
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
            plt.xlabel('Predicted')
            plt.ylabel('Actual')
            plt.title(f'{model_name} - Confusion Matrix')

            # Class distribution
            plt.subplot(1, 2, 2)
            unique, counts = np.unique(y_true, return_counts=True)
            plt.bar(unique, counts, alpha=0.7, edgecolor='black')
            plt.xlabel('Class')
            plt.ylabel('Count')
            plt.title(f'{model_name} - Class Distribution')
            plt.xticks(unique, ['Low Activity', 'High Activity'])

        plt.tight_layout()
        plt.savefig(f'{save_path}/{model_name}_predictions_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()


def create_realistic_sunspot_dataset(num_samples=1000, task='regression'):
    """Create more realistic sunspot dataset with patterns"""
    np.random.seed(42)

    if task == 'regression':
        # Create realistic magnetic field strength data
        # Real sunspots typically range from 50-3000 Gauss, most common 100-1500 Gauss
        base_strength = np.random.normal(500, 200, num_samples)
        base_strength = np.clip(base_strength, 50, 2000)  # Realistic range

        # Add some patterns - larger sunspots tend to have stronger fields
        sunspot_size = np.random.uniform(0.1, 1.0, num_samples)
        magnetic_strength = base_strength * (0.8 + 0.4 * sunspot_size)

        # Create images with sunspot-like patterns
        images = []
        labels = []

        for i in range(num_samples):
            img = create_sunspot_image(magnetic_strength[i], sunspot_size[i])
            images.append(img)
            labels.append(magnetic_strength[i])

        return images, labels

    else:  # classification
        # Real distribution: ~70% low activity, ~30% high activity
        activity_levels = np.random.choice([0, 1], num_samples, p=[0.7, 0.3])

        images = []
        labels = []

        for i in range(num_samples):
            # High activity images have more contrast and complexity
            complexity = 0.3 + 0.7 * activity_levels[i]  # More complex for high activity
            img = create_sunspot_image(complexity=complexity, is_high_activity=activity_levels[i])
            images.append(img)
            labels.append(activity_levels[i])

        return images, labels


def create_sunspot_image(field_strength=None, sunspot_size=0.5, complexity=0.5, is_high_activity=False):
    """Create more realistic sunspot images"""
    img_size = 224
    image = np.random.rand(img_size, img_size, 3).astype(np.float32) * 0.3  # Dark background

    if field_strength is not None:  # Regression
        # Create sunspot-like features based on magnetic strength
        brightness = field_strength / 2000.0  # Normalize
        num_spots = max(1, int(sunspot_size * 10))

        for _ in range(num_spots):
            # Create sunspot
            center_x = np.random.randint(50, img_size - 50)
            center_y = np.random.randint(50, img_size - 50)
            radius = int(10 + sunspot_size * 30)

            # Magnetic strength affects contrast
            contrast = 0.5 + brightness * 0.5

            # Create sunspot with magnetic field patterns
            for x in range(max(0, center_x - radius), min(img_size, center_x + radius)):
                for y in range(max(0, center_y - radius), min(img_size, center_y + radius)):
                    dist = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                    if dist < radius:
                        # Magnetic field pattern - brighter center, darker periphery
                        intensity = contrast * (1 - dist / radius)
                        image[x, y] += intensity

    else:  # Classification
        if is_high_activity:
            # High activity: more sunspots, higher contrast
            num_spots = np.random.randint(3, 8)
            contrast = 0.7 + complexity * 0.3
        else:
            # Low activity: fewer sunspots, lower contrast
            num_spots = np.random.randint(1, 3)
            contrast = 0.3 + complexity * 0.3

        for _ in range(num_spots):
            center_x = np.random.randint(50, img_size - 50)
            center_y = np.random.randint(50, img_size - 50)
            radius = np.random.randint(10, 40)

            for x in range(max(0, center_x - radius), min(img_size, center_x + radius)):
                for y in range(max(0, center_y - radius), min(img_size, center_y + radius)):
                    dist = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                    if dist < radius:
                        intensity = contrast * (1 - dist / radius)
                        image[x, y] += intensity

    # Normalize and convert to uint8
    image = np.clip(image, 0, 1)
    return (image * 255).astype(np.uint8)


# Enhanced training script that uses realistic data
def train_with_real_validation():
    """Train models with realistic validation"""
    print("🧠 Training AI Models with Realistic Validation")
    print("=" * 60)

    # Create realistic datasets
    print("📊 Creating realistic sunspot datasets...")

    # Regression dataset (magnetic field strength)
    reg_images, reg_labels = create_realistic_sunspot_dataset(500, 'regression')
    print(f"✅ Regression dataset: {len(reg_images)} samples")
    print(f"   Magnetic field range: {np.min(reg_labels):.1f} - {np.max(reg_labels):.1f} Gauss")
    print(f"   Mean field strength: {np.mean(reg_labels):.1f} Gauss")

    # Classification dataset (activity level)
    cls_images, cls_labels = create_realistic_sunspot_dataset(500, 'classification')
    class_counts = np.bincount(cls_labels)
    print(f"✅ Classification dataset: {len(cls_images)} samples")
    print(f"   Low activity: {class_counts[0]} samples")
    print(f"   High activity: {class_counts[1]} samples")

    # Save datasets for inspection
    np.save('data/processed/realistic_regression_images.npy', reg_images)
    np.save('data/processed/realistic_regression_labels.npy', reg_labels)
    np.save('data/processed/realistic_classification_images.npy', cls_images)
    np.save('data/processed/realistic_classification_labels.npy', cls_labels)

    print("📈 Dataset statistics saved for inspection")

    # Train and validate models (you would integrate this with your existing training)
    print("\n🎯 Next: Integrate these realistic datasets with your training scripts")
    print("   Replace the sample data generation with these realistic patterns")


if __name__ == "__main__":
    train_with_real_validation()