# Phase 2: Assembly - Manual Dot Product
# Goal: Translate the Math (Phase 1) into Code

# 1. The Inputs (Features: Bedrooms, Age, SqM)
house_features = [3, 10, 150]

# 2. The Model (Learned Weights)
weights = [50000, -2000, 10000]

# 3. The Logic (The Dot Product)
# We multiply each feature by its weight and sum them up
prediction = (house_features[0] * weights[0]) + \
             (house_features[1] * weights[1]) + \
             (house_features[2] * weights[2])

print(f"The Predicted Price is: R{prediction}")

# 4. Measuring the Error (The 'Pain Meter')
actual_price = 1700000
error = actual_price - prediction
squared_error = error ** 2

print(f"The Squared Error for this house is: {squared_error}")
