import akshare as ak
import pandas as pd
import numpy as np

# 1. 获取数据
df = ak.stock_zh_a_hist(
    symbol="000001",
    period="daily",
    start_date="20240101",
    end_date="20241231",
    adjust="qfq"
)

# 重命名列（方便使用）
df.columns = ['日期', '开盘', '收盘', '最高', '最低', '成交量', '成交额', '振幅', '涨跌幅', '涨跌额', '换手率']

# 2. 计算指标
# TODO: 计算20日均线（MA20）
df['MA20'] = ...

# TODO: 计算日收益率（用于波动率）
df['daily_return'] = ...

# TODO: 计算20日波动率（年化）
df['volatility_20d'] = ...

# 3. 查看结果
print(df.head(10))
print(df.tail(10))

# 4. 回答问题
# TODO: 找到最大单日涨跌幅的日期和数值
max_return_date = ...
max_return_value = ...

# TODO: 计算全年年化波动率（使用日收益率的标准差）
annual_volatility = ...

print(f"最大单日涨跌幅: {max_return_date}, {max_return_value:.2%}")
print(f"2024年年化波动率: {annual_volatility:.2%}")