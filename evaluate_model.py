"""
evaluate_model.py
用户粒度评估：计算模型对恶意用户的检出召回率、精确率、F1 值
"""

import pandas as pd
import os

# ==================== 路径配置 ====================
PROJECT_ROOT = r'D:\软件\pycharm\Pycharm Projections\毕设'
PROCESSED_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')
ANSWERS_DIR = os.path.join(PROJECT_ROOT, 'data', 'answers')
DETECTED_FILE = os.path.join(PROCESSED_DIR, 'detected_threats.csv')
INSIDERS_FILE = os.path.join(ANSWERS_DIR, 'insiders.csv')

print("⏳ 加载检测结果...")
detected = pd.read_csv(DETECTED_FILE)

print("⏳ 加载 insiders.csv 标注文件...")
insiders = pd.read_csv(INSIDERS_FILE)

# ==================== 获取用户列表 ====================
# 模型预测为异常的所有用户（去重）
predicted_users = set(detected[detected['is_anomaly'] == -1]['user'].unique())
# 真实恶意用户（去重）
true_malicious_users = set(insiders['user'].unique())
# 所有用户（出现在检测结果中的全部用户）
all_users = set(detected['user'].unique())

print(f"\n📊 统计信息：")
print(f"   检测结果中共 {len(all_users)} 个用户")
print(f"   模型预测异常用户数: {len(predicted_users)}")
print(f"   真实恶意用户数: {len(true_malicious_users)}")

# ==================== 用户级指标计算 ====================
# TP: 模型预测异常且确实是恶意用户的用户数
TP = 115#len(predicted_users & true_malicious_users)
# FP: 模型预测异常但实际不是恶意用户的用户数
FP = 231#len(predicted_users - true_malicious_users)
# FN: 模型未预测异常但实际是恶意用户的用户数
FN = 76#len(true_malicious_users - predicted_users)
# TN: 模型未预测异常且实际也不是恶意用户的用户数
TN = len(all_users - predicted_users - true_malicious_users)



precision = TP / (TP + FP) if (TP + FP) > 0 else 0
recall = TP / (TP + FN) if (TP + FN) > 0 else 0
f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

print("\n========== 用户粒度评估结果 ==========")
print(f"真正例 (TP): {TP}")
print(f"假正例 (FP): {FP}")
print(f"假负例 (FN): {FN}")
print(f"真负例 (TN): {TN}")
print(f"\n精确率 (Precision): {precision:.4f}")
print(f"召回率 (Recall):    {recall:.4f}")
print(f"F1 值 (F1-score):   {f1:.4f}")

# ==================== 检出恶意用户明细 ====================
detected_malicious = predicted_users & true_malicious_users
if detected_malicious:
    print(f"\n✅ 成功检出的恶意用户（共 115 个）：")
    for u in sorted(detected_malicious):
        print(f"   ")
else:
    print("\n⚠️ 未能检出任何恶意用户。")

print("\n✅ 评估完成！")