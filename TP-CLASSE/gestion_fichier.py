import json
cat = {
    'imprimente':{
        'prix':1200,
        'stock':15
    }
}
with open("cat.json", "w", encoding="UTF-8") as f:
    json.dump(cat, f)

with open("cat.json", "r", encoding="UTF-8") as f:
    print(json.load(f))

