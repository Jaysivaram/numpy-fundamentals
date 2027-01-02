import numpy as np


# 1. Training data

x = np.array([1, 2, 3, 4, 5])
y = np.array([10000, 20000, 30000, 40000, 50000])


# 2. Starting values

weight = 5000
learning_rate = 0.00005


# 3. Training loop

for i in range(5):
    prediction = x * weight
    error = y - prediction
    loss = error ** 2
    gradient = -2 * x * error
    average_gradient = np.mean(gradient)
    weight = weight - (learning_rate * average_gradient)
    new_prediction = x * weight
    new_error = y - new_prediction
    new_loss = new_error ** 2
    mse = np.mean(loss)
    new_mse = np.mean(new_loss)

    print(f"Step {i + 1}")
    print(f"  Actual         : {y}")
    print(f"  Predicted      : {prediction}")
    print(f"  Error          : {error}")
    print(f"  Loss           : {loss}")
    print(f"  Average        : {mse}")
    print(f"  New Average        : {new_mse}")
    print(f"  Gradient       : {gradient}")
    print(f"  average_gradient       : {average_gradient}")
    print(f"  Updated weight : {weight}")
    print(f"  New prediction : {new_prediction}")
    print(f"  New error      : {new_error}")
    print(f"  New loss       : {new_loss}")
    print()
