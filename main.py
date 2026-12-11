import os
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression

from charts import draw_chart, draw_harvest, draw_income

data_dir = os.path.abspath(os.path.join(__file__, "..", "data"))
audit_dir = os.path.abspath(os.path.join(__file__, "..", "audit"))
os.makedirs(audit_dir, exist_ok=True)

key_col = "week"
target_col = "harvest"

numeric_2025 = ["week", "study1", "study2", "study3", "control", "harvest"]
required_2025 = ["week", "study1", "study2", "study3", "control"]

numeric_2026 = ["week", "study2", "control", "harvest"]
required_2026 = ["week", "study2", "control"]


def create_audit_file(name, report):
    audit = pd.DataFrame(report)

    audit.to_csv(os.path.join(audit_dir, name), index=False)


def record(df, report, field, rule, mask):
    take = mask.fillna(False)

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


def audit_table(table_name, audit_name, numeric, required):
    report = []

    file_path = os.path.join(data_dir, table_name)

    raw_data = pd.read_csv(file_path, dtype="string", keep_default_na=False)

    missing_col = set(required) - set(raw_data.columns)
    if missing_col:
        raise ValueError(f"Пропущено {missing_col}")

    str_data = raw_data.apply(lambda column: column.str.strip())

    df = str_data.replace("", pd.NA)

    for col in required:
        record(df, report, col, "пропущене значення", df[col].isna())

    for col in numeric:
        value = pd.to_numeric(df[col], errors="coerce")
        record(df, report, col, "у стовпець передано текст", df[col].notna() & value.isna())

        if col == "week":
            outside = value.lt(1) | value.mod(1).ne(0)
            record(df, report, col, "значення менше за 1 або не ціле", value.notna() & outside)
        else:
            outside = value.lt(0)
            record(df, report, col, "значення менше за 0", value.notna() & outside)

    record(df, report, "рядок", "дублікати рядків", df.duplicated())

    record(df, report, "week", "однаковий тиждень", df[key_col].duplicated(keep=False))

    create_audit_file(audit_name, report)

    return df

df_2025 = audit_table(table_name="table_2025.csv", audit_name="audit_2025.csv", numeric=numeric_2025, required=required_2025)
df_2026 = audit_table(table_name="table_2026.csv", audit_name="audit_2026.csv", numeric=numeric_2026, required=required_2026)

tables = {
    2025: df_2025,
    2026: df_2026
}

columns_set = []
for table in tables.values():
    columns_set.append(set(table.columns))

common_studies_set = set.intersection(*columns_set)

filtered_studies = []
for col in common_studies_set:
    if col.startswith("study"):
        filtered_studies.append(col)

common_studies = sorted(filtered_studies)

parts = []
for year, table in tables.items():
    part = table.melt(id_vars=key_col, value_vars=common_studies, var_name="experiment", value_name="pests")
    part["year"] = year

    parts.append(part)

long_table = pd.concat(parts, ignore_index=True)

long_table["week"] = pd.to_numeric(long_table["week"], errors="coerce")
long_table["pests"] = pd.to_numeric(long_table["pests"], errors="coerce")

long_table = long_table.dropna(subset=["week", "pests"])
long_table = long_table[long_table["pests"] > 0]

long_table["week_sq"] = long_table["week"] ** 2

features = ["week", "week_sq", "year"]

forecast_year = long_table["year"].max() + 1
forecast = pd.DataFrame({"week": range(1, 8)})
forecast["week_sq"] = forecast["week"] ** 2
forecast["year"] = forecast_year

for study in common_studies:
    data = long_table[long_table["experiment"] == study]

    model = LinearRegression()
    model.fit(data[features], np.log(data["pests"]))

    forecast[study] = np.exp(model.predict(forecast[features])).round(2)

    spread = (np.log(data["pests"]) - model.predict(data[features])).std()

    rng = np.random.default_rng(42)
    forecast[study + "_sim"] = np.exp(model.predict(forecast[features]) + rng.normal(0, spread, len(forecast))).round(2)


price = 30
costs = {"study1": 0, "study2": 0, "study3": 0, "control": 0}

names = {1: "study1", 2: "study2", 3: "study3", 4: "control"}

harvest_files = {2025: "harvest_2025.csv", 2026: "harvest_2026.csv"}

harvest_parts = []
for year, file_name in harvest_files.items():
    file_path = os.path.join(data_dir, file_name)
    part = pd.read_csv(file_path)
    part["year"] = year
    harvest_parts.append(part)

harvest_table = pd.concat(harvest_parts, ignore_index=True)
harvest_table["variant"] = harvest_table["study"].map(names)

harvest_table["income"] = harvest_table["harvest_weight"] * price - harvest_table["variant"].map(costs)

study_data = harvest_table[harvest_table["variant"] == "study2"]
harvest_model = LinearRegression()
harvest_model.fit(study_data[["year"]], study_data["harvest_weight"])
harvest_forecast = float(harvest_model.predict(pd.DataFrame({"year": [forecast_year]}))[0])

income_forecast = harvest_forecast * price - costs["study2"]


for study in common_studies:
    draw_chart(study, long_table, forecast, forecast_year)

draw_harvest(harvest_table, "study2", forecast_year, harvest_forecast)
draw_income(harvest_table, "study2", forecast_year, income_forecast)
