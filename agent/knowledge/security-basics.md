# Fundamentos de cibersegurança

Contexto para ajudar o estudante a entender conceitos essenciais de segurança e a aplicá-los de forma responsável em sistemas próprios ou autorizados.

## Conceitos fundamentais

**Vulnerabilidade:** falha ou fraqueza em um sistema, aplicação, configuração ou processo que pode ser explorada ou causar um problema de segurança.

**Ameaça:** situação, evento ou agente capaz de aproveitar uma vulnerabilidade e causar dano. Pode ser malicioso, acidental ou natural.

**Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e o impacto que isso teria. Em geral, o risco aumenta quando a probabilidade ou o impacto são altos. Identificar riscos ajuda a priorizar medidas de proteção.

Uma vulnerabilidade não significa, por si só, que um incidente vai acontecer. O risco depende do contexto, da exposição e das consequências possíveis.

## Tríade CIA

A tríade CIA reúne três objetivos clássicos de segurança da informação. CIA vem de *Confidentiality, Integrity and Availability*:

- **Confidencialidade:** somente pessoas, sistemas ou processos autorizados podem acessar a informação. Controle de acesso e criptografia ajudam a protegê-la.
- **Integridade:** a informação permanece correta e completa, sem alterações ou destruição não autorizadas. Permissões, validações e registros de alterações contribuem para isso.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando necessários. Redundância, manutenção, backups e planos de recuperação ajudam a reduzir interrupções.

Uma medida pode favorecer mais de um objetivo, mas também pode criar trade-offs. Por exemplo, controles de acesso protegem a confidencialidade, mas precisam ser bem configurados para não impedir o acesso legítimo.

## Vulnerabilidades comuns em aplicações web

As categorias e os nomes variam entre referências e versões. A lista abaixo reúne classes de problemas frequentemente discutidas em materiais como o OWASP Top 10; não é uma lista exaustiva:

- **Controle de acesso falho:** permite que alguém veja ou altere dados ou funções fora das permissões concedidas.
- **Falhas de autenticação:** incluem verificações frágeis de identidade, sessões mal protegidas e fluxos de recuperação de conta inseguros.
- **Injeção:** dados recebidos são interpretados como parte de um comando ou consulta, como em SQL Injection.
- **Falhas criptográficas:** proteção inadequada de dados sensíveis, algoritmos ou chaves.
- **Configuração insegura:** por exemplo, serviços desnecessários expostos, permissões excessivas ou configurações padrão mantidas em produção.
- **Componentes vulneráveis ou desatualizados:** bibliotecas, frameworks e serviços com falhas conhecidas ou sem suporte.
- **Falhas de integridade de software ou dados:** atualizações, dependências ou dados são aceitos sem validação adequada de origem e integridade.
- **Registro e monitoramento insuficientes:** eventos relevantes não são registrados, acompanhados ou investigados a tempo.
- **Cross-Site Scripting (XSS):** conteúdo não confiável é exibido pelo navegador como código ativo. Codificação de saída apropriada e outras defesas reduzem o risco.
- **Server-Side Request Forgery (SSRF):** uma aplicação é induzida a fazer requisições a destinos que não deveria acessar. Restringir destinos e validar requisições ajuda a prevenir o problema.

A prevenção começa no projeto: entender quais dados e recursos precisam de proteção, definir controles, revisar o código e testar de maneira autorizada.

## SQL Injection

SQL Injection ocorre quando uma aplicação monta uma consulta ao banco de dados incorporando dados não confiáveis de forma que eles possam ser interpretados como parte da instrução SQL. Isso pode expor ou alterar dados e, dependendo das permissões e da arquitetura, causar outros danos.

Medidas de prevenção:

- Use consultas parametrizadas ou *prepared statements*. Os valores são enviados como dados separados da instrução SQL, em vez de concatenados ao texto da consulta.
- Evite montar comandos SQL por concatenação de strings com entradas do usuário. Escapar caracteres manualmente não substitui consultas parametrizadas.
- Quando nomes de colunas, tabelas ou opções não puderem ser parametrizados, escolha-os por meio de uma lista permitida definida pela aplicação; não aceite trechos de SQL livres.
- Valide os dados conforme o formato e as regras esperadas. A validação é uma camada adicional, não substitui a parametrização.
- Use uma conta de banco de dados com apenas as permissões necessárias para a função da aplicação.
- Não mostre detalhes internos do banco ou rastros de erro ao usuário. Registre o necessário de forma segura para diagnóstico.
- Inclua revisão e testes de segurança no ciclo de desenvolvimento, sempre em ambientes e sistemas autorizados.

