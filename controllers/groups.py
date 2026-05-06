import os

from app import app
from flask import render_template, request

from utils import get_db_connection
from models.groups_model import get_group_city, get_group_country, get_group_type

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def draw_chart(df, title, out_path):
    plt.figure(figsize=(9, 3))
    plt.plot(
        df[title],
        df["Минимальная высота"],
        marker="o",
        linestyle="",
        label="Минимальная высота",
    )
    plt.plot(
        df[title],
        df["Средняя высота"],
        marker="o",
        linestyle="",
        label="Средняя высота",
    )
    plt.plot(
        df[title],
        df["Максимальная высота"],
        marker="o",
        linestyle="",
        label="Максимальная высота",
    )
    plt.xticks(fontsize=8, rotation=30, ha="right")
    plt.legend(fontsize=8)
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


@app.route("/groups", methods=["get"])
def create_groups():
    conn = get_db_connection()

    if request.values.get("submit"):
        try:
            index_group = int(request.values.get("select", "0"))
        except ValueError:
            index_group = 0
    else:
        index_group = 0

    if index_group == 0:
        df_group = get_group_country(conn)
        title = "Страна"
    elif index_group == 1:
        df_group = get_group_city(conn)
        title = "Город"
    else:
        df_group = get_group_type(conn)
        title = "Тип"

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    img_dir = os.path.join(base_dir, "static", "images")
    os.makedirs(img_dir, exist_ok=True)
    img_path = os.path.join(img_dir, "stat.jpg")

    draw_chart(df_group, title, img_path)

    result_html = render_template(
        "groups_templ.html",
        df_group=df_group,
        index_group=index_group,
        len=len,
    )

    conn.close()
    return result_html

