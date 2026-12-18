
import numpy as np

#softmax funciton
def softmax(scores):
    exp_scores = np.exp(scores) - np.max(scores)
    probabilities = exp_scores / np.sum(exp_scores)
    return probabilities

# cross-entropy
def cross_entropy(actual, prediction):
    loss = -np.sum(actual * np.log(prediction))
    return loss

# ==========================================
# 1. SETTINGS
# ==========================================

learning_rate = 0.1
epochs = 1000

# ==========================================
# 2. INPUT DATA
# ==========================================

inputs = np.array([
    [0.5, 0.8, 0.2],
    [0.3, 0.6, 0.9],
    [0.7, 0.1, 0.4],
    [0.2, 0.9, 0.5]
])

actual = np.array([
    [2.0],
    [2.0],
    [2.0],
    [2.0]
])

# ==========================================
# 3. INITIAL WEIGHTS AND BIASES
# ==========================================

weights_layer1 = np.array([
    [0.4, 0.7, 0.3],
    [0.2189104, 0.52538054, 0.82082362],
    [0.60381456, 0.10762912, 0.91144368]
])

bias_layer1 = np.array([-2.0, 0.2431757, -0.9872848])

weights_layer2 = np.array([
    [0.3, 0.56187612, 0.2007064],
    [0.6, 0.20828321, 0.4012362]
])

bias_layer2 = np.array([0.263964, 0.611937])

weights_output = np.random.randn(10,2)
bias_output = np.zeros(10)

# ==========================================
# 4. TRAINING LOOP
# ==========================================

for epoch in range(epochs):

    # -------- FORWARD PROPAGATION --------

    z_layer1 = inputs @ weights_layer1.T + bias_layer1
    output_layer1 = np.maximum(0, z_layer1)

    z_layer2 = output_layer1 @ weights_layer2.T + bias_layer2
    output_layer2 = np.maximum(0, z_layer2)

    z_output = output_layer2 @ weights_output.T + bias_output
    prediction = np.maximum(0, z_output)

    # -------- LOSS --------

    loss = np.mean((actual - prediction) ** 2)

    # -------- BACKPROPAGATION --------

    dL_dprediction = 2 * (prediction - actual) / len(inputs)

    relu_output_mask = (z_output > 0).astype(float)
    dL_dz_output = dL_dprediction * relu_output_mask

    dW_output = dL_dz_output.T @ output_layer2
    db_output = np.sum(dL_dz_output, axis=0)

    dL_doutput2 = dL_dz_output @ weights_output

    relu_layer2_mask = (z_layer2 > 0).astype(float)
    dL_dz_layer2 = dL_doutput2 * relu_layer2_mask

    dW_layer2 = dL_dz_layer2.T @ output_layer1
    db_layer2 = np.sum(dL_dz_layer2, axis=0)

    dL_doutput1 = dL_dz_layer2 @ weights_layer2

    relu_layer1_mask = (z_layer1 > 0).astype(float)
    dL_dz_layer1 = dL_doutput1 * relu_layer1_mask

    dW_layer1 = dL_dz_layer1.T @ inputs
    db_layer1 = np.sum(dL_dz_layer1, axis=0)

    # -------- UPDATE PARAMETERS --------

    weights_layer1 -= learning_rate * dW_layer1
    bias_layer1 -= learning_rate * db_layer1

    weights_layer2 -= learning_rate * dW_layer2
    bias_layer2 -= learning_rate * db_layer2

    weights_output -= learning_rate * dW_output
    bias_output -= learning_rate * db_output

    # -------- DISPLAY PROGRESS --------

    if (epoch + 1) % 100 == 0:
        print(f"Epoch: {epoch + 1}, Loss: {loss}")


# ==========================================
# 5. FINAL PREDICTIONS
# ==========================================

z_layer1 = inputs @ weights_layer1.T + bias_layer1
output_layer1 = np.maximum(0, z_layer1)

z_layer2 = output_layer1 @ weights_layer2.T + bias_layer2
output_layer2 = np.maximum(0, z_layer2)

z_output = output_layer2 @ weights_output.T + bias_output
new_prediction = np.maximum(0, z_output)

new_loss = np.mean((actual - new_prediction) ** 2)

scores = np.array([2.0, 1.0, 0.5, 3.0, 0.2,
                   0.1, 0.4, 0.8, 1.2, 0.3])

probabilities = softmax(scores)

print(probabilities)
print("Total:", np.sum(probabilities))
print("Predicted digit:", np.argmax(probabilities))

labels = np.array([3, 5, 2, 7])

# Create an array of zeros (4 rows, 10 columns)
zero_array = np.zeros((4, 10))

# Insert 1 at the correct digit position
for i in range(4):
    zero_array[i][labels[i]] = 1

# Print the One-Hot Encoded array
print(zero_array)