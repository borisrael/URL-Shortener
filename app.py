from flask import Flask, render_template, request
import pyshorteners

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    error = None
    
    if request.method == "POST":
        long_url = request.form.get("long_url")
        if long_url:
            try:
                s = pyshorteners.Shortener()
                short_url = s.tinyurl.short(long_url)
            except Exception as e:
                error = f"Error: {str(e)}"
        else:
            error = "Please enter a valid URL."
    
    return render_template("index.html", short_url=short_url, error=error)

# Just run directly — no if _name_ check
app.run(debug=True)