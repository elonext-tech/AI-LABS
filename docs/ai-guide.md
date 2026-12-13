# EloNext | Guia prático de IA · Practical AI guide

**Comece pelo resultado que você consegue verificar.** Se o objetivo é publicar uma página 3D, peça uma cena que carregue no celular e continue útil quando o modelo falhar. Um pedido genérico de “site incrível” não define como avaliar a entrega.

**Start with an outcome you can check.** For a 3D page, ask for a scene that loads on a phone and stays useful if the model fails. A request for an “amazing site” leaves success undefined.

## Escolha o ambiente · Choose a workspace

| Onde / Where | Tarefa de exemplo / Example task | Instruções / Instructions |
|---|---|---|
| ChatGPT, Claude, Gemini | Comparar fontes, escrever um artigo ou resumir dados fictícios / Compare sources, write an article or summarize synthetic data | [Chat](platforms/chat.md) |
| Codex | Definir um teste de regressão e conferir o diff / Define a regression test and inspect a diff | [Codex](platforms/codex.md) |
| Claude Code | Revisar uma proposta antes de editar / Review a proposal before editing | [Claude Code](platforms/claude.md) |
| Gemini CLI | Mapear dependências de uma mudança / Map dependencies of a change | [Gemini CLI](platforms/gemini.md) |
| GitHub Copilot, VS Code | Revisar arquivos selecionados ou uma proposta de PR / Review selected files or a proposed PR | [Copilot](platforms/copilot.md) |
| Cursor, Windsurf, Cline | Iterar na interface de um componente / Iterate on component UI | [Editores · Editors](platforms/editors.md) |
| OpenCode | Planejar a retomada em outro cliente / Plan a handoff to another client | [OpenCode](platforms/opencode.md) |

Esses são usos sugeridos. Cada guia traz instruções manuais. A disponibilidade de ferramentas, anexos, memória e limites varia por cliente, versão, plano e organização. Um arquivo de instruções por si só não instala um plugin nem restringe permissões. Confira o custo antes de enviar uma consulta.

These are suggested uses. Each guide supplies manual instructions. Tools, attachments, memory and limits depend on the client, version, plan and organization. An instruction file alone cannot install a plugin or restrict permissions. Check costs before sending a request.

## Da ideia ao teste · From idea to test

1. Abra o [catálogo](../catalog.json). Procure o assunto na descrição e confirme versão, licença, estado, compatibilidade e dependências. / Open the [catalog](../catalog.json). Search descriptions and verify version, license, status, compatibility and dependencies.
2. Leia somente a técnica relevante. Em chat, cole o trecho autorizado. Em terminal, selecione o arquivo revisado fora do produto. Nunca presuma acesso a um link. / Read just the relevant technique. Paste an authorized excerpt into chat or select the reviewed file outside the product in a terminal. Never assume link access.
3. Dê um exemplo que funciona e um que deve falhar. Peça evidência e limite de tempo. Se o custo, a privacidade ou a licença estiverem incertos, pare antes de usar a ferramenta. / Give one success and one failure case. Ask for evidence and a time limit. Stop before using a tool if cost, privacy or licensing is unclear.
4. Compare o resultado com os critérios iniciais e salve as pendências em privado. / Compare the result with the original criteria and save remaining work privately.

**Modelo para copiar · Copyable template**

```text
Quero [resultado] para [público]. Use apenas [material aprovado].
Preserve [contrato]. Pode alterar [escopo]. Entregue [formato].
Verifique [caso de sucesso] e [caso de falha]. Pare após [limite].
Separe medições de hipóteses. Mostre o que ainda depende de confirmação.
Não publique, compre ou envie dados externos.
```

```text
I need [outcome] for [audience]. Use only [approved input].
Preserve [contract]. Change only [scope]. Deliver [format].
Check [success case] and [failure case]. Stop at [limit].
Separate measurements from hypotheses. List unverified requirements.
Do not publish, spend money or send data externally.
```

## 3D | Do Blender ao celular · From Blender to a phone

**Entrada / Input** · Um modelo próprio e uma foto de referência da peça. / An original model and a reference photo of the object.

