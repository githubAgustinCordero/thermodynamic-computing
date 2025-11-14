#!/usr/bin/env python3
"""
Cargador de datos MNIST para el benchmark
"""

import numpy as np
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def load_mnist_data(test_size=0.2, random_state=42):
    """
    Cargar y preprocesar datos MNIST

    Returns:
        X_train, X_test, y_train, y_test: Datos divididos y normalizados
    """
    print("📥 Descargando MNIST...")

    # Cargar MNIST
    mnist = fetch_openml('mnist_784', version=1, as_frame=False)
    X, y = mnist.data, mnist.target.astype(int)

    # Normalizar a [0, 1]
    X = X / 255.0

    # Dividir en train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )

    print(f"✅ MNIST cargado: {X_train.shape[0]} train, {X_test.shape[0]} test")
    print(f"   Dimensiones: {X_train.shape[1]} features, {len(np.unique(y))} clases")

    return X_train, X_test, y_train, y_test

def load_mnist_small(sample_size=1000, test_size=0.2):
    """
    Cargar versión pequeña de MNIST para pruebas rápidas
    """
    X_train, X_test, y_train, y_test = load_mnist_data(test_size=test_size)

    # Tomar muestra pequeña
    indices = np.random.choice(len(X_train), sample_size, replace=False)
    X_train_small = X_train[indices]
    y_train_small = y_train[indices]

    print(f"📏 Usando muestra pequeña: {len(X_train_small)} ejemplos de entrenamiento")

    return X_train_small, X_test, y_train_small, y_test</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/data_loader.py