# Imagens das aulas

Imagens dos materiais de aula publicados no Aulab. Cada pasta da raiz é um curso.

## Como usar no Aulab

O Aulab mostra imagem colocada por link, em markdown. Imagem embutida no texto, HTML e SVG não aparecem.

```markdown
![Descrição da imagem](https://raw.githubusercontent.com/Pansiere/aulas-imagens/main/senai-informatica-avancada/boas-vindas/word.webp)
```

## O estilo

As imagens são páginas HTML renderizadas com Playwright: fundo cinza-claro, cartões brancos com sombra suave e cantos arredondados, fonte Inter, um rótulo em negrito embaixo de cada exemplo e, quando ajuda, uma linha curta em cinza. Os exemplos imitam trabalhos reais, com empresas, telefones e e-mails inventados. As imagens têm 1600 px de largura e vão em WebP, com uma cópia em PNG ao lado de cada uma. O Aulab usa o WebP; os Google Docs e Forms do Classroom usam o PNG.

## Como gerar de novo

O script de cada conjunto fica em `fonte/`, na mesma estrutura de pastas das imagens. O estilo comum (cores, cartões, celular e a renderização) está em `fonte/estilo.py`.

```bash
pip install playwright pillow
python3 fonte/senai-informatica-avancada/golpes-senhas-2fa/gerar.py           # todas do conjunto
python3 fonte/senai-informatica-avancada/golpes-senhas-2fa/gerar.py senhas    # só uma
```

| Conjunto | Artigo no Aulab |
|---|---|
| `senai-informatica-avancada/boas-vindas` | O que você vai aprender a fazer |
| `senai-informatica-avancada/golpes-senhas-2fa` | Golpes, senhas e verificação em duas etapas |
| `senai-informatica-avancada/golpe-ou-nao` | Exercício "Golpe ou não?" (os sinais não vêm marcados: quem acha é a turma) |
| `senai-informatica-avancada/arquivos-pastas-nuvem` | Arquivos, pastas e a nuvem (aula teórica, mostrada no projetor) |
| `senai-informatica-avancada/oficio-no-word` | Prática "Ofício no Word": o modelo com as partes, os botões, os alinhamentos e salvar em PDF |
| `senai-informatica-avancada/formatacao-de-texto-e-paragrafo` | Formatação de texto e de parágrafo (os alinhamentos e o salvar em PDF vêm do conjunto oficio-no-word) |
| `senai-informatica-avancada/estilos-e-sumario` | Estilos de título e sumário, e o relatório da padaria (copiar e colar, estilos, Painel de Navegação, quebra de página, sumário) |
| `senai-informatica-avancada/cabecalho-e-rodape` | Cabeçalho, rodapé e número de página no relatório da padaria (inclui Primeira Página Diferente) |
| `senai-informatica-avancada/tabelas` | Tabelas no Word e a tabela de preços da padaria (linha, coluna e célula, inserir, Tab, pôr e tirar linhas e colunas, largura, estilos de tabela) |
| `senai-informatica-avancada/ia-relatorio` | Relatório com a ajuda da IA, numa janela de IA sem marca: as três regras, planejar no chat, pedir o arquivo do Word pronto, abrir no Modo de Exibição Protegido, conferir títulos, números e sumário, pedir ajustes com um arquivo novo e o relatório conferido |
| `senai-informatica-avancada/conhecendo-o-powerpoint` | Conhecendo o PowerPoint e o perfil profissional de exemplo (a tela, slide novo e layout, temas, texto curto, imagens e ícones) |
| `senai-informatica-avancada/transicoes-e-apresentacao` | Transições, animações, anotações, apresentar na tela inteira, Modo de Exibição do Apresentador, salvar em PDF e o perfil da prática com os efeitos |
| `senai-informatica-avancada/ia-apresentacao` | Apresentação com a ajuda da IA, numa janela de IA sem marca: planejar os slides no chat, pedir o arquivo do PowerPoint pronto, abrir no Modo de Exibição Protegido, conferir transição, informações e anotações, e a apresentação conferida |
| `senai-informatica-avancada/conhecendo-o-word` | Conhecendo o Word (ilustrações da tela do Word em português, não prints; desenhadas em SVG e renderizadas com `cairosvg`, sem navegador) |

O script grava PNG e WebP em `saida/`, ao lado dele. Copie os `.webp` e os `.png` para a pasta do curso.
