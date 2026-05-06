from app import app
from flask import render_template, request
import numpy as np

from utils import get_db_connection
from models.tables_model import get_country, get_type, get_city, get_building


@app.route("/", methods=["get"])
def create_tables():
    conn = get_db_connection()

    df_country = get_country(conn)
    df_city = get_city(conn)
    df_type = get_type(conn)
    df_building = get_building(conn)

    tables = ["Страны", "Города", "Типы зданий", "Здания и сооружения"]

    if request.values.get("submit"):
        tables_checked = np.array(request.values.getlist("tables"), dtype=int)
    else:
        tables_checked = [0, 1, 2, 3]

    result_html = render_template(
        "tables_templ.html",
        df_country=df_country,
        df_city=df_city,
        df_type=df_type,
        df_building=df_building,
        tables=tables,
        tables_checked=tables_checked,
        len=len,
    )

    conn.close()
    return result_html

