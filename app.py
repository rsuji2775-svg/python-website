
from flask import Flask, render_template_string, request

app = Flask(__name__)

# Common website design and navigation
style = """
<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f1f5fb;
    color: #26364a;
    text-align: center;
}

nav {
    background: #123c69;
    padding: 22px;
}

nav h2 {
    color: white;
    margin: 0 0 15px;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 12px;
    font-weight: bold;
}

nav a:hover {
    color: #80d8ff;
}

.container {
    padding: 50px 20px;
}

.hero {
    background: #dcecff;
    padding: 70px 20px;
}

h1 {
    color: #123c69;
    font-size: 36px;
}

h2 {
    color: #174b85;
}

.card {
    background: white;
    display: inline-block;
    padding: 25px;
    margin: 12px;
    width: 220px;
    border-radius: 10px;
    box-shadow: 0 3px 10px #ccd5e0;
}

.btn, button {
    display: inline-block;
    background: #123c69;
    color: white;
    padding: 12px 22px;
    border: none;
    border-radius: 5px;
    text-decoration: none;
    cursor: pointer;
    margin-top: 15px;
}

input, textarea {
    display: block;
    width: 90%;
    padding: 12px;
    margin: 12px auto;
    border: 1px solid #aaa;
    border-radius: 5px;
    box-sizing: border-box;
}

form {
    background: white;
    padding: 25px;
    max-width: 400px;
    margin: auto;
    border-radius: 10px;
}

footer {
    background: #123c69;
    color: white;
    padding: 20px;
    margin-top: 40px;
}
</style>
"""

navigation = """
<nav>
    <h2>TechNova Solutions</h2>
    <a href="/">Home</a>
    <a href="/about">About Us</a>
    <a href="/services">Services</a>
    <a href="/contact">Contact</a>
</nav>
"""

footer = """
<footer>
    <p>© 2026 TechNova Solutions</p>
    <p>All Rights Reserved</p>
</footer>
"""

# Home page
@app.route("/")
def home():

    page = """
    <div class="hero">
        <h1>Welcome to TechNova Solutions</h1>
        <p>Your Partner in Digital Innovation</p>
        <p>We provide modern technology solutions
        to help businesses grow.</p>

        <a class="btn" href="/services">Explore Services</a>
    </div>

    <div class="container">
        <h2>Welcome to Our Company</h2>
        <p>We deliver creative and reliable IT services.</p>

        <a href="/about">Learn More About Us</a>
        <br><br>
        <a href="/contact">Get in Touch</a>
    </div>
    """

    return render_template_string(
        style + navigation + page + footer
    )


# About page
@app.route("/about")
def about():

    page = """
    <div class="container">
        <h1>About Our Company</h1>

        <p>TechNova Solutions is an IT service company
        providing innovative digital solutions.</p>

        <h2>Our Mission</h2>
        <p>To provide quality and reliable IT services.</p>

        <h2>Our Vision</h2>
        <p>To become a trusted technology partner.</p>

        <a class="btn" href="/services">View Our Services</a>
    </div>
    """

    return render_template_string(
        style + navigation + page + footer
    )


# Services page
@app.route("/services")
def services():

    page = """
    <div class="container">
        <h1>Our Services</h1>

        <div class="card">
            <h2>Web Development</h2>
            <p>Creating modern websites.</p>
        </div>

        <div class="card">
            <h2>Software Development</h2>
            <p>Building useful software.</p>
        </div>

        <div class="card">
            <h2>UI/UX Design</h2>
            <p>Designing user-friendly interfaces.</p>
        </div>

        <div class="card">
            <h2>IT Consulting</h2>
            <p>Providing technology solutions.</p>
        </div>

        <br>
        <a class="btn" href="/contact">Contact Us</a>
    </div>
    """

    return render_template_string(
        style + navigation + page + footer
    )


# Contact page
@app.route("/contact", methods=["GET", "POST"])
def contact():

    message = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        user_message = request.form.get("message", "").strip()

        if name and email and user_message:
            message = "Thank you! Your message has been received."
        else:
            message = "Please fill in all fields."

    page = """
    <div class="container">
        <h1>Contact Us</h1>

        <form method="POST">

            <input type="text" name="name"
            placeholder="Enter Your Name" required>

            <input type="email" name="email"
            placeholder="Enter Your Email" required>

            <textarea name="message"
            placeholder="Enter Your Message"
            required></textarea>

            <button type="submit">Submit</button>

        </form>

        <h3>{{ message }}</h3>

        <a href="/">Back to Home</a>
    </div>
    """

    return render_template_string(
        style + navigation + page + footer,
        message=message
    )


# Run the website
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
