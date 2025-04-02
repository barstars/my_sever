import json as js

# Загружаем JSON
with open("finance/json_clean.json", "r", encoding="utf-8") as f:
    json_data = js.load(f)

# Проходим по всем уровням
for level_1_key in json_data.keys():
    for level_2_key in json_data[level_1_key].keys():
        data = json_data[level_1_key][level_2_key]
        unique_data = {}
        for i in data:
        	unique_data[i["title"]] = i["commission"]

        json_data[level_1_key][level_2_key] = unique_data
# Записываем обратно
with open("finance/json.json", "w", encoding="utf-8") as f:
    js.dump(json_data, f, indent=4)

print("✅ Дубликаты удалены и JSON сохранён!")
