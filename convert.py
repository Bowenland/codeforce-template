import json

with open("template.cpp", "r", encoding="utf-8") as f:
    code = f.read()

data = {
    "suggestions": [
        {
            "label": "mytemplate",
            "kind": 1,
            "detail": "C++竞赛模板",
            "insertText": code
        }
    ]
}

with open("template.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("template.json 生成成功！")