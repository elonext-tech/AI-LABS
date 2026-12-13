---
name: visual-regression
description: Use para detectar regressões de layout por comparação de imagens. Ative antes e depois de alterações em CSS, temas, componentes, tipografia ou animações.
---

# Regressão visual

## Ferramentas

Playwright Test ou equivalente, navegador versionado e diretório protegido de imagens de referência.

## Procedimento

1. Registre revisão, navegador, SO, idioma, fuso, escala e fontes. Prepare dados locais estáveis e não sensíveis. Capture o estado aprovado antes da mudança.
2. Teste larguras de 320, 375, 390, 768, 1024, 1440 e 1920 pixels. Aguarde fontes, imagens e o estado funcional esperado. Congele apenas movimento não essencial para a captura.
3. Em Playwright Test use `await expect(page).toHaveScreenshot("inicio.png", { animations: "disabled", fullPage: true })`. Inclua foco, modal, formulário com erro e estado vazio quando aplicáveis.
4. Inspecione esperado, obtido e diferença. Confirme se variações de texto, corte, alinhamento e contraste correspondem ao escopo. Arquive a evidência e justifique cada referência alterada.

## Verificação e recuperação

**Aprovação** — Não há diferenças inexplicadas nem rolagem horizontal involuntária nas larguras testadas. Alterações intencionais estão documentadas.

**Se falhar** — Reproduza no ambiente da captura original. Isole fontes, dados instáveis e animações antes de mudar tolerâncias. Não atualize imagens apenas para passar.

**Limite** — Sem referência anterior, marque a captura como candidata inicial. Teste movimento e interação também fora do modo estático.

## Referências oficiais

[Playwright — comparações visuais](https://playwright.dev/docs/test-snapshots) · [Playwright — emulação](https://playwright.dev/docs/emulation)
