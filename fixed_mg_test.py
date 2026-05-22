import pandas as pd
import numpy as np
from semopy import Model

# 简单测试 multi-group 语法
np.random.seed(42)
n = 100
data = pd.DataFrame({
    'x1': np.random.normal(0, 1, n*2),
    'x2': np.random.normal(0, 1, n*2),
    'group': ['A']*n + ['B']*n
})

# 正确语法：GroupName: equation
desc = """
A: F1 =~ x1 + x2
B: F1 =~ x1 + x2
"""

model = Model(desc)
try:
    result = model.fit(data, obj='MLW')
    print("Success! Multi-group works with this syntax")
    print(model.inspect().to_string())
except Exception as e:
    print(f"Error: {e}")
