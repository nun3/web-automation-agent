from browser_use import Agent, ChatOpenAI
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def main():
    llm = ChatOpenAI(model="gpt-4.1-mini")
    task = """Acesse a página https://bibliotechapp.vercel.app/login e execute as seguintes ações:
    
    1. Faça login com:
       - Email: console.log.nun3@gmail.com
       - Senha: 123456
    
    2. Após o login, cadastre um novo livro
    
    3. Confirme se o livro foi cadastrado com sucesso"""
    agent = Agent(task=task, llm=llm)
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())