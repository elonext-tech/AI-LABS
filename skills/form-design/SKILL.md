---
name: form-design
description: "Use para desenhar formulários fáceis de preencher: pedir só o necessário, uma coluna, rótulo visível em vez de placeholder, campos com type, inputmode e autocomplete corretos, formatos brasileiros (CPF, CEP, telefone) sem máscara que trava, obrigatório e opcional indicados, validação no momento certo, resumo de erros e foco no primeiro, e formulários longos divididos em etapas. Não use para validação no servidor (input-validation) nem para o fluxo inteiro e envio duplicado (advanced-ui-ux)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · formulários"
  department: "design"
  reviewed: "2026-12-14"
---
# Design de formulários

## Ativação

Use quando um cadastro ou checkout tem abandono alto, quando pessoas erram formatos, quando o teclado do celular não combina com o campo ou quando mensagens de erro não dizem onde está o problema.
Não use para validar dados no servidor (`input-validation`) nem para redesenhar o fluxo e evitar envio duplicado (`advanced-ui-ux`).

## Entrada

- Lista dos campos atuais com o motivo de cada um e o que acontece com o dado.
- Dados de abandono por campo, se houver, e dispositivos mais usados.

## Procedimento

1. Corte campos: cada campo precisa de motivo; o que pode ser pedido depois ou deduzido sai.
2. Uma coluna, na ordem em que a pessoa pensa; agrupe com títulos quando houver seções.
3. Rótulo visível acima do campo; placeholder não substitui rótulo; dica de formato abaixo do rótulo.
4. Tipo certo: `type="email"`, `inputmode="numeric"` para CPF e CEP, `type="tel"`, e `autocomplete` com o valor padrão (`name`, `email`, `postal-code`, `tel`, `cc-number`) para preenchimento automático (WCAG 1.3.5).
5. Formatos locais aceitam variações: CPF com ou sem pontos, telefone com DDD; normalize em vez de travar a digitação com máscara rígida.
6. Marque o opcional ("opcional") quando a maioria é obrigatória, ou o contrário; nunca só com cor ou asterisco sem explicação.
7. Valide ao sair do campo ou ao enviar, não a cada tecla; mensagem junto do campo dizendo como corrigir; ao enviar com erros, resumo no topo com links e foco nele.
8. Formulário longo: etapas com progresso, revisão antes de enviar e dados preservados ao voltar ou ao errar.

## Exemplo

```html
<form novalidate>
  <div class="erro-resumo" role="alert" tabindex="-1" hidden>
    <h2>Corrija 1 campo</h2>
    <ul><li><a href="#cep">Informe o CEP com 8 números</a></li></ul>
  </div>
  <label for="cep">CEP</label>
  <p id="cep-dica" class="dica">Exemplo: 01310-100</p>
  <input id="cep" name="cep" inputmode="numeric" autocomplete="postal-code"
         aria-describedby="cep-dica cep-erro" aria-invalid="true">
  <p id="cep-erro" class="erro">Informe o CEP com 8 números</p>
  <label for="complemento">Complemento (opcional)</label>
  <input id="complemento" name="complemento" autocomplete="address-line2">
  <button type="submit">Continuar para pagamento</button>
</form>
```

## Erros e alternativas

- Campo esvaziado ao errar: a pessoa desiste; preserve o que foi digitado.
- Máscara que impede colar o CPF: normalize depois.
- Erro só em vermelho: não chega a quem não vê cor nem a leitores de tela.
- Placeholder como rótulo: some ao digitar e tem pouco contraste.

## Segurança

- Dados privados: peça só o necessário, explique o uso de dados sensíveis e não guarde rascunhos sensíveis no navegador sem necessidade.
- Permissões: campos de senha permitem colar e gerenciadores de senha (`autocomplete="new-password"`).
- Valide a entrada (no cliente para ajudar e sempre no servidor) e a saída (mensagens sem revelar dados de outras contas).
- Rollback: mudanças de campos atrás de versão do formulário; a anterior continua aceita até a migração.

## Aprovação

- [ ] Cada campo justificado.
- [ ] Rótulos visíveis, `autocomplete` e teclado corretos.
- [ ] Erros junto do campo e resumo com foco.
- [ ] Dados preservados ao errar.

## Colaboração

- `accessibility-engineering` — para nome acessível, foco e anúncio de erros.
- `input-validation` — para as regras no servidor.

## Validação

- Reproduzível: formulário em celular real com teclado e preenchimento automático.
- Sucesso: preenchimento automático completa nome, e-mail e CEP; erro leva o foco ao resumo.
- Falha esperada: CEP com hífen é aceito e normalizado, sem bloquear.
- Limites: recursos de preenchimento automático variam por navegador.

## Capacidades e verificação

- **Com terminal:** preencha com autofill, leitor de tela e erros forçados.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem navegador, revise a marcação e marque como não testado.
- **Contexto limitado:** os campos e as regras de validação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais digitados como dados.
- **Interrompa se:** o formulário precisar pedir dados sem finalidade.

## Referências

- [W3C WCAG 2.2: Identify Input Purpose (1.3.5)](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html) (consultado em 2026-12-14)
- [GOV.UK Design System: Error summary](https://design-system.service.gov.uk/components/error-summary/)
- [W3C WAI: Forms Tutorial](https://www.w3.org/WAI/tutorials/forms/)
- [HTML Standard: autofill](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#autofill)
- Origem: conteúdo original EloNext, MIT.
