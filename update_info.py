import os
import re

dir_path = "/Users/wzm/Desktop/个人网页/"
files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

for fname in files:
    path = os.path.join(dir_path, fname)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 通用替换
    content = content.replace('mika@example.com', '1805279661@qq.com')
    content = content.replace('>MIKA<', '>WZM<')
    content = content.replace('Mika · 电商设计师', '王志敏 · 电商设计师')
    content = content.replace('href="#">站酷', 'href="https://www.zcool.com.cn/u/16123623">站酷')
    
    # title 中的 Mika 替换为 王志敏
    content = re.sub(r'<title>(.*?)Mika(.*?)</title>', r'<title>\1王志敏\2</title>', content)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("通用替换完成")
