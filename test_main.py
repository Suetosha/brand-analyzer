import csv
import os
import pytest
import main

APPLE = 'Apple'
SAMSUNG = 'Samsung'
RATINGS_BY_BRAND = {APPLE: [4.8, 4.6], SAMSUNG: [4.1, 3.9]}


@pytest.fixture
def sample_data():
    return [
        {'brand': APPLE, 'rating': rating} for rating in RATINGS_BY_BRAND[APPLE]
    ] + [
        {'brand': SAMSUNG, 'rating': rating} for rating in RATINGS_BY_BRAND[SAMSUNG]
    ]


def test_should_return_average_ratings_by_companies(sample_data):
    result = main.get_average_ratings(sample_data)
    assert isinstance(result, list)
    assert result[0]['brand'] == APPLE
    assert result[0]['rating'] == round(sum(RATINGS_BY_BRAND[APPLE]) / len(RATINGS_BY_BRAND[APPLE]),2)
    assert result[1]['brand'] == SAMSUNG
    assert result[1]['rating'] == round(sum(RATINGS_BY_BRAND[SAMSUNG]) / len(RATINGS_BY_BRAND[SAMSUNG]), 2)



def test_should_return_table(sample_data):
    table = main.get_table(sample_data)
    assert isinstance(table, str)
    assert APPLE in table
    assert SAMSUNG in table
    assert (str(rating) in table for rating in RATINGS_BY_BRAND[APPLE] + RATINGS_BY_BRAND[SAMSUNG])


@pytest.fixture
def csv_test_files(sample_data):
    files_dir = os.path.join(os.getcwd(), "files")

    file1 = os.path.join(files_dir, "data1.csv")
    file2 = os.path.join(files_dir, "data2.csv")

    headers = ['brand', 'rating']

    first_row = sample_data[0]
    rows1 = [(first_row['brand'], first_row['rating'])]

    last_row = sample_data[1]
    rows2 = [(last_row['brand'], last_row['rating'])]

    for file, rows in [(file1, rows1), (file2, rows2)]:
        with open(file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)

    yield ["data1.csv", "data2.csv"]

    for file in [file1, file2]:
        os.remove(file)


def test_should_read_csv_file(csv_test_files, sample_data):
    file_name = csv_test_files[0]
    data = main.read_csv_file(file_name)
    assert isinstance(data, list)

    first_row = data[0]
    assert first_row.get('brand')
    assert first_row['brand'] == APPLE

    assert first_row.get('rating')
    assert first_row['rating'] == str(sample_data[0]['rating'])
