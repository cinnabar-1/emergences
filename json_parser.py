import json
import os
import pandas as pd
import re

def extract_jd_logistics_numbers(text):
    """
    从文本中提取京东物流订单号
    """
    pattern = re.compile(r'(?:JD|JDX|JDVC)\d{10,15}', re.IGNORECASE)
    return pattern.findall(text)

def parse_json(path):
    # 读取 JSON 文件
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
        nikeName = data.get("session").get("displayName")
        messageList = data.get("messages")
        messageList = sorted(messageList, key=lambda item: item["createTime"])
        # 取最新的一条
        # messageList = [messageList[0]];
        contentSet = ""
        keyMsg = []
        for msg in messageList:
            # 文本消息类型，localType == 1，还有文件类型，图片类型，等
            if msg.get("localType") == 1:
                content = msg.get("content")
                keyMsg.append(extract_jd_logistics_numbers(content))
                print("content:\n"+content)
                print("key:\n"+str(keyMsg))
                contentSet += "\n"
                contentSet += content
        # print(nikeName)
        # print(contentSet)
        c = {
            "name": nikeName,
            "content": contentSet,
            "keyMsg": keyMsg
        }
        return c
        

def write_excel(data):
    df = pd.json_normalize(data)
    df.to_excel("output.xlsx", index=False, engine="openpyxl")
    print("JSON 已成功转换为 Excel")
    
# 指定目录
files = os.scandir(r"C:\Users\lr\Downloads\texts")
all = []
for entry in files:
    if entry.is_file():
        data = parse_json(entry.path)
        all.append(data)
    elif entry.is_dir():
        print("目录:", entry.name)
write_excel(data=all)

# def extract_jd_logistics_numbers(text):
#     """
#     从文本中提取京东物流订单号
#     """
#     pattern = re.compile(r'\b(?:JD|JDX|JDVC)?\d{10,15}\b', re.IGNORECASE)
#     return pattern.findall(text)

# results = extract_jd_logistics_numbers('''JD0250337353615
#                                    （池丹 大庆市麒麟啤酒''')
# print(results)
# jd_numbers = [m[0] if isinstance(m, tuple) else m for m in results]
# print(jd_numbers)
