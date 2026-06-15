def get_data_index(records,data_id):
    for i, data in enumerate(records):
        if data["id"] == data_id:
            return i
    return -1