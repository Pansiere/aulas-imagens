# Imagens das aulas

Imagens dos materiais de aula publicados no Aulab. Cada pasta da raiz é um curso.

## Como usar no Aulab

O Aulab mostra imagem colocada por link, em markdown. Imagem embutida no texto, HTML e SVG não aparecem.

```markdown
![Descrição da imagem](https://raw.githubusercontent.com/Pansiere/aulas-imagens/main/senai-informatica-avancada/boas-vindas/word.webp)
```

## O estilo

As imagens são páginas HTML renderizadas com Playwright: fundo cinza-claro, cartões brancos com sombra suave e cantos arredondados, fonte Inter, um rótulo em negrito embaixo de cada exemplo e, quando ajuda, uma linha curta em cinza. Os exemplos imitam trabalhos reais, com empresas, telefones e e-mails inventados. As imagens têm 1600 px de largura e vão em WebP.

## Como gerar de novo

O script de cada conjunto fica em `fonte/`, na mesma estrutura de pastas das imagens.

```bash
pip install playwright pillow
python3 fonte/senai-informatica-avancada/boas-vindas/gerar.py          # todas
python3 fonte/senai-informatica-avancada/boas-vindas/gerar.py word     # só uma
```

O script grava PNG e WebP em `saida/`, ao lado dele. Copie os `.webp` para a pasta do curso.
