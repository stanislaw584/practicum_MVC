from app import app
from flask import render_template, request

from utils import get_db_connection
from models.buildings_model import get_building


@app.route("/buildings", methods=["get"])
def create_buildings():
    conn = get_db_connection()

    # значения по умолчанию (как при загрузке страницы)
    p_title = ""
    p_type = ""
    p_country = ""
    p_city = ""
    p_year_from = ""
    p_year_to = ""
    p_height_from = ""
    p_height_to = ""

    sort_list = ["Название", "Тип", "Страна", "Город", "Год", "Высота"]
    sort_sql = ["title", "type_name", "country_name", "city_name", "year", "height"]
    sort_column = 0
    checked_direct = ""
    p_direction = "asc"

    if request.values.get("clear"):
        pass
    elif request.values.get("submit"):
        p_title = request.values.get("title", "")
        p_type = request.values.get("type", "")
        p_country = request.values.get("country", "")
        p_city = request.values.get("city", "")
        p_year_from = request.values.get("year_from", "")
        p_year_to = request.values.get("year_to", "")
        p_height_from = request.values.get("height_from", "")
        p_height_to = request.values.get("height_to", "")

        try:
            sort_column = int(request.values.get("sort_column", "0"))
        except ValueError:
            sort_column = 0

        if request.values.get("direct"):
            checked_direct = "checked"
            p_direction = "desc"

    p_sort = sort_sql[sort_column] if 0 <= sort_column < len(sort_sql) else "title"

    df_buildings = get_building(
        conn,
        p_title=p_title,
        p_type=p_type,
        p_country=p_country,
        p_city=p_city,
        p_year_from=p_year_from,
        p_year_to=p_year_to,
        p_height_from=p_height_from,
        p_height_to=p_height_to,
        p_sort=p_sort,
        p_direction=p_direction,
    )

    result_html = render_template(
        "buildings_templ.html",
        df_buildings=df_buildings,
        p_title=p_title,
        p_type=p_type,
        p_country=p_country,
        p_city=p_city,
        p_year_from=p_year_from,
        p_year_to=p_year_to,
        p_height_from=p_height_from,
        p_height_to=p_height_to,
        sort_list=sort_list,
        sort_column=sort_column,
        checked_direct=checked_direct,
        len=len,
    )

    conn.close()
    return result_html