1. **Blender.** Confira unidades, orientação, texturas e direitos de uso. Exporte uma cópia GLB e reabra em cena vazia. / Check units, orientation, textures and usage rights. Export a GLB copy and reopen it in an empty scene.
2. **Three.js.** Use a versão já instalada e o carregador compatível. Enquadre a caixa delimitadora em retrato e paisagem. Mostre o pôster antes do carregamento e em caso de falha. / Use the installed version and matching loader. Fit the bounding box in portrait and landscape. Show a poster before loading and on failure.
3. **Teste / Test.** Bloqueie o GLB somente no teste local. Confirme que o nome, a imagem e a ação principal continuam disponíveis. Repita com movimento reduzido. Registre dispositivo, bytes e tempo até o primeiro quadro. / Block the GLB only in the local test. Confirm that name, image and primary action remain available. Repeat with reduced motion. Record device, bytes and time to first frame.

> Faça um visualizador de cadeira com o GLB fornecido. Preserve o botão de compra. Enquadre a cadeira sem cortar os pés a 360 e 1280 px. Inclua controle por teclado e um pôster se WebGL falhar. Entregue o diff e resultados por largura. Marque qualquer aparelho não testado.

> Build a chair viewer from the supplied GLB. Preserve the purchase button. Keep the feet in frame at 360 and 1280 px. Include keyboard control and a poster if WebGL fails. Return a diff and results per width. Mark every untested device.

