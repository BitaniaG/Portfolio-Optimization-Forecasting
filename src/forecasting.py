import numpy as np

def forecast_future(model, last_window, steps):
    predictions = []
    current = last_window.copy()

    for _ in range(steps):
        pred = model.predict(current, verbose=0)
        predictions.append(pred[0, 0])
        current = np.append(current[:, 1:, :], [[[pred]]], axis=1)

    return np.array(predictions)