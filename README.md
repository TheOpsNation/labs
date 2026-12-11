# OpsNation Labs

Exercícios práticos que rodam na sua máquina, sem custo e com verificação automática.

[Organização](https://github.com/TheOpsNation) · [Jobs](https://github.com/TheOpsNation/jobs) · [Roadmaps](https://github.com/TheOpsNation/roadmaps) · [Labs](https://github.com/TheOpsNation/labs)

## Exercícios

| Exercício | Tecnologia | Nível | Objetivo | Tempo |
| --- | --- | --- | --- | --- |
| [Mudança já compartilhada](exercises/git-revert/) | Git | Iniciante | Desfazer um commit sem reescrever o histórico | 20 min |
| [Rota que mais falha](exercises/log-triage/) | Linux (shell ou Python) | Iniciante | Analisar um log de acesso | 20 min |
| [Healthcheck](exercises/healthcheck/) | Python e HTTP | Intermediário | Sair com o código certo, inclusive em timeout | 45 min |

Todos estão em **rascunho**.

## Como usar

```
git clone https://github.com/TheOpsNation/labs
cd labs/exercises/log-triage
```

Leia o README do exercício e valide com o `check.py`. Requer Python 3; o de Git também requer Git. Não execute código que você não leu.

## Contribua

Para um novo laboratório, use o [modelo](templates/lab.md): custo zero, validação por um comando, limpeza e ambiente testado. O CI exige um teste para cada exercício. Veja o [guia](https://github.com/TheOpsNation/.github/blob/main/CONTRIBUTING.md).

## Licença

Código e configurações: [MIT](LICENSE). Enunciados e textos: [CC BY 4.0](LICENSE-CONTENT).

---

**OpsNation** — One Nation. Endless Engineering.
