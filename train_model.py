import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os

# 1. 加载数据
PROCESSED_DATA = r'D:\软件\pycharm\Pycharm Projections\毕设\data\processed\user_features_v2.csv'
df = pd.read_csv(PROCESSED_DATA)

# 2. 选择特征
# 第 11 行修改为：
features = ['daily_login_count', 'night_login_count', 'usb_count', 'file_count', 'email_count']
X = df[features]

print("🌲 正在初始化并训练孤立森林模型...")

# 3. 初始化模型
model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)

# --- 核心修正步骤：先训练（fit），再评分（score/predict） ---

# 4. 训练模型
model.fit(X)
print("✅ 模型训练完成！")

# 5. 计算异常分数（分数越低越异常）
df['anomaly_score'] = model.decision_function(X)

# 6. 进行预测（1 是正常，-1 是异常）
df['is_anomaly'] = model.predict(X)

# 7. 统计结果
anomalies = df[df['is_anomaly'] == -1]
print(f"🔍 检测完成！在 {len(df)} 条记录中发现了 {len(anomalies)} 条异常行为。")

# 8. 保存模型
MODEL_DIR = r'D:\软件\pycharm\Pycharm Projections\毕设\models'
if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

model_path = os.path.join(MODEL_DIR, 'iso_forest_model.pkl')
joblib.dump(model, model_path)

# 9. 保存检测结果
result_path = r'D:\软件\pycharm\Pycharm Projections\毕设\data\processed\detected_threats.csv'
anomalies.to_csv(result_path, index=False)

print(f"💾 模型已保存至: {model_path}")
print(f"🚨 异常名单已存至: {result_path}")
print("\n--- 异常样本展示 ---")
print(anomalies.head())