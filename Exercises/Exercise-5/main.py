import psycopg2
import os
import csv

def create_schema(cur):
    with open("schema.sql", "r") as f:
        sql = f.read()

    cur.execute(sql)

def insert_data(cur):
    data_to_insert = {}
    for file in os.listdir('data/'):
        data = []
        with open("data/" + file, newline='', encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)

            if file == 'transactions.csv':
                data = []
                for row in reader:
                    data.append(row[:3] + row[5:])
            else:
                data = list(reader)
        
        data_to_insert[file] = data

    cur.executemany("""
        INSERT INTO products (product_id, product_code, product_description)
        VALUES (%s, %s, %s)
        ON CONFLICT (product_id) DO NOTHING;
    """, data_to_insert['products.csv'])

    cur.executemany("""
        INSERT INTO accounts (customer_id, first_name, last_name, address_1, address_2, city, "state", zip_code, join_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (customer_id) DO NOTHING;
    """, data_to_insert['accounts.csv'])

    cur.executemany("""
        INSERT INTO transactions (transaction_id, transaction_date, product_id, quantity, account_id)
        VALUES (%s, %s, %s, %s, %s);
    """, data_to_insert['transactions.csv'])
                        


def main():
    host = "postgres"
    database = "postgres"
    user = "postgres"
    pas = "postgres"
    conn = psycopg2.connect(host=host, database=database, user=user, password=pas)
    # your code here
    cur = conn.cursor()

    create_schema(cur)
    insert_data(cur)

    conn.commit()
    
    cur.close()
    conn.close()



if __name__ == "__main__":
    main()
