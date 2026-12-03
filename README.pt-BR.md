[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# ai-prose-patterns-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)

`ai-prose-patterns-pt` é uma ferramenta de linha de comando gratuita e de código aberto que aponta seis construções estruturais comuns em texto gerado por máquina em português do Brasil: pergunta retórica respondida na hora, listagem negativa, gerúndio de análise no fim da frase, falsa amplitude, marca de franqueza autocertificada e fragmentação dramática. É um lint editorial para quem escreve e revisa texto, não um detector de autoria. Roda offline sobre um arquivo txt, md ou html.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Lint editorial em linha de comando para padrões de texto gerado por máquina em português do Brasil |
| Para quem é | Quem escreve e revisa texto em português do Brasil |
| Problema que resolve | Construções estruturais comuns em texto gerado por máquina que a checagem de clichês e vocabulário avulsos não pega |
| O que verifica | Pergunta retórica respondida na hora, listagem negativa, gerúndio de análise no fim da frase, falsa amplitude, franqueza autocertificada, fragmentação dramática |
| Entrada | Arquivo txt, md ou html, texto passado com `--texto` ou entrada padrão |
| Saída | Avisos no terminal por arquivo, código de saída 0 quando os arquivos são lidos e 2 quando um arquivo não pode ser lido |
| Requisitos | Python 3.9+, só biblioteca padrão |
| Onde roda | Offline |
| Idioma do relatório | Português do Brasil |
| Limitações | Expressões regulares com falsos positivos, não é detector de autoria e só serve para português do Brasil |
| Licença | MIT |
| Versão | 1.0.0 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO de Belo Horizonte que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | Cite this repository (`CITATION.cff`) |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [O que a ferramenta verifica](#o-que-a-ferramenta-verifica)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Uso](#uso)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## O que a ferramenta verifica

1. **Pergunta retórica respondida na hora.** Uma pergunta curta seguida de uma resposta curta.
2. **Listagem negativa.** Duas frases seguidas que abrem com "Não é".
3. **Gerúndio de análise no fim da frase.** Frase que termina em gerúndio como "reforçando a importância".
4. **Falsa amplitude.** Estruturas como "de pequenas lojas a grandes redes".
5. **Franqueza autocertificada.** Expressões como "a verdade é que" e "sendo honesto".
6. **Fragmentação dramática.** Três ou mais frases muito curtas em sequência.

O repositório cobre construção de estrutura. Não procura clichê isolado nem vocabulário, que outras ferramentas tratam melhor.

## Requisitos

Python 3.9 ou superior. Só biblioteca padrão.

## Instalação

```bash
git clone https://github.com/LucasFerrazSEO/ai-prose-patterns-pt.git
cd ai-prose-patterns-pt
```

## Uso

```bash
python ai_prose_patterns_pt.py examples/texto-exemplo.md examples/texto-limpo.md
python ai_prose_patterns_pt.py --texto "Trecho a conferir."
cat texto.md | python ai_prose_patterns_pt.py
```

O código de saída é 0 quando os arquivos são lidos, mesmo com avisos, e 2 quando um arquivo não pode ser lido. Os arquivos de `examples/` são inventados para a demonstração.

## Perguntas frequentes

**A ferramenta diz se uma IA escreveu o texto?**
Não. Pessoas também escrevem essas construções, e texto de IA muitas vezes não as tem. Cada aviso pede uma decisão humana, nada além disso.

**É gratuita mesmo?**
Sim. É código aberto sob a licença MIT.

**Ela reescreve o texto?**
Não. Só aponta o trecho.

## Limitações

Os padrões são expressões regulares e geram falso positivo, por exemplo uma pergunta legítima seguida de resposta curta. Foram escritos para o português do Brasil e não servem para outros idiomas. Relatório limpo não prova que o texto é bom.

## Saiba mais

Estas páginas explicam o assunto com mais profundidade.

- [Política editorial e método de medição](https://lucasferraz.com/politica-editorial/) (página no lucasferraz.com): quem escreve e revisa o site do autor, como a IA entra no processo, o que vale como fonte e como corrigir um erro.
- [Chunking de conteúdo para IA sem fatiar o texto](https://lucasferraz.com/blog/passagem-citavel-e-chunking/) (artigo no lucasferraz.com): por que a passagem que se sustenta sozinha importa mais do que fatiar o texto em pedaços para a IA.

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [citability-lint](https://github.com/LucasFerrazSEO/citability-lint): CLI que aponta o que impede um trecho de ser citado pela busca com IA.
- [chunk-boundary-lint](https://github.com/LucasFerrazSEO/chunk-boundary-lint): CLI que confere se o primeiro parágrafo de cada seção se sustenta sozinho quando uma IA o extrai.
- [heading-structure-lint](https://github.com/LucasFerrazSEO/heading-structure-lint): CLI que confere a hierarquia de headings: H1 único, sem nível pulado, sem heading vazio.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI de densidade de palavra-chave e n-gramas mais frequentes, ajustada para o português do Brasil.
- [llm-api-python](https://github.com/LucasFerrazSEO/llm-api-python): Scripts Python prontos para enviar um prompt a 13 APIs de IA e receber a resposta.

## Como contribuir

Relatos de erro e sugestões são bem-vindos pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/ai-prose-patterns-pt/issues).

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

MIT. Veja [LICENSE](LICENSE).
