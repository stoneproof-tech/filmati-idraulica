import json
g=json.load(open('nuvola/lavori.json')); print(json.dumps(sorted(g['gruppi'])))
