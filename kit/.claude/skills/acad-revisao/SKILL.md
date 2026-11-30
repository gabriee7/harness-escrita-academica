---
name: acad-revisao
description: Revisão do trabalho acadêmico inteiro como faria uma banca rígida e um revisor de texto ao mesmo tempo (evidência de cada afirmação, alcance das conclusões, coerência com a fase anterior, terminologia, tempo verbal, duplicação, clareza, figuras e tabelas, ABNT e acabamento). Produz relatório com gravidade e perguntas; não corrige conteúdo sem aprovação. Use quando o usuário pedir revisão, antes de enviar ao orientador e antes da entrega à banca.
---

# Revisão como banca

A revisão aponta; o usuário decide. Forma e diagramação podem ser propostas em lote; conteúdo (número, afirmação, conclusão, mudança de plano) só com evidência citada, e mesmo assim como proposta.

## Modo somente leitura

Quando o usuário pedir só análise: não criar, alterar nem apagar arquivos, não commitar. Para compilar, usar uma cópia fora do repositório (o loop de diagramação já faz isso).

## O que examinar

Para cada achado: página, arquivo, linha, problema e evidência.

1. **Evidência** (CON-01): todo número confere com a fonte de dados; números repetidos entre capítulos são iguais. Toda pasta ou arquivo de evidência citado existe e contém o que o texto diz.
2. **Alcance** (CON-02, CON-03): nada afirma mais do que os resultados sustentam; limitações e ameaças à validade cobrem desvios e decisões tomadas depois de ver os dados.
3. **Contradições** (CON-09): o que foi ou não foi feito, avaliado ou publicado dito de jeitos incompatíveis.
4. **Fase anterior** (CON-05): objetivos, questões, etapas e métricas comparados com a versão aprovada antes (projeto, qualificação, TCC 1), pelo histórico. Mudança sem declaração é achado grave.
5. **Organização** (CON-04, CON-07, CON-08): resultado só no capítulo de resultados; interpretação na discussão; introdução com a lacuna e a pergunta uma vez; subseção de resultado aberta pelo resultado; proporção das seções.
6. **Terminologia** (ESC-09) e **notação** (ESC-07): um nome por conceito; um símbolo por grandeza; equação seguida da leitura em linguagem natural; universo definido antes da métrica (CON-06).
7. **Tempo verbal** (ESC-10): metodologia e resultados no passado; resumo e abstract com os resultados finais e correspondentes entre si.
8. **Duplicação** (ESC-08): `python -X utf8 harness/duplicatas.py`. Tabelas e frases de "Fonte" repetidas não contam; repetições intencionais ficam.
9. **Clareza** (ESC-06): trecho que exige releitura, termo usado antes de definido, lista numerada dentro de parágrafo, conceito abstrato sem exemplo, parágrafo que mistura assuntos.
10. **Marcas de texto gerado** (ESC-04, ESC-05).
11. **Figuras e tabelas** (FIG-01 a FIG-05): citadas antes, com introdução e interpretação; legenda acima, fonte abaixo; vistas renderizadas, sem corte, sobreposição ou letra ilegível.
12. **ABNT e acabamento** (ABN-03, ABN-06, ABN-07, ESC-11): `\ref` e `~`; siglas no primeiro uso e na lista; toda referência citada e vice-versa; identificação idêntica na capa, folha de rosto, aprovação e metadados.
13. **Diagramação**: o relatório do loop (`acad-diagramacao`).
14. **Diretriz de relato e estatística** (CON-10): conferir a diretriz da área, se houver (CONSORT, STROBE, PRISMA, COREQ, SRQR, ARRIVE, CARE); em resultados estatísticos, teste usado, estatística, p exato, intervalo de confiança e tamanho de efeito.
15. **Citação direta e originalidade** (ESC-13, CON-11): toda citação direta com aspas ou bloco e página; paráfrase referenciada; nenhum trecho alheio sem fonte; reaproveitamento de trabalho anterior declarado.
16. **Ética** (EVI-13): parecer ou cadastro informado quando exigido; dados de participantes anonimizados; imagens e obras com autorização ou licença.
17. **Estrutura da área** (ABN-11): a estrutura textual corresponde ao tipo de trabalho e ao regulamento do curso.

Os itens que não se aplicam à área (por exemplo, estatística num ensaio teórico) são registrados como "não se aplica", sem achado.

## Escala de gravidade

| Nível | Significado |
|---|---|
| Grave | Compromete a validade ou contradiz a evidência; a banca apontaria |
| Médio | Exige esforço desnecessário do leitor ou fere uma regra |
| Leve | Ritmo, consistência, acabamento |

## Relatório

1. Tabela: gravidade, página, problema, proposta (DE/PARA quando for texto) ou pergunta.
2. Perguntas ao usuário, numeradas.
3. Resultado do loop de diagramação: páginas, falhas, alertas.
4. Caminho do PDF analisado.

Depois da aprovação, aplicar em blocos, rodando o loop a cada bloco e propondo um commit por assunto.
