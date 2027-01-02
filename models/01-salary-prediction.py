
import numpy as np


# 1. Training data

x = np.array([1, 2, 3, 4, 5])
y = np.array([10000, 20000, 30000, 40000, 50000])


# 2. Starting values

weight = 5000
learning_rate = 0.001


# 3. Training loop

for i in range(100):

    prediction = x * weight
    error = y - prediction
    loss = error ** 2

    gradient = -2 * x * error
    average_gradient = np.mean(gradient)

    weight = weight - (learning_rate * average_gradient)

    # Calculate updated predictions and loss

    new_prediction = x * weight
    new_error = y - new_prediction
    new_loss = new_error ** 2
    new_mse = np.mean(new_loss)

    # Print every 10 iterations

    if (i + 1) % 10 == 0:
        print(f"Iteration: {i + 1}")
        print(f"  Updated weight : {weight:.2f}")
        print(f"  New prediction : {new_prediction}")
        print(f"  New MSE        : {new_mse:.2f}")
        print()


# 4. Final results

print("Final weight:", weight)
print("Final prediction:", x * weight)


# 4. Test with unseen data

new_experience = np.array([6])

predicted_salary = new_experience * weight

print("\nTesting model")
print("Experience:", new_experience)
print("Predicted salary:", predicted_salary)