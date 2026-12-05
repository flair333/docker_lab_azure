
from flask import Flask

# Create Flask application
app = Flask(__name__)


# Homepage route
@app.route("/")
def home():

    return """
    <html>
        <head>
            <title>Flask Docker Lab</title>
        </head>

        <body>
            <h1>Welcome to Flask Docker Lab!</h1>

            <h2>Cloud Computing Practical</h2>

            <p>
                This application is developed
                using Python and Flask.
            </p>

            <p>
                Later, we will containerize this
                application using Docker.
            </p>
        </body>
    </html>
    """


# About page
@app.route("/about")
def about():

    return """
    <h1>About This Application</h1>

    <p>
        This is a Flask application developed
        for the Docker and Cloud Deployment Lab.
    </p>
    """


# Health check endpoint
@app.route("/health")
def health():

    return {
        "status": "healthy",
        "application": "Flask Docker Lab"
    }


# Application entry point
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8000
    )
