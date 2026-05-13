from flask import flash, redirect, url_for, render_template
from werkzeug.wrappers import request

from website import create_app
app = create_app()

if __name__ == '__main__':
    # Runs the app in debug mode (for development only)
    app.run(debug=True)

