from flask import Flask, render_template, request, abort, send_from_directory, url_for, redirect
import os

app = Flask(__name__)



@app.route('/')
def home():
    return render_template('index.html')

@app.route('/success/<name>')
def success(name):
    return f"<h2> Welcome to the page Chanp:{name}.</h2>"

@app.route('/login', methods = ["POST", "GET"])
def login():
    if request.method == "POST":
        user = request.form.get('nm')
        return redirect(url_for('success', name=user))
    else:
        
        return render_template('login.html') 



def home():
    return render_template('index.html')


@app.route('/skills')
def skills():
    return render_template('skills.html')


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    return render_template('contact.html')


@app.route('/projects')
def projects():
    return render_template('projects.html')


@app.route('/projects/days')
def days():
    return render_template('days.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/about/resume', methods=["POST", "GET"])
def resume():
    workingdir = os.path.abspath(os.getcwd())
    filepath = workingdir + '/static/img/'
    return send_from_directory(filepath, 'DeujaResume.pdf')


@app.route('/images')
def images():
    return render_template('images.html')


@app.route('/projects/game')
def game():
    return render_template('game.html')



HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


@app.route("/images/extract", methods=["POST"])
def extract_images():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "url is required"}), 400

    page_url = data["url"]

    try:
        response = requests.get(
            page_url,
            headers=HEADERS,
            timeout=10
        )
    except requests.exceptions.RequestException:
        return jsonify({"error": "Failed to fetch page"}), 400

    if response.status_code != 200:
        return jsonify({"error": "Page not reachable"}), 400

    soup = BeautifulSoup(response.text, "html.parser")

    images = []
    seen = set()

    for img in soup.find_all("img"):
        src = img.get("src")
        if not src:
            continue

        # Convert relative → absolute URL
        full_url = urljoin(page_url, src)

        if full_url in seen:
            continue

        seen.add(full_url)

        images.append({
            "src": full_url,
            "alt": img.get("alt", "")
        })

    return jsonify({
        "page_url": page_url,
        "total_images": len(images),
        "images": images
    })






if __name__ == '__main__':
    app.run(debug=True)
