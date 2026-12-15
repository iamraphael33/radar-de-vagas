# Como apresentar o projeto

**Em 30 segundos** — O Radar ajuda a decidir quais vagas ler primeiro. O fluxo calcula a parcela dos requisitos que consta no perfil. Na versão avançada, seleciona duas experiências relacionadas e pede ao modelo uma justificativa e um exercício de estudo. A pessoa decide se quer se candidatar.

**Demonstração** — Abra a página local e compare as vagas. Acrescente Docker. Mostre por que a cobertura da primeira vaga passou de 75% para 100%. Depois abra o workflow avançado e explique o que ainda depende da infraestrutura.

## Perguntas técnicas

**Por que separar a pontuação do agente?** A fórmula permite repetir o cálculo e reproduzir uma divergência. Todas as competências têm peso igual, o que limita o resultado quando há requisitos obrigatórios.

**Onde entra o RAG?** O Ollama gera vetores dos trechos e da vaga. O Python ordena os trechos pela similaridade do cosseno e envia os dois primeiros ao agente. A busca exata basta para um perfil pequeno. Para muitos documentos eu mediria latência e precisão antes de adotar um índice vetorial.

**Como você evita duplicatas?** Uma chave SHA-256 inclui perfil e vaga. O Postgres filtra registros processados e a chave primária impede a segunda gravação. Alterar o perfil permite reanálise. Reordenar listas pode gerar uma chave nova.

**Por que um agente?** Ele pode escolher usar uma calculadora ao planejar um exercício. Para resumos simples eu compararia custo e qualidade com uma chamada direta ao modelo. A calculadora é a única ferramenta exposta ao agente.

**Que teste ainda falta?** Rodar o Compose, verificar se a busca recupera experiências relevantes em exemplos rotulados, medir afirmações sem evidência e simular falhas de rede. Os testes com vetores artificiais validam a ordenação, sem medir a qualidade do modelo.
