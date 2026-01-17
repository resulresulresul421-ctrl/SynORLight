from flask import Flask, redirect, url_for
from flask_dance.contrib.google import make_google_blueprint, google

app = Flask(__name__)
app.secret_key = "YOUR_SECRET_KEY"  # rastgele bir şey yazabilirsin

google_bp = make_google_blueprint(
    client_id="710354633880-2g1ces4hjtrobporocofrrdp6kegrt6l.apps.googleusercontent.com",
    client_secret="BURAYA_CLIENT_SECRET",
    scope=["profile", "email"],
    redirect_url="/callback"
)
app.register_blueprint(google_bp, url_prefix="/login")

@app.route("/")
def index():
    if not google.authorized:
        return redirect(url_for("google.login"))
    resp = google.get("/oauth2/v2/userinfo")
    email = resp.json()["email"]
    return f"Merhaba, {email}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
