# Radar de vagas

Automação com n8n e JavaScript, com uma extensão opcional de IA local via Ollama.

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
