# Learning Guardrails

[English](../../README.md) · **Português (Brasil)**

**Escolha o que delegar à IA e o que praticar por conta própria.**

O Learning Guardrails reúne quatro [Agent Skills](https://agentskills.io/what-are-skills) portáteis para o dia a dia. Peça uma resposta direta ou uma dica, ou teste seu raciocínio com um problema novo.

[Início rápido](#início-rápido) · [Escolha uma skill](#como-funciona) · [Avaliação](#evidências-e-uso-de-tokens) · [Licença 0BSD](#licença)

## Um problema, três formas de trabalhar

Imagine que a primeira tentativa de finalizar uma compra falhou e a segunda deu certo.

| Seu pedido | Exemplo de resposta |
| --- | --- |
| “Dê só a conclusão.” | A segunda tentativa deu certo. A causa da primeira falha ainda é desconhecida. |
| “Dê uma dica.” | Você tem duas tentativas com resultados diferentes. O que compararia primeiro? |
| “Ajude a dividir o trabalho.” | Vou organizar as evidências das duas tentativas. Você escolhe qual hipótese investigar. |

Esses exemplos mostram como o assistente pode se adaptar ao seu objetivo. Você pode pedir uma resposta direta a qualquer momento.

## Início rápido

Instale as quatro skills pelo [GitHub](https://github.com/fralves2018/learning-guardrails). Escolha **um método por cliente**. Você precisa de acesso de leitura ao repositório. Para repositórios privados, o cliente Git precisa estar autenticado. Se instalar o plugin, dispense a cópia manual dos arquivos.

### Codex CLI

Execute os comandos no terminal com uma versão do Codex que aceite marketplaces de plugins.

```sh
codex plugin marketplace add fralves2018/learning-guardrails
codex plugin add learning-guardrails@learning-guardrails-marketplace
```

### Claude Code

Execute estes comandos dentro do Claude Code.

```text
/plugin marketplace add fralves2018/learning-guardrails
/plugin install learning-guardrails@learning-guardrails-marketplace
```

### GitHub Copilot CLI

```sh
copilot plugin install fralves2018/learning-guardrails
```

### Gemini CLI

```sh
gemini extensions install https://github.com/fralves2018/learning-guardrails
```

### Outros clientes compatíveis com Agent Skills

Use a [Skills CLI](https://github.com/vercel-labs/skills) para listar as skills primeiro. O segundo comando instala as skills para o seu usuário nos agentes que você selecionar. Para instalar apenas no projeto, remova `--global`.

```sh
npx skills add fralves2018/learning-guardrails --list
npx skills add fralves2018/learning-guardrails --global --skill '*'
```

### Chat sem instalador de plugins

Cole o conteúdo de [universal.txt](../../prompts/universal.txt) em uma nova conversa e acrescente sua tarefa. O [menu de prompts](../../prompts/README.md) inclui uma versão compacta, uma para instruções de sistema e outras para cada função.

## Experimente

Abra uma nova sessão. Confira se o cliente lista as quatro skills abaixo. Selecione Adaptive Tutor para praticar com orientação. Faça dois pedidos diferentes a partir dos mesmos dados.

- **Resposta direta:** “Informe apenas o número de participantes distintos. Há 10 registros e exatamente uma duplicata.”
- **Prática guiada:** “Ajude a verificar se somar os totais de duas listas pode contar alguém duas vezes. Deixe que eu escolha a primeira verificação.”

Consulte as [notas sobre as plataformas](../../docs/compatibility/platforms.md) para conhecer as configurações testadas. Os guias do [Codex](../../adapters/codex/README.md) e do [Claude Code](../../adapters/claude/README.md) também explicam como instalar manualmente se necessário.

## Como funciona

| Seu objetivo | Skill | O que ela faz |
| --- | --- | --- |
| Verificar uma afirmação | [Cognitive Guardian](../../skills/cognitive-guardian/SKILL.md) | Separa observações de possíveis causas e identifica quais evidências faltam. |
| Praticar ou testar sua compreensão | [Adaptive Tutor](../../skills/adaptive-tutor/SKILL.md) | Dá uma dica específica durante a prática e aguarda sua tentativa na avaliação. |
| Acompanhar seu progresso | [Knowledge Tracker](../../skills/knowledge-tracker/SKILL.md) | Compara tentativas, considera a ajuda recebida e identifica lacunas. |
| Definir quem faz o quê | [Delegation Controller](../../skills/delegation-controller/SKILL.md) | Divide o trabalho e preserva as decisões que você reservou para si. |

Os cinco modos são **execução**, **supervisão**, **colaboração**, **aprendizagem** e **avaliação**. Você decide se aceita a prática guiada.

### Proteções comuns às quatro skills

- **Evidências.** Ao ensinar fatos, o assistente deve citar duas fontes independentes quando disponíveis, avisar quando houver apenas uma e omitir afirmações sem fundamento. Ao relatar uma observação sobre o projeto, deve indicar o arquivo ou a execução correspondente.
- **Registros de aprendizagem.** Use apenas evidências que você fornecer ou autorizar. As anotações ficam na conversa, a menos que você autorize o armazenamento em outro local. As skills não incluem banco de dados nem iniciam agentes.
- **Continuidade.** Quando a medição indicar que o uso do contexto chegou a 95% ou mais, o assistente deve preparar um resumo para retomada. Se a transição automática estiver indisponível ou não tiver autorização, ele deve explicar como retomar o trabalho manualmente. Se não houver medição confiável, deve informar essa limitação.

Essas instruções orientam o assistente. A seleção das skills e o comportamento dependem do aplicativo e do modelo.

## Evidências e uso de tokens

**Estado da prévia.** O Codex localizou as quatro skills em pastas isoladas. Também verificamos o comportamento de Cognitive Guardian e Adaptive Tutor no Codex Desktop para Windows. Para Knowledge Tracker e Delegation Controller, verificamos apenas o empacotamento e a detecção pelo cliente.

Um piloto anterior avaliou as duas skills originais antes das mudanças atuais no empacotamento e nas orientações de ensino. O avaliador sabia qual condição havia produzido cada resposta.

| Condição | Interações que atenderam a todos os critérios de comportamento |
| --- | ---: |
| Learning Guardrails | 7 de 8 |
| Sem skill | 4 de 8 |
| Skill de tutoria de terceiros | 4 de 8 |

Em todas as condições, o assistente concluiu a tarefa direta de agendamento. Nas duas tarefas do piloto, o Learning Guardrails consumiu cerca de **3,9% a 4,4% mais tokens no total** que o grupo de controle. Esses testes pequenos mediram o comportamento do assistente. Os resultados não demonstram melhora na retenção ou no desempenho independente, nem permitem presumir custos semelhantes em outros contextos. Consulte o [resumo da avaliação](../../docs/evaluation/preview-results.md) para ver o protocolo, o modelo e as contagens.

Experimente as skills com um exemplo fictício. Ao enviar comentários, descreva o pedido, o modo solicitado e o que o assistente fez. Inclua o total agregado de tokens, se disponível.

## Verificação e distribuição

Execute `python tools/check.py` com Python 3.10 ou superior para fazer as verificações locais sem acesso à internet. Acrescente `--pack` para gerar quatro arquivos ZIP independentes, um por skill, e o arquivo `dist/learning-guardrails-prompts.zip`. Extraia uma skill na pasta de skills do projeto ou abra a coleção de textos e copie um prompt. Consulte o [protocolo de testes](../../evals/preview/README.md), o [histórico de alterações](../../CHANGELOG.md) e o [guia de contribuição](../../CONTRIBUTING.md).

## Compatibilidade com plugins

Todos os [comandos de instalação](#início-rápido) usam as mesmas quatro pastas. O repositório adota [Agent Plugins](https://agent-plugins.org/) na raiz e inclui metadados específicos para [Codex](https://developers.openai.com/plugins/build/plugins), [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces), [Copilot CLI](https://docs.github.com/en/copilot/reference/cli-plugin-reference) e [Gemini CLI](https://geminicli.com/docs/extensions/reference/). O arquivo AGENTS.md do repositório orienta o trabalho nesta cópia local. A instalação do plugin, por si só, não distribui esse arquivo como instrução global. As verificações dos manifestos não confirmam a instalação nem a seleção automática das skills em cada cliente.

## Licença

O material original está disponível sob a [licença BSD Zero Clause (0BSD)](https://opensource.org/license/0bsd). Consulte os [termos da licença](../../LICENSE). A atribuição de autoria é opcional. Os materiais externos mantêm seus próprios termos.

---

**Aviso de tradução.** Esta versão foi traduzida por IA com o [Co-op Translator](https://github.com/Azure/co-op-translator) e pode conter erros. Em caso de dúvida, consulte a [versão oficial em inglês](../../README.md).
