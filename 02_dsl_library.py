import pandas as pd
from data_quality_dsl import (
    DataValidator,
    Rule,
    between,
    not_null,
    unique_values,
    matches_pattern,
    valid_date_format,
    within_standard_deviations,
    foreign_key_exists,
)

# Reference table for foreign key validation
products_df = pd.DataFrame({
    'product_id': [100, 101, 102, 103],
    'product_name': ['Calculator', 'Keyboard', 'Phone', 'Mouse']
})

# Sample dataset with intentional issues for each validation
df = pd.DataFrame({
    'user_id':      [1, 2, 2, 3, 4, 5, 6, 7, 8, 9],
    'email':        ['ross@geller.com','invalid','rachel@centralperk','','monica@chefs', 'chandler@bing.com','joey@tribiani', 'phoebe@smellycat.org','gunther@perk.com','janice@ohmygod.com'],
    'age':          [29, -3, 34, 150, 28, 55, 0, 120, 999, 17],
    'name':         ['Ross', 'Rachel', None, 'Joey', 'Monica', 'Chandler', 'Phoebe', 'Gunther', '', 'Janice'],
    'signup_date':  ['2025-03-01','03/01/2025','2025-11-31','2025-07-15','13/01/2025','2024-12-31','2025-01-01','2025-02-28','2025-02-29','2025-06-30'],
    'score':        [55, 60, 58, 62, 61, 59, 57, 56, 700, 54],
    'price':        [10.0, 5.0, 7.5, 2.0, 100.0, 1.0, 3.33, 4.5, 9.0, 0.99],
    'quantity':     [2, 3, 4, 10, 1, 5, 3, 2, 7, 1],
    'total':        [20.0, 15.0, 30.0, 25.0, 100.0, 5.0, 9.99, 9.0, 70.0, 0.99],
    'product_id':   [200, 201, 999, 202, 203, 200, 201, 202, 203, 200]
})

# Build validator with all built-in validations
validator = DataValidator()

# 1) Uniqueness
validator.add_rule(Rule("Unique user_id", unique_values('user_id'), "User IDs must be unique"))

# 2) Null checks
validator.add_rule(Rule("Name not null", not_null('name'), "Name cannot be null or empty"))

# 3) Range checks
validator.add_rule(Rule("Age in range", between('age', 0, 120), "Age must be between 0 and 120"))

# 4) Regex pattern for email
validator.add_rule(Rule("Valid email format", matches_pattern('email', r'^[^@]+@[^@]+\.[^@]+$'), "Invalid email format"))

# 5) Date format validation (YYYY-MM-DD)
validator.add_rule(Rule("Signup date format", valid_date_format('signup_date', "%Y-%m-%d"), "Date must be YYYY-MM-DD and valid"))

# 6) Statistical outlier detection (3 standard deviations from mean)
validator.add_rule(Rule("Score within 3 std devs", within_standard_deviations('score', 3), "Score is an outlier"))

# 7) Referential integrity (foreign key)
validator.add_rule(Rule("Valid product_id", foreign_key_exists('product_id', products_df, 'product_id'), "Unknown product_id"))

# Optional: Custom cross-column rule (additional feature, not strictly 'built-in')
def total_matches_price_times_quantity(df):
    return (df['total'].round(2) == (df['price'] * df['quantity']).round(2))

validator.add_rule(Rule("Total equals price × quantity", total_matches_price_times_quantity, "Total must equal price × quantity"))

# Run validation and inspect issues
issues = validator.validate(df)
for issue in issues:
    print(f"{issue['rule']}: {issue['violations']} violations — {issue['message']}")
    print(f" Sample rows: {issue.get('sample_rows', [])}")