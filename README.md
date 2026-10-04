**English** · [Português (Brasil)](README.pt-BR.md)

# ai-prose-patterns-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)

`ai-prose-patterns-pt` is a free, open source command-line tool that flags six structural constructions common in machine-generated Brazilian Portuguese prose: a rhetorical question answered at once, a negative list, a trailing analysis gerund, a false range, a self-certified frankness marker and dramatic fragmentation. It is an editorial lint for people who write and revise text, not an authorship detector. It runs offline on a txt, md or html file, and the report is printed in Brazilian Portuguese.

## Contents

- [What it checks](#what-it-checks)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [FAQ](#faq)
- [Limitations](#limitations)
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

## Contributing

Bug reports and suggestions are welcome through [GitHub Issues](https://github.com/LucasFerrazSEO/ai-prose-patterns-pt/issues).

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com).

## License

MIT. See [LICENSE](LICENSE).
