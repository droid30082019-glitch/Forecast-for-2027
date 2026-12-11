import os
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression

from charts import draw_chart, draw_harvest, draw_income


# папки проєкту: data - вхідні таблиці, audit - звіти перевірки
data_dir = os.path.abspath(os.path.join(__file__, "..", "data"))
audit_dir = os.path.abspath(os.path.join(__file__, "..", "audit"))
os.makedirs(audit_dir, exist_ok=True)


# аудит - це системна перевірка даних

# назви стовпців у змінних
key_col = "week"
target_col = "harvest"
# feature_cols = ["study1", "study2", "study3", "control"]

# numeric - стовпці, у яких мають бути числа; required - стовпці, які обов'язково мають бути заповнені
numeric_2025 = ["week", "study1", "study2", "study3", "control", "harvest"]
required_2025 = ["week", "study1", "study2", "study3", "control"]

numeric_2026 = ["week", "study2", "control", "harvest"]
required_2026 = ["week", "study2", "control"]


# створює файл зі звітом
def create_audit_file(name, report):
    # список скарг перетворюємо на таблицю
    audit = pd.DataFrame(report)
    # аудит записуємо у файл
    audit.to_csv(os.path.join(audit_dir, name), index=False)

# записує скарги у звіт
# df - таблиця, report - список скарг, field - поле, rule - правило, яке порушено, mask - рядки, які порушують правило
def record(df, report, field, rule, mask):
    take = mask.fillna(False)

    # додаємо скаргу до звіту
    if int(take.sum()):
        report.append(
            {
                "field": field,
                "rule": rule,
                "count": int(take.sum()),
                "ids": ", ".join(
                    df.loc[take, "week"].fillna("?")
                )
            }
        )


# обробляє дані з переданої таблиці й повертає їх; усі помилки таблиці записує у файл
def audit_table(table_name, audit_name, numeric, required):
    # список скарг на таблицю
    report = []

    # абсолютний шлях до таблиці
    file_path = os.path.join(data_dir, table_name)

    # отримуємо необроблені дані
    raw_data = pd.read_csv(file_path, dtype="string", keep_default_na=False)

    # перевірка на існування стовпців
    missing_col = set(required) - set(raw_data.columns)
    if missing_col:
        raise ValueError(f"Пропущено {missing_col}")

    # у кожному стовпці прибираємо зайві пробіли
    str_data = raw_data.apply(lambda column: column.str.strip())

    # замінюємо всі порожні значення таблиці на NaN
    df = str_data.replace("", pd.NA)

    # перевірка значень в обов'язкових стовпцях
    for col in required:
        record(df, report, col, "пропущене значення", df[col].isna())

    # перевірка стовпців на числа
    for col in numeric:
        # перетворюємо текст на числа
        value = pd.to_numeric(df[col], errors="coerce")
        record(df, report, col, "у стовпець передано текст", df[col].notna() & value.isna())

        # перевірка допустимих меж значення
        if col == "week":
            outside = value.lt(1) | value.mod(1).ne(0)
            record(df, report, col, "значення менше за 1 або не ціле", value.notna() & outside)
        else:
            outside = value.lt(0)
            record(df, report, col, "значення менше за 0", value.notna() & outside)

    # записуємо скаргу на повністю однакові рядки
    record(df, report, "рядок", "дублікати рядків", df.duplicated())

    # перевіряємо стовпець week на однакові значення
    record(df, report, "week", "однаковий тиждень", df[key_col].duplicated(keep=False))

    create_audit_file(audit_name, report)

    return df


# отримуємо оброблені таблиці
df_2025 = audit_table(table_name="table_2025.csv", audit_name="audit_2025.csv", numeric=numeric_2025, required=required_2025)
df_2026 = audit_table(table_name="table_2026.csv", audit_name="audit_2026.csv", numeric=numeric_2026, required=required_2026)

# словник: рік -> таблиця цього року
tables = {
    2025: df_2025,
    2026: df_2026
}

# для кожної таблиці збираємо множину назв її стовпців
columns_set = []
for table in tables.values():
    columns_set.append(set(table.columns))

