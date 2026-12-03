[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# ai-prose-patterns-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)

`ai-prose-patterns-pt` es una herramienta de línea de comandos gratuita y de código abierto que señala seis construcciones estructurales comunes en la prosa en portugués de Brasil generada por máquina: una pregunta retórica respondida de inmediato, una lista negativa, un gerundio de análisis al final de la frase, un falso rango, un marcador de franqueza autocertificada y la fragmentación dramática. Es un lint editorial para quienes escriben y revisan textos, no un detector de autoría. Se ejecuta sin conexión sobre un archivo txt, md o html, y el informe se imprime en portugués de Brasil.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, bajo la licencia MIT. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

## De un vistazo

| | |
|---|---|
| Qué es | Lint editorial en línea de comandos para patrones de prosa generada por máquina en portugués de Brasil |
| Para quién es | Quienes escriben y revisan textos en portugués de Brasil |
| Problema que resuelve | Construcciones estructurales comunes en la prosa generada por máquina que la revisión de clichés y vocabulario sueltos no detecta |
| Qué verifica | Pregunta retórica respondida de inmediato, lista negativa, gerundio de análisis al final de la frase, falso rango, franqueza autocertificada, fragmentación dramática |
| Entrada | Archivo txt, md o html, texto pasado con `--texto` o entrada estándar |
| Salida | Avisos en la terminal por archivo, código de salida 0 cuando se leen los archivos y 2 cuando un archivo no se puede leer |
| Requisitos | Python 3.9+, solo biblioteca estándar |
| Dónde se ejecuta | Sin conexión |
| Idioma del informe | Portugués de Brasil |
| Limitaciones | Expresiones regulares con falsos positivos, no es un detector de autoría y solo sirve para portugués de Brasil |
| Licencia | MIT |
| Versión | 1.0.0 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | Cite this repository (`CITATION.cff`) |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Qué verifica](#qué-verifica)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Qué verifica

1. **Pregunta retórica respondida de inmediato.** Una pregunta corta seguida de una frase de respuesta corta.
2. **Lista negativa.** Dos frases consecutivas que empiezan ambas con "Não é".
3. **Gerundio de análisis al final.** Una frase que termina con un gerundio como "reforçando a importância".
4. **Falso rango.** Recorridos al estilo de "de pequenas lojas a grandes redes".
5. **Franqueza autocertificada.** Expresiones como "a verdade é que" y "sendo honesto".
6. **Fragmentación dramática.** Tres o más frases muy cortas seguidas.

Este repositorio cubre construcciones de estructura. No busca clichés ni vocabulario sueltos, algo que otras herramientas hacen mejor.

## Requisitos

Python 3.9 o superior. Solo biblioteca estándar.

## Instalación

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

Salida real sobre los archivos de `examples/` (ambos inventados para la demostración):

```
AVISO examples/texto-exemplo.md: pergunta retórica respondida na hora x1 (ex.: 'Qual é o segredo? Planejamento.')
AVISO examples/texto-exemplo.md: listagem negativa x1 (ex.: 'Não é um problema de ferramenta. Não é um problema de equipe.')
AVISO examples/texto-exemplo.md: fragmentação dramática x1 (ex.: 'Foi rápido. Foi simples. Foi barato.')
OK examples/texto-limpo.md: nenhuma das 6 construções encontrada
```

El código de salida es 0 cuando los archivos se leen, incluso con advertencias, y 2 cuando un archivo no se puede leer.

## Preguntas frecuentes

**¿Me dice si una IA escribió el texto?**
No. Las personas también escriben estas construcciones, y el texto de IA a menudo no las tiene. Cada advertencia pide una decisión humana, nada más.

**¿Es realmente gratuito?**
Sí. Es de código abierto con licencia MIT.

**¿Reescribe el texto?**
No. Solo señala el fragmento.

## Limitaciones

Los patrones son expresiones regulares y producen falsos positivos, por ejemplo una pregunta legítima seguida de una respuesta corta. Se escribieron para el portugués de Brasil y no funcionan en otros idiomas. Un informe limpio no prueba que el texto sea bueno.

## Más información

Estas páginas explican el tema con más detalle. Están escritas en portugués de Brasil.

- [Política editorial e método de medição](https://lucasferraz.com/politica-editorial/) (página en lucasferraz.com): quién escribe y revisa el sitio del autor, cómo entra la IA en el proceso, qué vale como fuente y cómo se corrige un error.
- [Chunking de conteúdo para IA sem fatiar o texto](https://lucasferraz.com/blog/passagem-citavel-e-chunking/) (artículo en lucasferraz.com): por qué un fragmento que se sostiene por sí solo importa más que trocear el texto para la IA.

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [citability-lint](https://github.com/LucasFerrazSEO/citability-lint): CLI que señala lo que impide que un fragmento sea citado por la búsqueda con IA.
- [chunk-boundary-lint](https://github.com/LucasFerrazSEO/chunk-boundary-lint): CLI que comprueba si el primer párrafo de cada sección se sostiene solo cuando una IA lo extrae.
- [heading-structure-lint](https://github.com/LucasFerrazSEO/heading-structure-lint): CLI que revisa la jerarquía de encabezados: H1 único, sin niveles saltados, sin encabezados vacíos.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI de densidad de palabras clave y n-gramas más frecuentes, ajustada al portugués de Brasil.
- [llm-api-python](https://github.com/LucasFerrazSEO/llm-api-python): Scripts de Python listos para enviar un prompt a 13 API de IA y recibir la respuesta.

## Cómo contribuir

Los reportes de errores y las sugerencias son bienvenidos a través de [GitHub Issues](https://github.com/LucasFerrazSEO/ai-prose-patterns-pt/issues).

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

MIT. Consulta [LICENSE](LICENSE).
