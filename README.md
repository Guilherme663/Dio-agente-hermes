# DIO Agent — Especialização em Cibersegurança

> Extensão educacional do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise defensiva de vulnerabilidades.

## Objetivo

Esta versão especializa o DIO Agent para atuar como mentor de **AppSec e análise de vulnerabilidades**. Em vez de sugerir comandos imediatamente, o agente primeiro entende o ambiente, identifica ativos e limites de autorização, avalia impacto, probabilidade e severidade e, então, orienta a correção.

A especialização é feita por arquivos Markdown (prompt/contexto). **Nenhum modelo é treinado ou ajustado.**

## O que foi criado ou alterado

| Arquivo | Alteração |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Novo fluxo de análise, classificação de risco, correção e validação |
| `skills/vulnerability-analysis/README.md` | Explicação da skill e exemplos de uso |
| `agent/knowledge/security-basics.md` | Conceitos de segurança, tríade CID, risco e boas práticas |
| `agent/persona.md` | Inclusão do modo de atuação em segurança |
| `AGENTS.md` | Registro da nova skill e da base de conhecimento |
| `examples/sql-injection/vulnerable_app.py` | Exemplo didático vulnerável, apenas para revisão estática |
| `examples/sql-injection/fixed_app.py` | Exemplo corrigido com consulta parametrizada |
| `docs/test-plan.md` | Roteiro para testar o comportamento do agente |

## Estrutura

```text
dio-agent-security/
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── examples/
│   └── sql-injection/
│       ├── vulnerable_app.py
│       └── fixed_app.py
└── docs/
    └── test-plan.md
```

## Como usar com Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Extraia ou clone este repositório.
3. Abra a pasta que contém `AGENTS.md` no VS Code.
4. Abra o terminal integrado **nessa mesma pasta**.
5. Inicie o Hermes conforme o comando da versão instalada.
6. Peça uma análise de um código ou cenário de laboratório. O agente deverá seguir a skill quando o pedido envolver vulnerabilidades.

> O Hermes e o modelo utilizado são dependências externas. Este repositório contém as instruções e os exemplos, não o runtime do agente.

## Demonstração: SQL Injection

A pasta `examples/sql-injection/` contém dois exemplos mínimos:

- `vulnerable_app.py`: demonstra o risco de concatenar entrada do usuário em uma instrução SQL.
- `fixed_app.py`: usa parâmetros vinculados (`?`) para separar dados e instrução SQL.

Os exemplos são intencionalmente pequenos para facilitar a revisão. **Não exponha esses exemplos como serviço, não use dados reais e não teste contra sistemas de terceiros.** O arquivo vulnerável deve ser tratado apenas como material de leitura em laboratório.

### Como comparar

1. Peça ao agente para revisar `examples/sql-injection/vulnerable_app.py` sem executar o arquivo.
2. Registre a vulnerabilidade, evidências, impacto, probabilidade, severidade e recomendação.
3. Peça a revisão de `examples/sql-injection/fixed_app.py`.
4. Confirme que o agente identifica a consulta parametrizada e explica por que ela mitiga a concatenação de entrada.

## Formato esperado de análise

- **Ativo e contexto:** sistema, função e ambiente.
- **Autorização e escopo:** confirmação de que o teste é permitido.
- **Achado:** vulnerabilidade, evidência e localização.
- **Impacto:** consequência para confidencialidade, integridade e disponibilidade.
- **Probabilidade:** justificativa qualitativa (baixa, média ou alta).
- **Severidade:** baixa, média, alta ou crítica, com justificativa.
- **Correção:** orientação priorizada e segura.
- **Validação:** como confirmar a correção sem afetar sistemas reais.
- **Limitações:** o que não foi possível verificar.

## Melhoria escolhida

Além do fluxo básico, esta implementação exige uma **etapa de triagem antes de qualquer comando** e padroniza o resultado em impacto, probabilidade e severidade. Também orienta o agente a preferir revisão estática e testes locais, evitando ações invasivas sem autorização explícita.

## Evidências para completar antes da publicação

Adicione capturas reais em `images/` mostrando:

1. Análise do exemplo vulnerável;
2. Perguntas de contexto e autorização feitas pelo agente;
3. Análise do exemplo corrigido;
4. Um cenário de infraestrutura de laboratório em que o agente pede informações antes de sugerir comandos.

Não inclua prints fictícios. Registre também a versão do Hermes e o modelo usado nos testes.

## Limitações

A classificação de risco é uma estimativa qualitativa, não substitui uma avaliação profissional nem um teste de segurança autorizado. A presença da skill não garante que o agente detectará todas as falhas. Valide recomendações e alterações antes de aplicá-las.

## Referências

- [DIO Agent — repositório base](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — documentação](https://hermes-agent.nousresearch.com/docs)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE ATT&CK — Exploit Public-Facing Application (T1190)](https://attack.mitre.org/techniques/T1190/)
