from flask import Flask, send_file

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <video width="100%" height="100%" controls autoplay>
        <source src="/video" type="video/mp4">
    </video>
    """

@app.route("/video")
def video():
    return send_file("video.mp4", mimetype="video/mp4")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)