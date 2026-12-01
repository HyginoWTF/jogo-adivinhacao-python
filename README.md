# 🎯 Jogo de Adivinhação em Python

Meu segundo projeto de programação! 🎉

O computador sorteia um número de 1 a 100 e eu tenho que descobrir qual é. A cada palpite, o jogo diz se o número é maior ou menor, e no final mostra em quantas tentativas eu acertei.

## Como funciona

- O computador escolhe um número aleatório entre 1 e 100
- Eu digito um palpite
- O jogo avisa se o número secreto é **maior** ou **menor**
- Quando eu acerto, ele mostra quantas tentativas foram necessárias

## O que eu treinei

- `import random` e `random.randint()` para sortear números
- `while` para repetir até acertar
- `if` e `elif` para comparar o palpite
- Contador de tentativas com `+= 1`
- `input()` com `int()` e f-strings

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Baixe o arquivo `advinhaçãonumeros.py`
3. Abra o terminal na pasta do arquivo e digite:

```bash
python advinhaçãonumeros.py
```

## Exemplo

```
Digite um número inteiro? 50
O número é maior que esse.
Digite um número inteiro? 75
O número é menor que esse.
Digite um número inteiro? 63
Parabens, vc acertou! E com 3 tentativas.
```

## O que aprendi com os erros 🐛

No começo, meu programa quebrava porque eu usava a variável `palpite` no `while` antes de criá-la. Resolvi começando ela com um valor inicial (`palpite = 0`).

Depois, percebi que tinha um `input()` sobrando fora do loop, e por isso o primeiro palpite não era avaliado nem contado. Aprendi que a leitura do palpite deve ficar **dentro** do `while`.

## O que vem depois

- [ ] Não quebrar se eu digitar uma letra (`try/except`)
- [ ] Limitar o número de tentativas
- [ ] Deixar o jogador escolher o intervalo dos números
- [ ] Perguntar se quer jogar de novo

---

Feito por **Hygino**, aprendendo um projeto de cada vez 🚀
