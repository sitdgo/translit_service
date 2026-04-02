from flask import Flask, request, jsonify, render_template

from core.database import HistoryDB
from core.transliterator import Transliterator

app = Flask(__name__)

# Инициализируем объекты (ООП взаимодействие)
trans_engine = Transliterator()
db = HistoryDB()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api', methods=['POST'])
def api_transliterate():
    content = request.json
    text = content.get("data", "")

    if not text:
        return jsonify({"status": "error", "message": "No data provided"}), 400

    # Транслитерируем
    result = trans_engine.translate(text)

    # Сохраняем в LevelDB
    db.save_request(result)

    return jsonify({"status": "success", "data": result})


@app.route('/history', methods=['GET'])
def api_history():
    # Получаем N из параметров, по умолчанию 5
    n = request.args.get('n', default=5, type=int)
    history_data = db.get_last_n(n)

    return jsonify({"data": history_data})


if __name__ == '__main__':
    app.run(debug=True)
