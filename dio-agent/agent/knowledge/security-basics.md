# Fundamentos de segurança da informação

Conceitos básicos para ajudar o estudante a entender riscos e adotar práticas seguras no desenvolvimento de sistemas.

## Conceitos

### Vulnerabilidade

Uma fraqueza que pode ser explorada e comprometer um sistema. Por exemplo, uma aplicação que monta uma consulta SQL juntando diretamente o texto recebido do usuário.

### Ameaça

Algo ou alguém com potencial de causar danos ao explorar uma vulnerabilidade. Uma pessoa mal-intencionada tentando acessar dados sem permissão é um exemplo de ameaça.

### Risco

A possibilidade de uma ameaça explorar uma vulnerabilidade e causar consequências negativas. O risco aumenta quando uma falha pode ser explorada com facilidade e afetar dados ou serviços importantes.

### Tríade CIA

A tríade CIA reúne três objetivos fundamentais da segurança da informação:

| Princípio | Significado | Exemplo |
|-----------|-------------|---------|
| Confidencialidade | Proteger informações contra acesso indevido. | Restringir o acesso a senhas e dados pessoais. |
| Integridade | Proteger informações contra alterações indevidas. | Impedir que alguém sem autorização altere registros. |
| Disponibilidade | Manter sistemas e informações acessíveis quando necessários. | Evitar interrupções de um serviço importante. |

## Boas práticas

- **Validar entradas:** verificar se os dados recebidos têm o formato e os limites esperados antes de usá-los.
- **Usar consultas SQL parametrizadas:** separar os valores da consulta SQL, em vez de concatenar texto fornecido pelo usuário.
- **Aplicar o princípio do menor privilégio:** conceder a cada usuário e serviço somente as permissões necessárias para sua função.
- **Manter sistemas atualizados:** instalar atualizações de segurança para corrigir vulnerabilidades conhecidas.
- **Proteger credenciais:** não incluir senhas ou chaves secretas no código; armazená-las em mecanismos apropriados e restringir seu acesso.
- **Manter logs e monitoramento:** registrar eventos relevantes e acompanhar sinais de atividade inesperada, protegendo os próprios logs contra acesso indevido.
- **Testar somente com autorização:** realizar testes de segurança apenas em sistemas próprios ou em ambientes cujo escopo tenha sido autorizado.

Uma boa análise diferencia o que foi observado do que é apenas uma hipótese e prioriza medidas de correção e validação seguras.