# Conhecimento base: Segurança da Informação

Este arquivo fornece ao agente os conceitos fundamentais que ele deve usar
como referência ao aplicar a skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade**: uma fraqueza em um sistema, processo ou pessoa que
  pode ser explorada (ex.: código que concatena entrada do usuário numa
  query SQL).
- **Ameaça**: um agente ou evento com potencial de explorar uma
  vulnerabilidade (ex.: um atacante automatizando tentativas de injeção, ou
  um script malicioso).
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar uma
  vulnerabilidade e o impacto resultante. Risco é o que se prioriza e
  mitiga — vulnerabilidade sozinha não é, por si, uma medida de urgência.

Fórmula conceitual usada nesta skill:

```
Risco ≈ Impacto × Probabilidade
```

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

- **Confidencialidade**: garantir que informação só seja acessada por quem
  tem permissão. Violada, por exemplo, por um SQL Injection que vaza dados
  de outros usuários.
- **Integridade**: garantir que dados e sistemas não sejam alterados de
  forma não autorizada. Violada, por exemplo, por uma injeção que permite
  `UPDATE`/`DELETE` arbitrários.
- **Disponibilidade**: garantir que o sistema continue acessível para quem
  tem direito de uso. Violada, por exemplo, por um ataque de negação de
  serviço (DoS) ou por uma query maliciosa que trava o banco de dados.

Toda vulnerabilidade analisada por esta skill deve ser associada a pelo
menos um desses três pilares.

## Boas práticas de referência (para orientar correções)

- **Nunca confiar em entrada do usuário**: validar, sanitizar e, quando
  aplicável, usar allowlists em vez de blocklists.
- **Consultas parametrizadas** (prepared statements) em vez de concatenação
  de string para qualquer interação com banco de dados.
- **Princípio do menor privilégio**: contas de serviço e usuários devem ter
  apenas as permissões estritamente necessárias.
- **Defesa em profundidade**: nenhuma mitigação isolada é suficiente;
  combinar validação de entrada, autenticação forte (MFA), monitoramento e
  segmentação de rede.
- **Gestão de segredos**: nunca hardcodar senhas, chaves de API ou tokens no
  código-fonte; usar cofres de segredos ou variáveis de ambiente.
- **Atualização e patch management**: manter dependências e sistemas
  operacionais atualizados contra vulnerabilidades conhecidas (CVEs).

## Referência cruzada com MITRE ATT&CK

Esta skill deve citar técnicas do MITRE ATT&CK (https://attack.mitre.org)
quando aplicável, por exemplo:

- **T1190 — Exploit Public-Facing Application**: exploração de uma aplicação
  exposta (como um formulário de login vulnerável a SQLi).
- **T1552 — Unsecured Credentials**: segredos hardcoded ou mal protegidos no
  código.
- **T1110 — Brute Force**: tentativas automatizadas de adivinhar credenciais.

O objetivo de citar o MITRE ATT&CK não é apenas "parecer técnico", mas dar
ao usuário o vocabulário padrão usado por times de segurança reais ao
classificar e comunicar incidentes.
