import argparse
import csv
from collections import defaultdict

from tabulate import tabulate

parser = argparse.ArgumentParser()
parser.add_argument('--files', nargs='+')
parser.add_argument('--report')


def get_table(data):
    try:
        table = tabulate(data, headers='keys', tablefmt='psql')
        return table

    except Exception as e:
        print(e)


def get_average_ratings(data):
    try:
        ratings_by_brand = defaultdict(list)

        for item in data:
            item_brand = item['brand']
            item_rating = float(item['rating'])
            ratings_by_brand[item_brand].append(item_rating)

        avg_ratings = [
            {'brand': brand, 'rating': round(sum(ratings) / len(ratings), 2)}
            for brand, ratings in ratings_by_brand.items()
        ]
        sorted_avg_ratings = sorted(avg_ratings, key=lambda x: x['rating'], reverse=True)

        return sorted_avg_ratings

    except ValueError:
        print('Invalid rating value')

    except ZeroDivisionError:
        print('No ratings found')

    except Exception as e:
        print(e)


def read_all_files(*files):
    try:
        data = []
        for file_name in files:
            data.extend(read_csv_file(file_name))
        return data

    except Exception as e:
        print(e)


def read_csv_file(file_name):
    try:
        with open(f'files/{file_name}', 'r') as file:
            reader = csv.DictReader(file)
            data = list(reader)
            return data

    except FileNotFoundError:
        print('File not found')

    except Exception as e:
        print(e)


def get_params_from_args():
    try:
        args = parser.parse_args()
        files = args.files

        if not files:
            raise Exception('No files provided')

        report = args.report
        return files, report

    except Exception as e:
        print(e)


def execute():
    try:
        files, args = get_params_from_args()

        csv_data = read_all_files(*files)

        if args.report == 'average-rating':
            average_rating = get_average_ratings(csv_data)
            table = get_table(average_rating)
        else:
            table = get_table(csv_data)

        print(table)

    except FileNotFoundError:
        print('File not found')

    except Exception as e:
        print(e)


if __name__ == "__main__":
    execute()
