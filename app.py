from flask import Flask, render_template, request, jsonify
from pageindex_rag import query_engine

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_query = request.json["query"]
    response = query_engine.query(user_query)
    return jsonify({
        "answer":str(response)
    })

if __name__ == "__main__":
    app.run(debug=True, port=8000)