# залишаємо стовпці, які є в усіх таблицях одразу
common_studies_set = set.intersection(*columns_set)

# беремо тільки біо-обробки (study), які є в усіх роках; хімію не прогнозуємо
filtered_studies = []
for col in common_studies_set:
    if col.startswith("study"):
        filtered_studies.append(col)

common_studies = sorted(filtered_studies)

# довга таблиця: один рядок = один експеримент в один тиждень одного року
parts = []
for year, table in tables.items():
    # melt перетворює стовпці study на рядки, year дописуємо, щоб розрізняти роки
    part = table.melt(id_vars=key_col, value_vars=common_studies, var_name="experiment", value_name="pests")
    part["year"] = year

    parts.append(part)

long_table = pd.concat(parts, ignore_index=True)

# текст -> числа
long_table["week"] = pd.to_numeric(long_table["week"], errors="coerce")
long_table["pests"] = pd.to_numeric(long_table["pests"], errors="coerce")
# рядки без тижня або шкідників не беремо; шкідників > 0, бо далі береться логарифм
long_table = long_table.dropna(subset=["week", "pests"])
long_table = long_table[long_table["pests"] > 0]

# тиждень у квадраті - щоб лінія могла підніматися і падати
long_table["week_sq"] = long_table["week"] ** 2
# рік - щоб модель бачила спад з роками
features = ["week", "week_sq", "year"]

# прогнозуємо наступний рік після останнього
forecast_year = long_table["year"].max() + 1
forecast = pd.DataFrame({"week": range(1, 8)})
forecast["week_sq"] = forecast["week"] ** 2
forecast["year"] = forecast_year

for study in common_studies:
    data = long_table[long_table["experiment"] == study]

    # вчимо модель на логарифмі: спад по роках іде "у стільки-то разів" і прогноз не буде від'ємним
    model = LinearRegression()
    model.fit(data[features], np.log(data["pests"]))

    # exp повертає логарифм назад у кількість шкідників
    forecast[study] = np.exp(model.predict(forecast[features])).round(2)

    # розкид справжніх даних навколо моделі
    spread = (np.log(data["pests"]) - model.predict(data[features])).std()
    # симуляція: прогноз + випадковий шум; шум множиться, тому на малих значеннях він теж малий
    rng = np.random.default_rng(42)
    forecast[study + "_sim"] = np.exp(model.predict(forecast[features]) + rng.normal(0, spread, len(forecast))).round(2)


# ціна за кг і витрати на варіант: поставити справжні значення
price = 30
costs = {"study1": 0, "study2": 0, "study3": 0, "control": 0}

# номер варіанта в таблиці врожаю -> назва стовпця
names = {1: "study1", 2: "study2", 3: "study3", 4: "control"}

# таблиці врожаю за роками
harvest_files = {2025: "harvest_2025.csv", 2026: "harvest_2026.csv"}

harvest_parts = []
for year, file_name in harvest_files.items():
    file_path = os.path.join(data_dir, file_name)
    part = pd.read_csv(file_path)
    part["year"] = year
    harvest_parts.append(part)

harvest_table = pd.concat(harvest_parts, ignore_index=True)
harvest_table["variant"] = harvest_table["study"].map(names)

# дохід = вага врожаю * ціна - витрати на варіант
harvest_table["income"] = harvest_table["harvest_weight"] * price - harvest_table["variant"].map(costs)


# прогноз врожаю варіанта на наступний рік: пряма лінія через роки (forecast_year береться з прогнозу шкідників)
study_data = harvest_table[harvest_table["variant"] == "study2"]
harvest_model = LinearRegression()
harvest_model.fit(study_data[["year"]], study_data["harvest_weight"])
harvest_forecast = float(harvest_model.predict(pd.DataFrame({"year": [forecast_year]}))[0])
# дохід прогнозуємо з прогнозу врожаю: вага * ціна - витрати
income_forecast = harvest_forecast * price - costs["study2"]

for study in common_studies:
    draw_chart(study, long_table, forecast, forecast_year)
    
draw_harvest(harvest_table, "study2", forecast_year, harvest_forecast)
draw_income(harvest_table, "study2", forecast_year, income_forecast)
