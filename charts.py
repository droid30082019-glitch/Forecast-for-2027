import os
import matplotlib.pyplot as plt


result_dir = os.path.abspath(os.path.join(__file__, "..", "result"))
os.makedirs(result_dir, exist_ok=True)

# чим оброблялась кожна біо-обробка
treatment_names = {"study2": "N. californicus"}


def years_text(years):
    years = [str(year) for year in years]
    if len(years) == 1:
        return years[0]
    
    return ", ".join(years[:-1]) + " і " + years[-1]


# виводить і зберігає графік експерименту: лінії даних за роками, пунктиром прогноз і симуляція з коливаннями
def draw_chart(study, long_table, forecast, forecast_year):
    data = long_table[long_table["experiment"] == study]

    plt.figure(figsize=(8, 5))

    for year in sorted(data["year"].unique()):
        year_data = data[data["year"] == year].sort_values("week")
        plt.plot(year_data["week"], year_data["pests"], marker="o", label=f"Дані за {year} рік")

    plt.plot(forecast["week"], forecast[study], marker="o", linestyle="--", label=f"Прогноз на {forecast_year} рік")
    plt.plot(forecast["week"], forecast[study + "_sim"], marker="o", linestyle=":", label=f"Симуляція з коливаннями на {forecast_year} рік")

    plt.title(f"{study} ({treatment_names.get(study, study)})")
    plt.xlabel("Номер тижня")
    plt.ylabel("Кількість шкідників по тижнях, на м²")
    plt.ylim(0, data["pests"].max() * 1.2)
    plt.legend(loc="upper left", fontsize=8)
    plt.grid(True)

    plt.savefig(os.path.join(result_dir, f"chart_{study}.png"))
    plt.show()


# виводить і зберігає лінійний графік врожаю одного варіанта по роках; пунктиром прогноз на наступний рік
def draw_harvest(harvest_table, variant, forecast_year, forecast_value):
    data = harvest_table[harvest_table["variant"] == variant].sort_values("year")

    plt.figure(figsize=(8, 5))
    plt.plot(data["year"], data["harvest_weight"], marker="o", label=f"Дані за {years_text(data['year'])} роки")
    plt.plot([data["year"].iloc[-1], forecast_year], [data["harvest_weight"].iloc[-1], forecast_value],
             marker="o", linestyle="--", label=f"Прогноз на {forecast_year} рік")

    plt.title("Врожай за роки")
    plt.xlabel("Рік")
    plt.ylabel("Врожай, кг")
    plt.xticks([*data["year"], forecast_year])
    plt.legend()
    plt.grid(True)

    plt.savefig(os.path.join(result_dir, f"chart_harvest_{variant}.png"))
    plt.show()


# виводить і зберігає лінійний графік доходу одного варіанта по роках; пунктиром прогноз на наступний рік
def draw_income(harvest_table, variant, forecast_year, forecast_value):
    data = harvest_table[harvest_table["variant"] == variant].sort_values("year")

    plt.figure(figsize=(8, 5))
    plt.plot(data["year"], data["income"], marker="o", label=f"Дані за {years_text(data['year'])} роки")
    plt.plot([data["year"].iloc[-1], forecast_year], [data["income"].iloc[-1], forecast_value],
             marker="o", linestyle="--", label=f"Прогноз на {forecast_year} рік")

    plt.title("Дохід за роки")
    plt.xlabel("Рік")
    plt.ylabel("Дохід, грн")
    plt.xticks([*data["year"], forecast_year])
    plt.legend()
    plt.grid(True)

    plt.savefig(os.path.join(result_dir, f"chart_income_{variant}.png"))
    plt.show()