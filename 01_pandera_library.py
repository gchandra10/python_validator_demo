import pandera.pandas as pa
from pandera import Column, DataFrameSchema, Check
import pandas as pd
import json

products_df = pd.DataFrame({
    'product_id': [100, 101, 102, 103],
    'product_name': ['Calculator', 'Keyboard', 'Phone', 'Mouse']
})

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

valid_product_ids = set(products_df["product_id"].unique())

schema = DataFrameSchema({
    "user_id": Column(int, Check.gt(0)),
    
    "email": Column(
        str,
        Check.str_matches(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"),
        nullable=True
    ),
    
    "age": Column(
        int,
        Check.between(1, 120),
        nullable=True
    ),

    "name": Column(
        str,
        Check.str_length(min_value=1),
        nullable=True
    ),
    
    "signup_date": Column(
        str,
        Check.str_matches(r"^\d{4}-\d{2}-\d{2}$"),
        nullable=True
    ),
    
    "score": Column(
        int,
        Check.between(0, 100)
    ),
    
    "price": Column(float, Check.gt(0)),
    "quantity": Column(int, Check.ge(0)),
    "total": Column(float, Check.gt(0)),
    
    "product_id": Column(
        int,
        [
            Check.ge(100),
            Check.isin(valid_product_ids)
        ]
    )
})

try:
    schema.validate(df, lazy=True)
    print("All rows valid")
    print(validated_df)
except pa.errors.SchemaErrors as err:
    
    # print(json.dumps(err.message, indent=2))
    
    print("Schema errors and failure cases:")
    print(err.failure_cases)
    
    print("\nDataFrame object that failed validation:")
    print(err.data)
    
    # print(err)
    
    # print(err.failure_cases.groupby("check").agg({
    #     "index": "count",
    #     "column": lambda x: x.unique().tolist(),
    #     "failure_case": lambda x: x.unique().tolist()
    # }).rename(columns={"index": "violation_count"}))
    
finally:
    print("Validation complete")