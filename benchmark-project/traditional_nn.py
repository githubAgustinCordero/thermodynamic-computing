#!/usr/bin/env python3
"""
Red Neuronal Tradicional para comparación
Implementación simple de feedforward network
"""

import numpy as np
from sklearn.metrics import accuracy_score

class TraditionalNN:
    """Red neuronal feedforward tradicional"""

    def __init__(self, input_size=784, hidden_size=128, output_size=10, learning_rate=0.01):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        self.learning_rate = learning_rate

        # Inicializar pesos
        self.W1 = np.random.randn(input_size, hidden_size) * 0.01
        self.b1 = np.zeros((1, hidden_size))
        self.W2 = np.random.randn(hidden_size, output_size) * 0.01
        self.b2 = np.zeros((1, output_size))

    def sigmoid(self, x):
        """Función de activación sigmoid"""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

    def sigmoid_derivative(self, x):
        """Derivada de sigmoid"""
        s = self.sigmoid(x)
        return s * (1 - s)

    def softmax(self, x):
        """Función softmax"""
        exp_x = np.exp(x - np.max(x, axis=1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=1, keepdims=True)

    def forward(self, X):
        """Paso forward"""
        # Capa oculta
        self.z1 = np.dot(X, self.W1) + self.b1
        self.a1 = self.sigmoid(self.z1)

        # Capa de salida
        self.z2 = np.dot(self.a1, self.W2) + self.b2
        self.a2 = self.softmax(self.z2)

        return self.a2

    def backward(self, X, y, output):
        """Paso backward"""
        m = X.shape[0]

        # One-hot encoding
        y_onehot = np.zeros((m, self.output_size))
        y_onehot[np.arange(m), y] = 1

        # Gradientes de la capa de salida
        dz2 = output - y_onehot
        dW2 = np.dot(self.a1.T, dz2) / m
        db2 = np.sum(dz2, axis=0, keepdims=True) / m

        # Gradientes de la capa oculta
        da1 = np.dot(dz2, self.W2.T)
        dz1 = da1 * self.sigmoid_derivative(self.z1)
        dW1 = np.dot(X.T, dz1) / m
        db1 = np.sum(dz1, axis=0, keepdims=True) / m

        # Actualizar pesos
        self.W2 -= self.learning_rate * dW2
        self.b2 -= self.learning_rate * db2
        self.W1 -= self.learning_rate * dW1
        self.b1 -= self.learning_rate * db1

    def train(self, X, y, epochs=10, batch_size=32, verbose=True):
        """Entrenar la red"""
        n_samples = X.shape[0]

        for epoch in range(epochs):
            # Barajar datos
            indices = np.random.permutation(n_samples)
            X_shuffled = X[indices]
            y_shuffled = y[indices]

            epoch_loss = 0

            # Minibatches
            for i in range(0, n_samples, batch_size):
                X_batch = X_shuffled[i:i+batch_size]
                y_batch = y_shuffled[i:i+batch_size]

                # Forward pass
                output = self.forward(X_batch)

                # Calcular pérdida (cross-entropy)
                y_onehot = np.zeros((len(y_batch), self.output_size))
                y_onehot[np.arange(len(y_batch)), y_batch] = 1
                loss = -np.sum(y_onehot * np.log(np.clip(output, 1e-10, 1.0))) / len(y_batch)
                epoch_loss += loss

                # Backward pass
                self.backward(X_batch, y_batch, output)

            if verbose and (epoch + 1) % 2 == 0:
                avg_loss = epoch_loss / (n_samples // batch_size)
                print(".4f"
    def predict(self, X):
        """Predecir clases"""
        output = self.forward(X)
        return np.argmax(output, axis=1)

    def evaluate(self, X, y):
        """Evaluar precisión"""
        predictions = self.predict(X)
        return accuracy_score(y, predictions)

def test_traditional_nn():
    """Función de prueba"""
    # Datos dummy
    X = np.random.randn(100, 10)
    y = np.random.randint(0, 3, 100)

    model = TraditionalNN(input_size=10, hidden_size=5, output_size=3)
    model.train(X, y, epochs=5, batch_size=10)

    accuracy = model.evaluate(X, y)
    print(".3f"
if __name__ == "__main__":
    test_traditional_nn()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/traditional_nn.py