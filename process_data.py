import json
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--in_file", type=str, default="data/public_test.json")
parser.add_argument("--out_file", type=str, default="data/new_public_test.json")
args = parser.parse_args()

file_name = [args.in_file]

wtb_list = ['翻譯成文言文：', '幫我把這句話翻譯成文言文', '這句話在古代怎麼說：', '把這句話翻譯成文言文：', '將下麵句子翻譯成文言文：', '這句話在中國古代怎麼說：', '翻譯成古文：']
btw_list = ['文言文翻譯：', '把這句話翻譯成現代文。', '翻譯成現代文：', '將下麵句子翻譯成現代文：', '翻譯成白話文：', '幫我把這句話翻譯成現代文']

for file in file_name:
    with open(file, "r") as f:
        data = json.load(f)
    for d in data:
        tmp = d["instruction"].split('\n')
        match = False
        for i in range(2):
            if tmp[i] in wtb_list:
                match = True
                tmp[i] = "把這句話翻譯成文言文："
            if tmp[i] in btw_list:
                match = True
                tmp[i] = "把這句話翻譯成白話文："
        if match:
            d["instruction"] = tmp[1] + tmp[0]
        else:
            d["instruction"] = tmp[0] + tmp[1]

    with open(args.out_file, "w", encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)