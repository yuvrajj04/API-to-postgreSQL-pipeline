def transform_data(data,last_id):
    cleaned = []

    for user in data:

        if user["id"] <= last_id:
            continue  # skip already processed data

        cleaned.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
        })

    return cleaned