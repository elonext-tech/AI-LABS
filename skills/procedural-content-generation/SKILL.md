---
name: procedural-content-generation
description: "Use para gerar fases, mapas e itens por algoritmo: semente (seed) para reproduzir, determinístico entre plataformas, masmorra por BSP ou salas e corredores, wave function collapse com regras de vizinhança, ruído para terreno, validação de jogabilidade (caminho até a saída, dificuldade) e mistura com conteúdo feito à mão. Não use para shaders e texturas procedurais (procedural-graphics) nem para regras de design (game-design-fundamentals)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · geração procedural"
  department: "games"
  reviewed: "2026-12-14"
---
# Geração procedural de conteúdo

## Ativação

Use para gerar mapas e fases diferentes a cada partida, quando a fase gerada fica impossível de terminar ou para reproduzir um mapa a partir da semente.
Não use para efeitos visuais por ruído na GPU (`procedural-graphics`) nem para definir o loop do jogo (`game-design-fundamentals`).

## Entrada

- Tipo de conteúdo a gerar e restrições de design.
- Motor, plataformas e necessidade de compartilhar mapas.

## Procedimento

1. Use um gerador de números com semente própria do sistema de geração; nunca o aleatório global.
2. Mantenha a geração determinística: mesma semente e versão geram o mesmo mapa em qualquer plataforma.
3. Escolha o algoritmo: BSP ou salas e corredores para masmorra, wave function collapse para padrões com regras de vizinhança, ruído para terreno.
4. Gere em etapas (estrutura, conteúdo, decoração), cada uma testável.
5. Valide a jogabilidade: caminho da entrada à saída, chaves antes das portas, dificuldade dentro da faixa.
6. Descarte e gere de novo quando a validação falha, com limite de tentativas.
7. Misture com peças feitas à mão para dar identidade.
8. Registre semente e versão do gerador para reproduzir bugs.

## Exemplo

```javascript
function gerador(semente) {               // mulberry32: rápido e reproduzível
  return () => { semente |= 0; semente = semente + 0x6D2B79F5 | 0;
    let t = Math.imul(semente ^ semente >>> 15, 1 | semente);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
function gerarFase(semente, versao = 3) {
  for (let tentativa = 0; tentativa < 20; tentativa++) {
    const fase = montarSalas(gerador(semente + tentativa), versao);
    if (temCaminho(fase.entrada, fase.saida) && chavesAntesDasPortas(fase)) return fase;
  }
  throw new Error('Geração falhou: semente ' + semente);
}
```

## Erros e alternativas

- Fase sem saída: faltou validação de caminho.
- Mapa diferente com a mesma semente: aleatório global ou versão diferente.
- Fases todas iguais: regras muito restritas; aumente variação com peças.
- Geração lenta: valide por etapa e descarte cedo.

## Segurança

- Dados privados: não se aplica.
- Permissões: nenhuma.
- Valide a entrada (semente e versão) e a saída (cada fase aprovada pelos validadores).
- Rollback: versão do gerador registrada junto da semente.

## Aprovação

- [ ] Semente e determinismo.
- [ ] Validação de jogabilidade.
- [ ] Limite de tentativas.
- [ ] Semente registrada em bugs.

## Colaboração

- `procedural-graphics` — para texturas e terreno visual.
- `playtesting-analytics` — para medir a dificuldade real.

## Validação

- Reproduzível: mesma semente e versão geram a mesma fase no teste.
- Sucesso: 1.000 sementes geram fases válidas.
- Falha esperada: fase sem caminho é descartada e regenerada.
- Limites: validação automática não mede diversão.

## Capacidades e verificação

- **Com terminal:** gere com a mesma semente em duas plataformas.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o gerador e as regras.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a fase gerada não tiver validação de caminho.

## Referências

- [Godot Docs: Random number generation](https://docs.godotengine.org/en/stable/tutorials/math/random_number_generation.html) (consultado em 2026-12-14)
- [Godot Docs: RandomNumberGenerator](https://docs.godotengine.org/en/stable/classes/class_randomnumbergenerator.html)
- [MDN: Anatomy of a video game](https://developer.mozilla.org/en-US/docs/Games/Anatomy)
- Origem: conteúdo original EloNext, MIT.
