---
## 1. Absolute & Squared Error Metrics (MAE, MSE, RMSE)

### Mathematical Formulas:
* **Mean Absolute Error (MAE)**:
  $$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i|$$
  *Interpretable in original target units (₹/$) and robust to outliers.*

* **Mean Squared Error (MSE)**:
  $$\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$
  *Heavily penalizes large residual errors due to squaring.*

* **Root Mean Squared Error (RMSE)**:
  $$\text{RMSE} = \sqrt{\text{MSE}} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$$
  *Brings the squared penalty scale back into original target units.*