import pandas as pd


def get_group_country(conn):
    return pd.read_sql(
        """
        SELECT
            country.country_name AS "Страна",
            MIN(building.height) AS "Минимальная высота",
            ROUND(AVG(building.height), 2) AS "Средняя высота",
            MAX(building.height) AS "Максимальная высота"
        FROM country
        JOIN city ON country.country_id = city.country_id
        JOIN building ON city.city_id = building.city_id
        GROUP BY country.country_name
        ORDER BY country.country_name
        """,
        conn,
    )


def get_group_city(conn):
    return pd.read_sql(
        """
        SELECT
            city.city_name AS "Город",
            MIN(building.height) AS "Минимальная высота",
            ROUND(AVG(building.height), 2) AS "Средняя высота",
            MAX(building.height) AS "Максимальная высота"
        FROM city
        JOIN building ON city.city_id = building.city_id
        GROUP BY city.city_name
        ORDER BY city.city_name
        """,
        conn,
    )


def get_group_type(conn):
    return pd.read_sql(
        """
        SELECT
            type.type_name AS "Тип",
            MIN(building.height) AS "Минимальная высота",
            ROUND(AVG(building.height), 2) AS "Средняя высота",
            MAX(building.height) AS "Максимальная высота"
        FROM type
        JOIN building ON type.type_id = building.type_id
        GROUP BY type.type_name
        ORDER BY type.type_name
        """,
        conn,
    )

