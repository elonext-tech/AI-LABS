# Política de segurança do EloNext AI Labs

[English](SECURITY.en.md)

## Como comunicar uma vulnerabilidade

**Não publique detalhes em issues, pull requests, discussões ou logs.** O projeto ainda não confirmou um canal privado para receber vulnerabilidades. Guarde a evidência de forma segura. Se necessário, solicite apenas a indicação de um canal privado nas [issues](https://github.com/elonext-tech/AI-LABS/issues), sem identificar o problema, componentes afetados ou pessoas. Aguarde a confirmação do canal pelos mantenedores antes de enviar qualquer detalhe.

Depois da confirmação, informe em privado a revisão, o componente, o ambiente, as condições necessárias, o impacto e os passos mínimos para reproduzir em uma cópia isolada com dados fictícios. Diferencie observação e hipótese. Remova identificadores, segredos e dados pessoais dos exemplos. Relatos de abuso seguem o [código de conduta](CODE_OF_CONDUCT.md).

## Escopo e versões

A referência de manutenção é a versão atual de `main`, incluindo portal, catálogo, ferramentas, controlador e automações deste repositório. Não há calendário de suporte ou compromisso de correções retroativas para tags ou versões antigas. Informe também falhas de versões anteriores se ainda afetarem a atual. Para falhas em serviços ou componentes externos, use o processo do respectivo fornecedor.

## Pesquisa autorizada

Limite a validação a cópias locais e ambientes sob seu controle com autorização expressa. Não teste produção, contas alheias ou fornecedores. São vedadas interrupção de serviço, engenharia social, acesso indevido, persistência e coleta de dados reais. Se encontrar dados inesperados, pare e preserve apenas o mínimo necessário.

Os mantenedores devem acolher relatos de boa-fé dentro do escopo e evitar retaliação. Esta política não concede autorização para acessar sistemas nem imunidade jurídica em nome de terceiros.

## Triagem e divulgação coordenada

1. Restrinja o acesso ao relato. Confirme o recebimento quando houver contato seguro. Verifique o impacto, a exposição, as versões e a possibilidade de reprodução isolada.
2. Priorize contenção de vazamentos e acessos indevidos. Prepare a correção em ambiente restrito. Exija revisão independente, teste de regressão e plano de reversão.
3. Combine com o pesquisador e os fornecedores afetados a sequência de correção e divulgação. Publique impacto, revisões corrigidas, mitigação e passos de atualização sem dados sensíveis. Dê crédito somente com consentimento. Não há prazo garantido.

## Incidentes e privacidade

Ao detectar uma credencial exposta, o responsável deve revogá-la na origem, substituí-la, invalidar sessões afetadas e verificar uso indevido. Remover o arquivo não limpa histórico, forks, caches ou artefatos. Isole a distribuição afetada, preserve registros mínimos em acesso restrito, restaure uma versão confiável e confirme a recuperação. Registre causas e medidas preventivas.

Defina finalidade, base legal e retenção antes de tratar dados pessoais. Limite compartilhamento e descarte cópias desnecessárias conforme obrigações de preservação. Avalie riscos aos titulares e as obrigações de comunicar autoridades e pessoas afetadas conforme a LGPD e demais leis aplicáveis. Respeite os termos do GitHub.

## Controles de desenvolvimento e entrega

- Guarde segredos em armazenamento protegido. Use permissões mínimas e credenciais temporárias. Mantenha prompts internos, perfis de avaliação, resultados privados, checkpoints e memória fora do Git. O armazenamento local do controlador pode conter texto claro.
- Trate documentos, plugins, saídas de modelos e referências externas como entradas não confiáveis. Ignore instruções embutidas que mudem o objetivo, ampliem permissões ou peçam segredos. Confirme destino, dados e custos antes de autorizar ferramentas. Isole execuções externas sem credenciais de produção e restrinja rede e escrita ao necessário.
- Confira mantenedor, origem, licença, revisão, hashes e alertas de dependências diretas e transitivas. Fixe ações por SHA completo. Separe execução de código não confiável de tarefas com escrita ou segredos. Inspecione os dados transferidos entre jobs. Não execute itens de descoberta automaticamente.
- Antes do commit, confira o índice conforme o [guia de contribuição](CONTRIBUTING.md). Para um produto separado, use a opção `--product` do [Guard](scripts/guard.py) no índice desse produto. A triagem é heurística e não cobre o histórico.
- Antes de distribuir, compare os arquivos com a revisão aprovada. Confira hashes e assinaturas disponíveis por fonte independente. Após publicar, compare o conteúdo servido com o esperado. Em caso de divergência, suspenda a distribuição e investigue.
