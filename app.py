from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# 配置路径
THREATS_PATH = r'D:\软件\pycharm\Pycharm Projections\毕设\data\processed\detected_threats.csv'
FEATURES_PATH = r'D:\软件\pycharm\Pycharm Projections\毕设\data\processed\user_features_final.csv'

# 1. 全局加载数据
print("⏳ 正在加载大数据，请稍候...")
try:
    df_threats = pd.read_csv(THREATS_PATH)
    df_all = pd.read_csv(FEATURES_PATH)
    print("✅ 数据加载完成，服务器准备就绪！")
except Exception as e:
    print(f"❌ 数据加载失败，请检查路径。错误: {e}")


@app.route('/')
def index():
    # --- A. 顶部卡片数据计算 ---
    total_logs = len(df_all)
    # 筛选真正高风险的（分数 < -0.1）
    high_risk_df = df_threats[df_threats['anomaly_score'] < -0.1]
    threat_count = len(high_risk_df)

    # 风险评级百分比
    threat_rate = round((threat_count / total_logs) * 100, 4) if total_logs > 0 else 0

    # --- B. 异常趋势图数据 (最近10天) ---
    # 按日期分组统计异常数量
    daily_trends = high_risk_df.groupby('day').size().reset_index(name='count')
    daily_trends = daily_trends.sort_values('day').tail(10)  # 取最后10天数据

    chart_labels = daily_trends['day'].tolist()
    chart_values = daily_trends['count'].tolist()

    # 如果没有数据，给一些默认值防止前端报错
    if not chart_labels:
        chart_labels = ["无数据"]
        chart_values = [0]

    # --- C. 统一推送到前端 ---
    return render_template('index.html',
                           total_logs=total_logs,
                           threat_count=threat_count,
                           threat_rate=threat_rate,
                           chart_labels=chart_labels,
                           chart_values=chart_values)


@app.route('/details')
def details():
    # 排序：分数越负，风险越高
    df_sorted = df_threats.sort_values(by='anomaly_score')
    # 取前 500 条最危险的传给前端
    threat_list = df_sorted.head(500).to_dict(orient='records')
    return render_template('details.html', threats=threat_list)


if __name__ == '__main__':
    app.run(debug=True, port=5000)