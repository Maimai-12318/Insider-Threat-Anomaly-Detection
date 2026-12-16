import pandas as pd
import os

# --- 1. 路径设置 ---
BASE_DIR = os.getcwd()
EMAIL_PATH = os.path.join(BASE_DIR, 'data', 'r6.1', 'email.csv')
OLD_FEATURES_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'user_features_final.csv')
OUTPUT_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'user_features_v2.csv')

print("开始处理邮件数据...")

# --- 2. 采样读取邮件数据 ---
# 只读前 100,000 行，且只拿 user 和 date 这两列，极大地节省内存
try:
    # 注意：如果报错说找不到文件，请检查后缀名是 .csv 还是 .xls
    email_df = pd.read_csv(EMAIL_PATH, nrows=100000, usecols=['user', 'date'])

    # 将时间格式化为“天”，便于和之前的登录特征对齐
    email_df['day'] = pd.to_datetime(email_df['date']).dt.strftime('%Y-%m-%d')

    # 统计每个用户每天发了多少封邮件
    email_counts = email_df.groupby(['user', 'day']).size().reset_index(name='email_count')
    print(f"✅ 邮件统计完成，共提取 {len(email_counts)} 条用户-日期统计记录。")

except Exception as e:
    print(f"❌ 读取邮件失败: {e}")
    exit()

# --- 3. 读取旧的特征表并合并 ---
if os.path.exists(OLD_FEATURES_PATH):
    old_features = pd.read_csv(OLD_FEATURES_PATH)

    # 使用左连接(left join)，把邮件列并入原表，没有发邮件的日期会自动填 0
    new_features = pd.merge(old_features, email_counts, on=['user', 'day'], how='left')
    new_features['email_count'] = new_features['email_count'].fillna(0).astype(int)

    print(f"✅ 特征合并成功！新表列名: {list(new_features.columns)}")

    # --- 4. 保存新特征表 ---
    new_features.to_csv(OUTPUT_PATH, index=False)
    print(f"🚀 新特征表已保存至: {OUTPUT_PATH}")
    print("\n[下一步提示]：现在请去运行 train_model.py，只需把里面的读取路径改为 user_features_v2.csv 即可！")

else:
    print("❌ 未找到旧的特征表，请确认 user_features_final.csv 是否在 data/processed 下。")