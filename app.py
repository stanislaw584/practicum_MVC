from flask import Flask

app = Flask(__name__)

# контроллеры страниц
import controllers.tables  # noqa: E402,F401
import controllers.groups  # noqa: E402,F401
import controllers.buildings  # noqa: E402,F401

