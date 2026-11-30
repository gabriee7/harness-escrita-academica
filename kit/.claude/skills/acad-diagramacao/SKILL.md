---
name: acad-diagramacao
description: Loop de verificação de diagramação do trabalho acadêmico. Compila em cópia limpa e procura erros, referências indefinidas, estouro de margem, texto sobreposto, nomes partidos entre linhas, espaços em branco e figuras longe da citação; depois corrige só o layout e repete. Use depois de qualquer edição em .tex, .bib ou imagem, e sempre antes de enviar um PDF ao autor.
---

# Loop de diagramação

## Rodar

```
python -X utf8 harness/verificar_diagramacao.py
python -X utf8 harness/verificar_diagramacao.py --copiar-pdf ../TRABALHO_<commit>.pdf
```

O script compila numa cópia limpa (`harness/saida/build/`), grava `harness/saida/relatorio.md` e `relatorio.json` e renderiza as páginas apontadas em `harness/saida/inspecionar/`. Sai com código 1 quando há falha.

## O que ele aponta

| Tipo | Verificação |
|---|---|
| Falha | erro do LaTeX; referência ou citação indefinida; `??` no PDF; Overfull acima do limiar; palavra fora da área de texto; palavras sobrepostas; elemento flutuante maior que a página |
| Alerta | Underfull com badness 10000; nome técnico partido entre linhas; página pouco ocupada sem início de seção na seguinte; figura ou tabela longe da citação ou não citada; mudança no número de páginas; páginas em formato especial (paisagem, giradas, de outro tamanho, pranchas, slides), que ficam fora da checagem de margem e sempre vão para inspeção visual (DIA-07) |

Número de página no rodapé não conta como texto fora da margem.

## Ciclo

1. Rodar o script.
2. Abrir cada imagem de `harness/saida/inspecionar/` com Read e confirmar se o problema é real. Alerta sem problema visível é registrado como falso positivo na resposta.
3. Corrigir só o layout, com as ações permitidas abaixo.
4. Rodar de novo. Repetir até zerar as falhas.
5. Relatar ao autor: páginas, falhas restantes, alertas aceitos e o que foi mudado.

## Ações permitidas sem perguntar

- Posição do flutuante: `[htbp]`, `[!htbp]`, mover o bloco `figure`/`table` para logo depois do parágrafo que o cita.
- `\Needspace{n\baselineskip}` antes de título ou bloco que não pode ficar sozinho.
- Largura de tabela: `tabularx` com colunas `Y` ou `P{}`, `\small` ou `\footnotesize` dentro da tabela, `\setlength{\tabcolsep}{}` local.
- Tabela longa: `longtable` com cabeçalho repetido e "continua na próxima página".
- Figura TikZ: `\resizebox{\textwidth}{!}{...}`, `text width` dos nós, reposicionar nós que se sobrepõem.
- Nome técnico partido: `\allowbreak` em ponto natural (depois de `/`, `.`, `_`, `-`) ou `\mbox{}` para impedir quebra no meio.

## Ações que exigem pergunta ao autor

- Qualquer mudança de palavras, inclusive encurtar frase para caber.
- Mudar a ordem de seções ou de parágrafos.
- Trocar o tipo de figura ou dividir uma tabela em duas.
- Reduzir o tamanho de captura de tela abaixo da largura útil; cortar captura nunca.

## Falsos positivos conhecidos

- Logotipo `\LaTeX` e acentos de fórmulas parecem sobreposição; caracteres isolados já são ignorados.
- Linhas de tabelas vizinhas podem parecer nome partido. Confira na imagem.
- Pontuação no fim da linha avança até 5 pt na margem por causa do `microtype`; a tolerância está no perfil.
- Em trabalhos com página paisagem, prancha ou slides, o alerta de formato especial é esperado: confira as páginas na imagem e registre como aceito.
- Na primeira compilação com o MiKTeX, uma janela pode pedir a instalação de um pacote e a compilação fica parada até o tempo-limite. Avise o usuário e sugira ligar a instalação automática de pacotes.

## Ajustes no perfil

Margens, tolerâncias, página onde começa o texto, limiar de Overfull e ocupação mínima ficam em `harness/perfil.json`. Mude só com o autor ciente.
