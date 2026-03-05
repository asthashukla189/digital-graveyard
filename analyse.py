import pandas as pd
import sqlite3

# ----------------------------------
# LOAD CSV INTO SQLITE DATABASE
# Think of this as importing your 
# Excel sheet into a proper database
# ----------------------------------
df = pd.read_csv('digital_graveyard_clean.csv')

conn = sqlite3.connect('graveyard.db')
df.to_sql('products', conn, if_exists='replace', index=False)
print("Database ready. Running queries...\n")

# ----------------------------------
# QUERY 1 — Kills per year
# Which year did Google kill the most?
# ----------------------------------
q1 = pd.read_sql("""
    SELECT year_killed, COUNT(*) as total_killed
    FROM products
    GROUP BY year_killed
    ORDER BY year_killed
""", conn)
print("--- Kills Per Year ---")
print(q1)

# ----------------------------------
# QUERY 2 — Kills by category
# What type of product dies most?
# ----------------------------------
q2 = pd.read_sql("""
    SELECT category, COUNT(*) as total_killed
    FROM products
    GROUP BY category
    ORDER BY total_killed DESC
""", conn)
print("\n--- Kills by Category ---")
print(q2)

# ----------------------------------
# QUERY 3 — Average lifespan by category
# Do apps die faster than hardware?
# ----------------------------------
q3 = pd.read_sql("""
    SELECT category, 
           ROUND(AVG(lifespan_years), 1) as avg_lifespan,
           COUNT(*) as total
    FROM products
    GROUP BY category
    ORDER BY avg_lifespan
""", conn)
print("\n--- Avg Lifespan by Category ---")
print(q3)

# ----------------------------------
# QUERY 4 — Short lived products
# Products killed in under 2 years
# ----------------------------------
q4 = pd.read_sql("""
    SELECT name, category, lifespan_years, year_killed
    FROM products
    WHERE lifespan_years < 2
    ORDER BY lifespan_years ASC
    LIMIT 10
""", conn)
print("\n--- Products Killed Under 2 Years ---")
print(q4)

# ----------------------------------
# SAVE ALL QUERY RESULTS
# Each becomes one chart in Power BI
# ----------------------------------
q1.to_csv('kills_per_year.csv', index=False)
q2.to_csv('kills_by_category.csv', index=False)
q3.to_csv('lifespan_by_category.csv', index=False)
q4.to_csv('short_lived_products.csv', index=False)

print("\nAll CSVs saved. Ready for Power BI.")
conn.close()