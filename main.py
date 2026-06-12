from flask import Flask,render_template, request,jsonify
from openai import OpenAI

from dotenv import load_dotenv
app = Flask(__name__)



client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask",methods=["POST"])
def ask():
    question = request.form.get("question")
    response = client.responses.create(
            model="mistral",
            input = [{"role": "system","content" : "act like a teacher"},{"role":"user","content" : question}],
            temperature = 0.7,max_output_tokens = 512
        )
    answer =  response.output_text.strip()
    return jsonify({"response" : answer}),200

@app.route("/summarize",methods = ["POST"])
def summarize():
    text = request.form.get("email")
    prompt = f"summarize the following email in 2-3 sentences {text}"
    response = client.responses.create(
            model="mistral",
            input = [{"role" : "system","content":"act like a expert email assistant"},
                     {"role":"user","content":prompt}],
                     temperature = 0.3,
                     max_output_tokens=512
        )
    summary = response.output_text.split()
    return jsonify({"response":summary}),200



if __name__ == "__main__":
    app.run(debug=True)