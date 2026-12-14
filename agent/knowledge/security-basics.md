# Fundamentos de Segurança da Informação

## Conceitos essenciais

- **Ativo:** dado, sistema, serviço ou recurso que possui valor e precisa ser protegido.
- **Ameaça:** evento ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser explorada.
- **Exploração:** ação que aproveita uma vulnerabilidade.
- **Risco:** combinação entre a possibilidade de um evento e as consequências que ele pode causar.
- **Mitigação:** medida que reduz a probabilidade ou o impacto de um risco.

Uma vulnerabilidade não significa automaticamente que houve comprometimento. É necessário considerar exposição, controles existentes, possibilidade de exploração e impacto.

## Tríade CID

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** informações e serviços ficam acessíveis quando necessários.

Ao avaliar um achado, explique qual ou quais dimensões da tríade podem ser afetadas.

## Avaliação qualitativa de risco

Use as seguintes escalas como apoio, sempre justificando:

### Probabilidade
- **Baixa:** exige condições incomuns, acesso restrito ou pré-requisitos difíceis.
- **Média:** exploração plausível, mas depende de condições específicas.
- **Alta:** exploração relativamente simples em condições comuns do cenário.

### Impacto
- **Baixo:** efeito limitado, com poucos ativos ou usuários afetados.
- **Médio:** impacto relevante, mas restrito ou recuperável.
- **Alto:** pode comprometer dados sensíveis, operações importantes ou muitos usuários.

### Severidade
Considere probabilidade, impacto, exposição, privilégios necessários e controles compensatórios. Não use uma fórmula numérica sem explicar seus limites. Classifique como baixa, média, alta ou crítica e justifique.

## Boas práticas

- Use consultas parametrizadas para interagir com bancos de dados.
- Valide entradas conforme o contexto; não confie apenas em filtros no cliente.
- Aplique privilégio mínimo a usuários, serviços e contas.
- Armazene segredos fora do código-fonte e nunca os publique.
- Mantenha dependências e sistemas atualizados.
- Use autenticação forte e autorização no servidor.
- Registre eventos relevantes sem gravar senhas, tokens ou dados sensíveis.
- Faça backups testados e mantenha plano de recuperação.
- Segmente redes e restrinja serviços expostos.
- Revise configurações e permissões periodicamente.
- Teste apenas em ambientes próprios ou com autorização explícita.

## SQL Injection

SQL Injection pode ocorrer quando dados fornecidos pelo usuário são incorporados à consulta SQL como parte da própria instrução. A principal defesa é utilizar consultas parametrizadas ou prepared statements, mantendo código SQL e valores separados.

Escapar caracteres manualmente ou aplicar filtros improvisados não substitui parametrização.

## MITRE ATT&CK

MITRE ATT&CK é uma base de conhecimento de táticas e técnicas observadas em atividades adversárias. Use-a para contextualizar comportamentos quando houver correspondência justificável. Não confunda uma técnica ATT&CK com uma categoria de vulnerabilidade ou com uma classificação de severidade.

Exemplo contextual: T1190 — Exploit Public-Facing Application — descreve a exploração de uma aplicação exposta publicamente. Só associe um caso a essa técnica quando o cenário realmente envolver esse comportamento.

## Referências úteis

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- MITRE ATT&CK: https://attack.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
