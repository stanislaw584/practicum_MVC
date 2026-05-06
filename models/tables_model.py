import pandas as pd


def get_country(conn):
    return pd.read_sql(
        """
        SELECT
            country_id AS "Код",
            country_name AS "Страна"
        FROM country
        ORDER BY country_name
        """,
        conn,
    )


def get_city(conn):
    return pd.read_sql(
        """
        SELECT
            city.city_id AS "Код",
            city.city_name AS "Город",
            country.country_name AS "Страна"
        FROM city
        JOIN country ON city.country_id = country.country_id
        ORDER BY city.city_name
        """,
        conn,
    )


def get_type(conn):
    return pd.read_sql(
        """
        SELECT
            type_id AS "Код",
            type_name AS "Тип"
        FROM type
        ORDER BY type_name
        """,
        conn,
    )


def get_building(conn):
    return pd.read_sql(
        """
        SELECT
            building.building_id AS "Код",
            building.title AS "Название",
            type.type_name AS "Тип",
            city.city_name AS "Город",
            country.country_name AS "Страна",
            building.year AS "Год",
            building.height AS "Высота"
        FROM building
        JOIN type ON building.type_id = type.type_id
        JOIN city ON building.city_id = city.city_id
        JOIN country ON city.country_id = country.country_id
        ORDER BY building.title
        """,
        conn,
    )

