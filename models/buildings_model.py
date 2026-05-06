import pandas as pd


def get_building(
    conn,
    p_title="",
    p_type="",
    p_country="",
    p_city="",
    p_year_from="",
    p_year_to="",
    p_height_from="",
    p_height_to="",
    p_sort="title",
    p_direction="asc",
):
    query = """
    SELECT
        title AS Название,
        type_name AS Тип,
        country_name AS Страна,
        city_name AS Город,
        year AS Год,
        height AS Высота
    FROM city
    JOIN country USING(country_id)
    JOIN building USING(city_id)
    JOIN type USING(type_id)
    WHERE true
    """

    conditions = []
    params = {}

    conditions.append("title LIKE :p_title")
    params["p_title"] = f"%{p_title}%"

    conditions.append("type_name LIKE :p_type")
    params["p_type"] = f"%{p_type}%"

    conditions.append("country_name LIKE :p_country")
    params["p_country"] = f"%{p_country}%"

    conditions.append("city_name LIKE :p_city")
    params["p_city"] = f"%{p_city}%"

    # фильтры по году
    if p_year_from != "":
        conditions.append("year >= :p_year_from")
        params["p_year_from"] = int(p_year_from)
    if p_year_to != "":
        conditions.append("year <= :p_year_to")
        params["p_year_to"] = int(p_year_to)

    # фильтры по высоте
    if p_height_from != "":
        conditions.append("height >= :p_height_from")
        params["p_height_from"] = float(p_height_from)
    if p_height_to != "":
        conditions.append("height <= :p_height_to")
        params["p_height_to"] = float(p_height_to)

    query += " AND " + " AND ".join(conditions)

    allowed_sorts = {
        "title": "title",
        "type_name": "type_name",
        "country_name": "country_name",
        "city_name": "city_name",
        "year": "year",
        "height": "height",
    }
    sort_col = allowed_sorts.get(p_sort, "title")
    direction = "desc" if p_direction == "desc" else "asc"

    query += f" ORDER BY {sort_col} {direction}"

    return pd.read_sql(query, conn, params=params)

