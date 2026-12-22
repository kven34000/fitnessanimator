import json, os
_P = json.load(open(os.path.dirname(os.path.abspath(__file__)) + "/vo/parts.json"))
PARTS = [(i, j, s) for i, (t, p) in enumerate(_P) for j, (sp, s) in enumerate(p) if sp == "N"]
