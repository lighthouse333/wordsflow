from faster_whisper import WhisperModel
import json

model = WhisperModel("small", device="cpu", compute_type="int8")

segments, info = model.transcribe(
    "audio.mp3",
    language="zh",
    word_timestamps=True,
    ##根据语境优化识别效果
    initial_prompt=("现在是期末考试周，我在复习数字信号处理、数字电路和时序逻辑。教材有好几章，还得做题刷题。"),
    beam_size=5,
)

data = []

for segment in segments:
    for word in segment.words:
        print(word.start, word.end, word.word)
        item = {
                "text":word.word,
                "start":word.start,
                "end":word.end,
                "probability":word.probability
                    }
        data.append(item)

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4) 

