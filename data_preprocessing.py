import pandas as pd
import os
import gc  # 垃圾回收，手动释放内存

DATA_DIR = r'D:\软件\pycharm\Pycharm Projections\毕设\data\r6.1'
PROCESSED_DIR = r'D:\软件\pycharm\Pycharm Projections\毕设\data\processed'


def process_data():
    # --- 1. 处理登录日志 ---
    print("⏳ 正在处理 logon.csv...")
    # 只读取需要的列 (usecols)
    logon = pd.read_csv(os.path.join(DATA_DIR, 'logon.csv'), usecols=['date', 'user'])
    logon['date'] = pd.to_datetime(logon['date'])
    logon['day'] = logon['date'].dt.date
    logon['hour'] = logon['date'].dt.hour
    logon['is_night'] = logon['hour'].apply(lambda x: 1 if x >= 22 or x <= 6 else 0)

    logon_features = logon.groupby(['user', 'day']).agg(
        daily_login_count=('user', 'count'),
        night_login_count=('is_night', 'sum')
    ).reset_index()

    # 直接删除不再需要的原始大表，释放内存
    del logon
    gc.collect()

    # --- 2. 处理设备日志 ---
    print("⏳ 正在处理 device.csv...")
    device = pd.read_csv(os.path.join(DATA_DIR, 'device.csv'), usecols=['date', 'user', 'activity'])
    device['day'] = pd.to_datetime(device['date']).dt.date
    usb_features = device[device['activity'] == 'Connect'].groupby(['user', 'day']).size().reset_index(name='usb_count')

    del device
    gc.collect()

    # --- 3. 合并前两次结果 ---
    final_df = pd.merge(logon_features, usb_features, on=['user', 'day'], how='left')
    del logon_features, usb_features
    gc.collect()

    # --- 4. 处理文件日志 ---
    print("⏳ 正在处理 file.csv...")
    # file.csv 通常非常大，只读关键列
    file_logs = pd.read_csv(os.path.join(DATA_DIR, 'file.csv'), usecols=['date', 'user'])
    file_logs['day'] = pd.to_datetime(file_logs['date']).dt.date
    file_features = file_logs.groupby(['user', 'day']).size().reset_index(name='file_count')

    del file_logs
    gc.collect()

    # --- 5. 最终合并 ---
    final_df = pd.merge(final_df, file_features, on=['user', 'day'], how='left')
    final_df = final_df.fillna(0)

    # 保存结果
    if not os.path.exists(PROCESSED_DIR): os.makedirs(PROCESSED_DIR)
    final_df.to_csv(os.path.join(PROCESSED_DIR, 'user_features_final.csv'), index=False)
    print("🎉 特征工程全部结束！")


if __name__ == '__main__':
    process_data()