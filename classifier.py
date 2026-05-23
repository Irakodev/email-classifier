from openai import OpenAI
from config import OPENAI_API_KEY


def classificar(email: dict) -> str:
    """Classifica um email em uma das categorias: suporte, vendas, spam, urgente, duvida."""

    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = f"""Classifique o email abaixo em exatamente uma das categorias: suporte, vendas, spam, urgente, duvida.
Responda apenas com a categoria, sem explicações.

Assunto: {email['assunto']}
Corpo: {email['corpo']}"""

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    categoria = resposta.choices[0].message.content.strip().lower()

    return categoria
