
from langchain_ollama import ChatOllama  # 使用新的导入
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

print("正在初始化DeepSeek模型...")
# 初始化本地 Ollama 的 DeepSeek 模型
model = ChatOllama(model="deepseek-r1:14b")

print("正在创建提示模板...")
# 创建一个聊天提示模板，设置模板内容为"讲个关于 {topic} 的笑话吧"
prompt = ChatPromptTemplate.from_template("讲个关于 {topic} 的笑话吧")

print("正在初始化输出解析器...")
# 初始化输出解析器，用于将模型的输出转换为字符串
output_parser = StrOutputParser()

print("正在构建处理链...")
# 构建一个处理链
chain = prompt | model | output_parser

print("正在调用模型生成关于程序员的笑话...")
try:
    result = chain.invoke({"topic": "程序员"})
    print("="*50)
    print("生成的笑话:")
    print(result)
    print("="*50)
except Exception as e:
    print(f"发生错误: {e}")