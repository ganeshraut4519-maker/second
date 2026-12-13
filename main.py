import gc
import logging
import csv
import json
import yaml
import pyodbc
logging.basicConfig(format='%(asctime)s-%(levelname)s-%(message)s',
                    level=logging.INFO
                    )

def read_data():
    try:
        all_files = []
        logging.info('creating new list')

        with open('online.csv') as csvfile:
            read_csv = csv.DictReader(csvfile)
            all_files.extend(list(read_csv))

        with open('debit.yaml') as yamlfile:
            read_yaml = yaml.safe_load(yamlfile)
            all_files.extend(read_yaml)

        with open('credit.json') as jsonfile:
            read_json = json.load(jsonfile)
            all_files.extend(read_json)
            logging.info('adding data on new list')

        return all_files
    except Exception as e:
        print(e)
        logging.exception('error occured on reading file and adding data')
def append_data_into_csv(all_files):
    try:
        with open('customer.csv', 'w',newline='') as csvfile:
            fieldnames=all_files[0].keys()
            data1=csv.DictWriter(csvfile, fieldnames=fieldnames)
            data1.writeheader()
            data1.writerows(all_files)
            logging.info('created new csv file')
    except Exception as f:
        print(f)
        logging.exception('error occur on writing new csv file')
def connect_to_db():
    try:
        conn=pyodbc.connect('Driver={ODBC Driver 17 for SQL Server};'
                            'database=project;'
                            'server=DESKTOP-JM718LQ\\SQLEXPRESS;'
                            'Trusted_connection=Yes;')
        print('Connected to database...')
        logging.info('Connected to database')
        cursor=conn.cursor()
        with open('customer.csv') as csvfile:
            data=csv.DictReader(csvfile)

            for i in data:
                logging.info('inserting data into database')
                if i['Transaction_ID'].startswith('ON'):
                    cursor.execute('insert into Online_Transaction(PAN,Customer_Name,Transaction_ID,Amount,Transaction_Date)'
                                   'values(?,?,?,?,?)',
                                   (i['PAN'],i['Customer_Name'],i['Transaction_ID'],i['Amount'],i['Date']))
                elif i['Transaction_ID'].startswith('DB'):
                    cursor.execute('insert into Debit_Card_Transaction(PAN,Customer_Name,Transaction_ID,Amount,Transaction_Date)'
                                   'values(?,?,?,?,?)',
                                   (i['PAN'],i['Customer_Name'],i['Transaction_ID'],i['Amount'],i['Date']))
                else:
                    cursor.execute(
                        'insert into Credit_Card_Transaction(PAN,Customer_Name,Transaction_ID,Amount,Transaction_Date)'
                        'values(?,?,?,?,?)',
                        (i['PAN'], i['Customer_Name'], i['Transaction_ID'], i['Amount'], i['Date']))

        cursor.commit()
    except Exception as p:
        print(p)
        logging.exception('error occured on connecting to database and adding data')
    finally:
        cursor.close()
        logging.info('connection closed')
        conn.close()

def main():
    all_files=read_data()
    append_data_into_csv(all_files)
    connect_to_db()
    del all_files
    gc.collect()
    logging.info('collected garbage')
if __name__ == "__main__":
    main()