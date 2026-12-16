import os

def create_project_structure():
    # 1. 定义需要创建的目录
    dirs = [
        'static/css',
        'templates'
    ]

    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"✅ 文件夹创建成功: {d}")

    # 2. 定义 style.css 内容
    css_content = """
body { background-color: #f8f9fa; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
.sidebar { background: #212529; min-height: 100vh; color: white; padding: 20px; position: sticky; top: 0; }
.card { border: none; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); transition: transform 0.2s; }
.card:hover { transform: translateY(-5px); }
.nav-link { color: #adb5bd; margin-bottom: 10px; border-radius: 5px; }
.nav-link:hover, .nav-link.active { background: #343a40; color: white; }
    """

    # 3. 定义 details.html 内容 (详情页)
    details_html = """
<!DOCTYPE html>
<html lang="zh">
<head>
    <meta charset="UTF-8">
    <title>异常详情 - 内部威胁感知</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <div class="container-fluid">
        <div class="row">
            <div class="col-md-2 sidebar">
                <h3>🛡️ 威胁感知</h3>
                <hr>
                <ul class="nav flex-column">
                    <li class="nav-item"><a href="/" class="nav-link">🏠 实时仪表盘</a></li>
                    <li class="nav-item"><a href="/details" class="nav-link active">🚨 异常记录详情</a></li>
                </ul>
            </div>
            <div class="col-md-10 p-4">
                <nav aria-label="breadcrumb">
                  <ol class="breadcrumb">
                    <li class="breadcrumb-item"><a href="/">首页</a></li>
                    <li class="breadcrumb-item active">详情列表</li>
                  </ol>
                </nav>
                <div class="card p-4">
                    <h4 class="mb-4">🔍 所有识别出的异常行为名单</h4>
                    <table class="table table-hover">
                        <thead class="table-dark">
                            <tr>
                                <th>用户 ID</th>
                                <th>日期</th>
                                <th>登录次数</th>
                                <th>夜间登录</th>
                                <th>USB插入</th>
                                <th>文件操作</th>
                                <th>异常评分</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for threat in threats %}
                            <tr>
                                <td><span class="badge bg-danger">{{ threat.user }}</span></td>
                                <td>{{ threat.day }}</td>
                                <td>{{ threat.daily_login_count }}</td>
                                <td>{{ threat.night_login_count }}</td>
                                <td>{{ threat.usb_count }}</td>
                                <td>{{ threat.file_count }}</td>
                                <td><strong class="text-danger">{{ threat.anomaly_score | round(4) }}</strong></td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
    """

    # 4. 写入文件
    files = {
        'static/css/style.css': css_content,
        'templates/details.html': details_html
    }

    for path, content in files.items():
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content.strip())
            print(f"📝 文件已填充: {path}")

if __name__ == '__main__':
    create_project_structure()
    print("\n🚀 Web 基础结构已准备就绪！现在你可以运行 app.py 了。")