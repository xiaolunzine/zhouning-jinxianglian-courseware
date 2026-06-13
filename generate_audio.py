import pyttsx3
import os

def generate_audio(text, output_file):
    engine = pyttsx3.init()
    
    # 设置中文语音
    voices = engine.getProperty('voices')
    for voice in voices:
        if hasattr(voice, 'language') and 'zh' in voice.language:
            engine.setProperty('voice', voice.id)
            break
        elif hasattr(voice, 'languages') and voice.languages and 'zh' in voice.languages[0]:
            engine.setProperty('voice', voice.id)
            break
    
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    print(f"音频已保存到: {output_file}")

# 生成地理位置讲解
text1 = "周宁县七步镇后洋村位于福建省东北部山区，地处鹫峰山脉东麓，平均海拔约800米。这里属于中亚热带季风气候区，四季分明，雨量充沛，为森林生长提供了得天独厚的自然条件。"
generate_audio(text1, "E:\\桌面\\新建文件夹\\audio_location.wav")

# 生成气候特征讲解
text2 = "周宁县属于中亚热带海洋性季风气候，年均气温约15摄氏度，年降水量超过2000毫米，年均湿度达78%。云雾多、雨水足的气候特点，为金线莲等名贵药材的生长提供了完美条件。"
generate_audio(text2, "E:\\桌面\\新建文件夹\\audio_climate.wav")

print("所有语音文件生成完成！")