import json
with open("output.json", "r", encoding="utf-8") as f:
    data = json.load(f)


current=[]
result=[]
punctuations = ("，","。","？","！",",",".","!","?")

#合并函数
def merge_words(current):
    starttime=current[0]["start"]
    endtime=current[-1]["end"]
    text="".join([item["text"] for item in current])
    text=text.rstrip("".join(punctuations))
    return {"start":starttime,"end":endtime,"text":text}

for item in data:
    current.append(item)

    if item["text"].endswith(punctuations):
        result.append(merge_words(current))
        print(result[-1])
        current=[]

if current:
    result.append(merge_words(current))
    print(result[-1])

with open("merged_output.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print(f"共合并了{len(result)}条语音片段")