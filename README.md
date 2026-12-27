# Radar de Vagas

**Quais vagas vale a pena ler primeiro?** Compare requisitos com seu perfil, identifique lacunas e acompanhe oportunidades. A cobertura mede requisitos encontrados.

## Painel interativo · demonstração atual

[Baixar o painel para abrir no navegador](dashboard/index.html) · [Vídeo de 36 segundos](dashboard/Demo.mp4) · [Instalação e n8n](dashboard/README.md) · [Prompt para Google AI Studio](dashboard/AI-Studio.md)

![Visão geral de Radar](dashboard/Painel.jpg)

O painel inclui uma demonstração offline e uma conexão opcional de leitura. No GitHub, use **Download raw file** para salvar o HTML. Comece por esta versão, com 28 vagas fictícias. A demonstração original aparece ao final para reproduzir o cálculo em Node.js.

[Fluxo avançado](workflows/Radar-2.json) · [Instalação](docs/Implantacao.md)

A demonstração funciona sem conta ou infraestrutura. A versão avançada é um protótipo para implantação local. A execução integrada com Docker, PostgreSQL, Ollama e Telegram ainda precisa ser validada. O vídeo e as capturas da seção de demonstração mostram a versão original.

## Como funciona a versão avançada

![Fluxo avançado importado no n8n, com credenciais pendentes](docs/Fluxo.png)

```mermaid
flowchart TD
 A[Gatilho manual ou horário] --> B[API Python]
 C[Perfil e vagas em JSON] --> B
 B --> D[Embeddings locais via Ollama]
 D --> E[Dois trechos por vaga]
 E --> F[Postgres seleciona uma vaga inédita]
 F --> G[Agente n8n com Qwen]
 H[Memória Postgres] <--> G
 I[Calculadora] --- G
 G --> J[Gravar análise]
 J --> K{Cobertura de 80% ou mais?}
 K -->|Sim| L[Aviso opcional no Telegram]
 K -->|Não| M[Fim]
```

A API calcula a cobertura por correspondência textual e recupera evidências por similaridade vetorial. A cada execução o agente analisa até uma vaga inédita. A análise gerada não altera a pontuação. [Prompt do agente](prompts/analista.txt)

Para testar sem Docker, use Python 3.10 ou superior na raiz com `python -m unittest discover -s tests`. Os testes usam vetores artificiais e verificam também a estrutura do JSON. A demonstração em Node.js tem testes próprios abaixo.

## Referência técnica da versão original

[Assistir à demonstração de 35 segundos](Radar.mp4) · [Workflow principal](Radar.json) · [Versão com IA](Radar-IA.json)

Quais anúncios vale a pena ler primeiro? O Radar ordena vagas pela parcela dos requisitos presentes em um perfil. A demonstração usa dados fictícios e funciona sem credenciais.

## Teste em um minuto

Abra **index.html** em um navegador. Clique em **Comparar**, adicione **Docker** e compare novamente. O HTML contém uma cópia dos scripts do workflow e roda localmente. Ele não depende de uma instância do n8n.

| Vaga | Perfil com n8n, SQL e APIs | Com Docker | Lacunas iniciais |
|---|---:|---:|---|
| Dev de automação | 75% | 100% | Docker |
| Dev de integrações | 67% | 67% | JavaScript |
| Analista de dados | 33% | 33% | Python e Power BI |

## Usar no n8n

1. Crie um workflow e importe **Radar.json** pelo menu do editor.
2. Execute manualmente e abra a saída de **Ordenar vagas**.
3. Em **Perfil e vagas**, substitua o array de competências e os anúncios. Cada anúncio precisa de um título e um array de requisitos em texto. Execute novamente.

O fluxo descarta registros idênticos por serialização JSON. A ordem dos campos e dos requisitos importa nessa etapa. A comparação de competências ignora maiúsculas e espaços nas extremidades. Cada requisito único e não vazio tem peso igual. O resultado é arredondado para o inteiro mais próximo. Sem requisitos válidos, a cobertura é nula e a vaga vai para o fim.

![Arquitetura](Arquitetura.png)

## Extensão opcional com IA

Importe **Radar-IA.json** separadamente. Com Ollama instalado e em execução na mesma máquina que o n8n, baixe o modelo com `ollama pull llama3.2`. Em contêineres, ajuste o endereço no último nó para o serviço Ollama acessível na rede privada. O endereço padrão aponta para a própria máquina do processo n8n.

O último nó envia uma requisição por vaga ao modelo para sugerir um exercício. Confira o campo `response`. A classificação permanece disponível no nó anterior. Revise as sugestões antes de usá-las. Esta integração requer validação com um servidor Ollama ativo.

## Testes locais

Com Node.js 22 ou 24, rode `node demo.cjs` e `node demo.cjs Docker`. O teste executa o código dos nós de Radar.json com uma implementação local de $input e verifica os percentuais dos exemplos originais. Execute apenas JSON de confiança, pois o script avalia JavaScript. Para alterar o cenário de teste, ajuste também as asserções. Alterações no JSON não atualizam o HTML automaticamente.

## Limites

A cobertura não estima a chance de contratação. O protótipo não busca vagas externas, interpreta currículos, reconhece sinônimos ou envia mensagens. Não publique dados pessoais em uma cópia do exemplo.

## Fluxo no editor

![Radar de vagas](Workflow.png)

## Ambiente leve para testes

O arquivo opcional requer Docker Compose 2.24.4 ou superior. Para abrir o editor local com PostgreSQL sem iniciar o Ollama, prepare o `.env` conforme o guia de instalação. Use um projeto por vez em máquinas com pouca memória.

```sh
docker compose -f docker-compose.yml -f compose.leve.yaml config --services
docker compose -f docker-compose.yml -f compose.leve.yaml up -d
```

Repita os dois parâmetros `-f` ao gerenciar esse ambiente. O modo leve não desliga contêineres já ativos e não substitui o modelo por uma API. Mantenha as automações que exigem IA local desativadas. O procedimento completo do guia continua disponível para quem usa o modelo local.
