`#######提示词工程#######`
`1,身份：你是谁？`
`告诉AI他的角色，这能瞬间拉高他的专业水平。不要用模糊的话`
例如：你是一个拥有10年经验的资深python工程师。
`2，任务与背景：你要干什么？`
`把背景信息交代清楚，不要让AI去猜`
下面是一段用于CSV文件的代码，但我运行报错了，请帮我解释报错原因，并给出修改后的完整代码。
`3，限制条件：什么不能干？`
`这是最容易忘的，你不限制他，他就会放飞自我。你要明确告诉他数字，格式语气。`
回答必须控制在100字以内，直接给出结论，禁止使用任何复杂的专业术语，用大白话解释。
`4，输出格式：长什么样？`
`如果你要那他的结果去写代码就必须规定格式。`
请直接输出python代码，不要输出任何Markdown格式符，不要加任何解释说明。
`迭代；不要想着一次就能写出完美的提示词要不断优化。`




`##我在准备通行证（headers）。`
`我在打包聊天记录（data）。`
`我在寄快递（post）。`
`我在拆快递找内容（result["choices"]...）。`
`我在存档（append）`
🧱 积木一：准备工作（办网线、拿钥匙）
python
# 1. 连网址（告诉程序要去哪找大模型）
url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

# 2. 拿钥匙（证明你有权限）
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
（大白话：这部分永远是固定的，复制粘贴就行，不用动脑子。）

🧱 积木二：组装大脑（把记忆和问题打包）
python
# 准备一个列表，里面装 system 人设
messages = [{"role": "system", "content": "你是导师..."}]

# 用户输入一句话，用 append 扔进记忆里
messages.append({"role": "user", "content": user_input})

# 把记忆打包成要求的 JSON 格式
data = {
    "model": "qwen3.7-flash",
    "messages": messages
}
（大白话：这就是把“你以前说过的话”+“你现在说的话”装进一个包裹里。）

🧱 积木三：寄快递（发请求）
python
# 用 requests.post 把包裹发出去
response = requests.post(url, headers=headers, json=data)
（大白话：这就是你之前学的 W11 网络请求，一模一样，连格式都没变。）
🧱 积木四：拆快递（提取 AI 的回答）

python
# 如果状态码是 200（说明对方收到了）
if response.status_code == 200:
    # 把返回的 JSON 变成 Python 字典
    result = response.json()
    # 按照固定的路径，把 AI 的话抠出来
    ai_reply = result["choices"][0]["message"]["content"]
    # 打印出来
    print(ai_reply)
    # 【最重要】把 AI 的话也塞进记忆里，这样下次才能聊
    messages.append({"role": "assistant", "content": ai_reply})
（大白话：包裹里有一堆乱七八糟的东西，你就死死盯住 content 这个词，它就是 AI 说的话。）