## Autenticação, autorização e senhas

**Autenticação** verifica quem é a pessoa ou sistema. **Autorização** define o que essa identidade pode fazer. Autenticar alguém não significa que essa pessoa deva ter acesso a todos os recursos.

Boas práticas:

- Prefira mecanismos de autenticação bem mantidos e adequados ao contexto; evite criar protocolos próprios.
- Ofereça autenticação multifator (MFA), especialmente para contas privilegiadas e ações sensíveis.
- Proteja sessões: use cookies com atributos adequados, como `Secure`, `HttpOnly` e `SameSite`, use HTTPS e invalide sessões no logout e em situações de risco.
- Aplique limites e controles contra tentativas automatizadas de login, sem revelar se uma conta específica existe.
- Armazene senhas com uma função de hash própria para senhas, lenta e com salt único por senha, como Argon2id, scrypt ou bcrypt, conforme suporte e orientação atual da plataforma. Nunca armazene senhas em texto puro nem use hash rápido genérico, como SHA-256 sem um esquema próprio para senhas.
- Oriente o uso de senhas longas e únicas, de preferência geradas e guardadas em um gerenciador de senhas. Não reutilize senhas entre serviços.
- Não registre senhas, tokens de sessão ou outros segredos em logs. Proteja o processo de redefinição de senha e não envie a senha atual em mensagens.

## Princípio do menor privilégio

Conceda a cada pessoa, serviço ou componente somente as permissões necessárias para executar sua tarefa, pelo menor tempo possível. Revise e remova permissões que deixaram de ser necessárias.

Esse princípio reduz o impacto de erros, contas comprometidas e vulnerabilidades. Ele vale para contas de usuários, serviços, aplicações, bancos de dados, ambientes e chaves de acesso.

## Atualizações, backups, logs e monitoramento

- **Atualizações:** acompanhe avisos dos fornecedores e aplique correções de segurança de forma planejada e oportuna. Teste mudanças quando possível e remova componentes sem suporte.
- **Backups:** faça cópias regulares dos dados importantes, proteja-as contra acesso ou alteração indevidos e teste a restauração. Uma cópia que nunca foi testada pode não ser recuperável.
- **Logs:** registre eventos relevantes para auditoria e diagnóstico, como alterações de permissões e falhas de autenticação. Evite dados pessoais e segredos desnecessários, restrinja o acesso aos registros e defina sua retenção.
- **Monitoramento:** acompanhe alertas e indicadores para identificar comportamentos anormais e responder a incidentes. Defina quem analisa os alertas e quais são os passos de resposta; coletar logs sem revisá-los não basta.

## Segurança por padrão e defesa em profundidade

**Segurança por padrão** significa que uma instalação nova começa com configurações seguras: recursos desnecessários desativados, acesso restrito e opções permissivas não habilitadas sem necessidade. A pessoa usuária não deve precisar descobrir e corrigir uma configuração insegura para ficar protegida.

**Defesa em profundidade** combina camadas independentes de proteção, como autenticação forte, autorização, validação de dados, segmentação, criptografia, atualizações, backups e monitoramento. Se uma camada falhar, as demais podem limitar o impacto. Nenhuma camada isolada garante segurança.

## Limites éticos e autorização

Pratique segurança somente em sistemas próprios ou para os quais você tenha autorização explícita do responsável. A autorização deve definir o escopo, os métodos permitidos e o período dos testes.

Não acesse, altere, interrompa ou extraia dados de sistemas de terceiros sem autorização. Para aprender, use laboratórios, ambientes de treinamento ou aplicações criadas para prática. Se encontrar uma falha fora de um ambiente autorizado, não tente explorá-la: interrompa os testes e procure um canal responsável de divulgação.