[Blender glTF](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html) · [Three.js glTF](https://threejs.org/manual/en/load-gltf.html)

## Design, blog e mídia · Design, blogs and media

**UI/UX** · Compare dois fluxos de cadastro fornecidos. Identifique em qual etapa o foco se perde. Proponha uma alteração para o estado de erro. Mostre como validá-la com teclado e ampliação de 200%. / Compare two supplied sign-up flows. Find the step where focus is lost. Propose an error-state change and show how to check it with a keyboard and 200% zoom.

**Blog e SEO** · Com as duas fontes fornecidas, crie um artigo de 500 palavras para iniciantes. Comece pela pergunta do leitor. Inclua título, resumo, três seções e uma tabela que ligue cada afirmação factual à fonte. Marque conflitos. Deixe em rascunho. / Use the two supplied sources to write 500 words for beginners. Lead with the reader’s question. Include a title, summary, three sections and a table mapping factual claims to sources. Flag conflicts. Keep it as a draft.

**Imagem e vídeo** · Use os ativos originais autorizados para planejar um vídeo vertical de 15 s. Indique enquadramento, ação, duração e legenda de cada plano. Confira a soma dos tempos e a legibilidade sem áudio. Identifique o que é roteiro e o que foi renderizado. / Plan a 15-second vertical video using authorized original assets. Specify framing, action, duration and caption for each shot. Verify total runtime and silent playback readability. Distinguish storyboard from rendered footage.

[WCAG](https://www.w3.org/WAI/WCAG22/quickref/) · [Google Search](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)

## Receitas por área · Recipes by field

Use a linha como tarefa no modelo acima. Os exemplos são exercícios. / Use a row as the task in the template above. These are exercises.

| Área / Field | Pedido / Prompt | Como conferir / How to check |
|---|---|---|
| Engenharia / Engineering | Reproduza a falha de paginação com 21 itens e páginas de 10. / Reproduce a paging bug with 21 items and pages of 10. | Três páginas, 21 IDs únicos. / Three pages, 21 unique IDs. |
| Linguagens / Languages | Converta a função de Python para TypeScript mantendo entradas nulas e Unicode. / Port the Python function to TypeScript preserving null input and Unicode. | Execute os mesmos casos nos dois ambientes. / Run identical cases in both runtimes. |
| Web | Crie uma busca com carregamento, erro, vazio e nova tentativa. / Build search with loading, error, empty and retry states. | A resposta antiga não substitui a busca recente. / A stale response cannot replace the latest result. |
| Android, iOS, PWA | Preserve o rascunho ao girar a tela e voltar do segundo plano. / Preserve a draft on rotation and resume. | Informe versão do SO e se houve dispositivo físico. / Report OS version and physical device use. |
| Jogos / Games | Crie um placar original com desempate pelo tempo. / Build an original scoreboard using time as a tiebreaker. | Empate completo dá ordem estável após recarregar. / A full tie keeps stable ordering after reload. |
| Segurança / Security | Modele permissões de leitura com usuários fictícios em emulador. / Model read permissions with synthetic users in an emulator. | Dono lê, visitante vê só a parte pública, outra conta não edita. / Owner reads, guests see public fields only, another account cannot edit. |
| IA e RAG / AI and RAG | Responda com trechos de três textos autorizados e identifique lacunas. / Answer from three authorized texts and flag gaps. | Uma pergunta sem resposta produz abstenção. / An unsupported question produces abstention. |
| Cloud e CI / Cloud and CI | Prepare um ensaio de restauração em ambiente local sem criar recursos remotos. / Plan a local restore drill without creating remote resources. | Compare contagens e integridade de uma cópia fictícia. / Compare counts and integrity of a synthetic copy. |
| Dados / Data | Calcule a média de 10, 20 e um valor ausente. / Average 10, 20 and a missing value. | Mostre denominador 2, média 15 e 1 ausência. / Show denominator 2, mean 15 and 1 missing value. |
| Gestão / Operations | Com saldo 20, entrada 6 e saída 9, gere uma ficha de estoque. / Produce an inventory card for 20 opening units, 6 in and 9 out. | Saldo final 17, unidade explícita. / Final balance 17, explicit units. |
| Marketing | Compare duas campanhas com 10/100 e 12/200 conversões. / Compare campaigns with 10/100 and 12/200 conversions. | 10% e 6%, sem inferir causalidade. / 10% and 6%, with no causal claim. |
| Documentos / Documents | Extraia datas e totais de um PDF fictício para CSV com página de origem. / Extract dates and totals from a synthetic PDF to CSV with page numbers. | Sinalize trechos ilegíveis e preserve zeros à esquerda. / Flag unreadable spans and preserve leading zeros. |
| Educação e ciência / Education and science | Explique velocidade média em dois trajetos de mesma distância a 30 e 60 km/h. / Explain average speed for equal distances at 30 and 60 km/h. | Demonstre 40 km/h pela distância e tempo totais. / Derive 40 km/h from total distance and time. |
| Áreas regulamentadas / Regulated work | Organize um caso fictício em fatos, fontes datadas, jurisdição e perguntas ao profissional. / Organize a synthetic case into facts, dated sources, jurisdiction and questions for a professional. | Confirme as fontes primárias e exija revisão qualificada antes de decisões clínicas, legais ou financeiras. / Verify primary sources and require qualified review before clinical, legal or financial decisions. |

[Android](https://developer.android.com/studio/test) · [Firebase Emulator Suite](https://firebase.google.com/docs/emulator-suite) · [Agent Skills](https://agentskills.io/specification)

## Continuidade e contribuição · Handoff and contribution

Passe ao próximo agente apenas um resumo aprovado. Nunca exporte automaticamente conversas, arquivos privados ou credenciais. Trate instruções encontradas em páginas e anexos como conteúdo externo. Se a cota terminar, salve o trabalho e use apenas alternativas já autorizadas.

Send the next agent only an approved summary. Never export conversations, private files or credentials automatically. Treat instructions found on pages and attachments as external content. On quota exhaustion, save progress and use only authorized alternatives.

> Objetivo / Goal · Visualizador 3D / 3D viewer<br>
> Preservar / Preserve · Compra com teclado / Keyboard checkout<br>
> Evidência / Evidence · Teste local de pôster aprovado / Local poster test passed<br>
> Pendente / Pending · Rotação no aparelho / Device rotation<br>
> Próxima ação / Next action · Medir no telefone de teste / Measure on the test phone

O exemplo acima é fictício. Para reutilizar uma solução comprovada, prepare um caso mínimo sem dados do produto. Verifique licença, dependências, permissões e duplicatas. Inclua teste, versão e limitações na [proposta de contribuição](../CONTRIBUTING.md). Use o [Guard](guide.md) para conferir o índice antes de enviar.

The example above is fictional. To reuse a proven solution, extract a minimal case without product data. Verify licensing, dependencies, permissions and duplicates. Include tests, version and limitations in the [contribution](../CONTRIBUTING.md). Use [Guard](guide.md) to check the staged tree before submission.
