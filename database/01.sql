CREATE TABLE IF NOT EXISTS analises (
 chave text PRIMARY KEY, resultado jsonb NOT NULL,
 criado_em timestamptz NOT NULL DEFAULT now()
);
