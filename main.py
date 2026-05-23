from emails import EMAILS
from classifier import classificar


def classificar_todos() -> None:
    """Percorre todos os emails, classifica cada um e imprime o resultado."""

    for email in EMAILS:
        categoria = classificar(email)

        print(f"[{email['id']}] {email['assunto']} → {categoria}")


if __name__ == "__main__":
    classificar_todos()
