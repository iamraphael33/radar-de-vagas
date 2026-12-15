# Implantação local

Use uma máquina com Docker Compose e recursos para executar o modelo escolhido. O primeiro download exige internet. O serviço só funciona enquanto a máquina e os contêineres estiverem ligados. Não há hospedagem incluída.

1. Na raiz, copie `.env.example` para `.env`. Preencha as duas primeiras variáveis com valores aleatórios distintos e longos, gerados por um gerenciador de senhas. Guarde a chave de criptografia para restaurar as credenciais. Deixe VAGAS_URL vazio no primeiro teste.
2. Crie a pasta `privado`. Por padrão, a fonte usa [um perfil fictício](../api/perfil.json) e [vagas de exemplo](../api/exemplo.json). Para mudar o perfil, salve uma cópia editada em `privado/perfil.json`. Cada trecho deve registrar uma experiência verificável. Use apenas dados que você pode processar localmente.
3. Na raiz do projeto, execute:

```sh
docker compose config --quiet
docker compose up -d
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama pull qwen2.5:7b
docker compose exec fonte python -c "from urllib.request import urlopen; print(urlopen('http://localhost:8000/vagas', timeout=240).read().decode())"
```

4. Abra http://localhost:5678 e configure a conta local. Importe `workflows/Radar-2.json`. Em **Modelo local** crie uma credencial Ollama com URL `http://ollama:11434`. Se trocar o modelo, baixe-o no Ollama e escolha um modelo compatível com ferramentas.
5. Nos dois nós Postgres e na memória selecione a mesma credencial. Use host `postgres`, porta 5432, usuário e banco `radar`, senha do arquivo local e SSL desativado apenas na rede interna isolada. A tabela de análises é criada na primeira inicialização do volume. Se o volume já existir, execute `docker compose exec -T postgres psql -U radar -d radar < database/01.sql`. O nó de memória cria sua tabela de conversa.
6. Execute manualmente. Confira o resultado com `docker compose exec postgres psql -U radar -d radar -c "SELECT resultado FROM analises ORDER BY criado_em DESC LIMIT 5"`. Com a amostra intacta, espere 75% na primeira execução, 33% na segunda e nenhuma linha nova na terceira. Esses valores vêm da regra de cobertura. A qualidade do texto do agente requer revisão humana.
7. Para receber avisos, configure o bot e o destino no nó Telegram antes de habilitá-lo. O exemplo não alcança 80%. Para testar o filtro, acrescente Docker às competências do perfil local. Confira o destino antes de ativar. A mensagem contém apenas o percentual.
8. Para uso recorrente, publique o workflow na instância local. O gatilho roda a cada hora. Para interromper, despublique ou execute `docker compose stop`.

## Fonte real e limites

VAGAS_URL deve apontar para uma API HTTPS confiável que devolva diretamente uma lista JSON no formato de exemplo. O adaptador não interpreta anúncios em texto livre nem lê PDFs. Use um serviço que entregue dados já estruturados. Após alterar o ambiente, execute `docker compose up -d`. A fonte considera os primeiros 20 registros e ignora vagas sem requisitos válidos. IDs devem ser estáveis e únicos. Use uma instância por perfil, pois a memória é agrupada pelo ID da vaga.

## Operação

- Em caso de falha na recuperação, o n8n tenta novamente após cinco segundos. Consulte **Executions** e `docker compose logs --tail 50 fonte ollama`. Erro 502 pode indicar formato inválido, modelo ausente ou serviço indisponível.
- Falhas antes de salvar permitem nova tentativa na próxima execução. Se o Telegram falhar após salvar, o aviso precisa ser reenviado manualmente. Evite execuções simultâneas. A chave primária evita linhas duplicadas, mas duas chamadas ao modelo podem acontecer.
- As análises e a memória persistem no PostgreSQL. O n8n salva sua configuração em volume próprio. Os dados podem conter trechos do currículo. Revise a retenção e os acessos. O Compose é para uso local, sem exposição pública. Para produção, fixe versões validadas, separe privilégios, configure backups, proteção de rede e monitoramento.
