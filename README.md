**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# ai-prose-patterns-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)

`ai-prose-patterns-pt` is a free, open source command-line tool that flags six structural constructions common in machine-generated Brazilian Portuguese prose: a rhetorical question answered at once, a negative list, a trailing analysis gerund, a false range, a self-certified frankness marker and dramatic fragmentation. It is an editorial lint for people who write and revise text, not an authorship detector. It runs offline on a txt, md or html file, and the report is printed in Brazilian Portuguese.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Command-line editorial lint for machine-generated prose patterns in Brazilian Portuguese |
| Who it is for | People who write and revise text in Brazilian Portuguese |
| Problem it solves | Structural constructions common in machine-generated prose that individual cliché and vocabulary checks do not catch |
| What it checks | Rhetorical question answered at once, negative list, trailing analysis gerund, false range, self-certified frankness, dramatic fragmentation |
| Input | txt, md or html file, text passed with `--texto`, or standard input |
| Output | Terminal warnings per file, exit code 0 when files are read and 2 when a file cannot be read |
| Requirements | Python 3.9+, standard library only |
| Runs on | Offline |
| Report language | Brazilian Portuguese |
| Limitations | Regular expressions with false positives, not an authorship detector, and only for Brazilian Portuguese |
| License | MIT |
| Version | 1.0.0 |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | Cite this repository (`CITATION.cff`) |

## Contents

- [At a glance](#at-a-glance)
- [What it checks](#what-it-checks)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## What it checks

1. **Rhetorical question answered at once.** A short question followed by a short answer sentence.
2. **Negative list.** Two consecutive sentences that both open with "Não é".
3. **Trailing analysis gerund.** A sentence that ends with a gerund such as "reforçando a importância".
4. **False range.** Spans in the style of "de pequenas lojas a grandes redes".
5. **Self-certified frankness.** Phrases such as "a verdade é que" and "sendo honesto".
6. **Dramatic fragmentation.** Three or more very short sentences in a row.

This repository covers constructions of structure. It does not look for individual clichés or vocabulary, which other tools handle better.

## Requirements

Python 3.9 or newer. Standard library only.

## Installation

```bash
git clone https://github.com/LucasFerrazSEO/ai-prose-patterns-pt.git
cd ai-prose-patterns-pt
```

## Usage

```bash
python ai_prose_patterns_pt.py examples/texto-exemplo.md examples/texto-limpo.md
python ai_prose_patterns_pt.py --texto "Trecho a conferir."
cat texto.md | python ai_prose_patterns_pt.py
```

Real output on the files in `examples/` (both invented for the demo):

```
AVISO examples/texto-exemplo.md: pergunta retórica respondida na hora x1 (ex.: 'Qual é o segredo? Planejamento.')
AVISO examples/texto-exemplo.md: listagem negativa x1 (ex.: 'Não é um problema de ferramenta. Não é um problema de equipe.')
AVISO examples/texto-exemplo.md: fragmentação dramática x1 (ex.: 'Foi rápido. Foi simples. Foi barato.')
OK examples/texto-limpo.md: nenhuma das 6 construções encontrada
```

The exit code is 0 when the files are read, even with warnings, and 2 when a file cannot be read.

## FAQ

**Does it tell me whether an AI wrote the text?**
No. People write these constructions too, and AI text often lacks them. Each warning asks for a human decision, nothing more.

**Is it really free?**
Yes. It is open source under the MIT license.

**Does it rewrite the text?**
No. It only points at the passage.

## Limitations

The patterns are regular expressions and produce false positives, for example a legitimate question followed by a short answer. They were written for Brazilian Portuguese and do not work for other languages. A clean report does not prove that the text is good.

## Learn more

These pages explain the subject in more depth. They are written in Brazilian Portuguese.

- [Política editorial e método de medição](https://lucasferraz.com/politica-editorial/) (page on lucasferraz.com): who writes and reviews the author's site, how AI enters the process, what counts as a source and how errors are corrected.
- [Chunking de conteúdo para IA sem fatiar o texto](https://lucasferraz.com/blog/passagem-citavel-e-chunking/) (article on lucasferraz.com): why a passage that stands on its own matters more than slicing the text into chunks for AI.

## Related repositories

Other open source repositories by the same author:

- [citability-lint](https://github.com/LucasFerrazSEO/citability-lint): CLI that flags what keeps a passage from being cited by AI search.
- [chunk-boundary-lint](https://github.com/LucasFerrazSEO/chunk-boundary-lint): CLI that checks whether the first paragraph of each section stands on its own when an AI extracts it.
- [heading-structure-lint](https://github.com/LucasFerrazSEO/heading-structure-lint): CLI that checks heading hierarchy: single H1, no skipped levels, empty headings.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI for keyword density and top n-grams, tuned for Brazilian Portuguese.
- [llm-api-python](https://github.com/LucasFerrazSEO/llm-api-python): Ready-to-use Python scripts to send a prompt to 13 AI APIs and get the reply.

## Contributing

Bug reports and suggestions are welcome through [GitHub Issues](https://github.com/LucasFerrazSEO/ai-prose-patterns-pt/issues).

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

MIT. See [LICENSE](LICENSE).
