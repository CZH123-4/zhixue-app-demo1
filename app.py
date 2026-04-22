from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# 把 public 文件夹设为静态文件目录，这样你的 index.html 能被访问
@app.route('/')
def index():
    return send_from_directory('public', 'index.html')

# 1. 学情诊断接口
@app.route('/api/studyAnalysis', methods=['GET'])
def studyAnalysis():
    return jsonify({
        "code": 200,
        "data": "✅ 学情诊断完成\n薄弱点：数据结构、英语\n学习路径：Python → 算法 → 四级单词"
    })

# 2. AI对话接口
@app.route('/api/aiChat', methods=['POST'])
def aiChat():
    data = request.get_json()
    question = data.get('question', '')
    return jsonify({
        "code": 200,
        "data": f"✅ AI已收到：{question}\n\n我是智学引路AI助手，正在为你解答~"
    })

# 3. 学习小组接口
@app.route('/api/getGroup', methods=['GET'])
def getGroup():
    return jsonify({
        "code": 200,
        "data": ["Python学习小组", "四级备考小队", "考研打卡组"]
    })

# 必须加这两句，Render 才能识别
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)