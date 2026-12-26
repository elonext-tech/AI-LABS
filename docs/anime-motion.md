# ELONEXT ANIME MOTION & VFX ENGINE — ULTRA

[Catálogo / Catalog](catalog.md) · [Ferramentas / Tool matrix](anime-tools.md) · [Código / Source](../scripts/anime_motion.py)

Planeje um plano por vez. Os comandos com barra pertencem ao EloNext. Cada um devolve uma ficha JSON com técnica, valor, skill, dependência, limite, exemplo, hardware, verificação e 14 etapas. Somente as seis rotas marcadas **FFmpeg** exportam prévias. As demais orientam trabalho manual. Nenhuma chama serviço remoto.

Plan one shot at a time. These slash commands belong to EloNext. Each returns a JSON shot sheet with a specialized skill and review steps. Only the six FFmpeg routes render previews. No model, upload, remote API or GUI automation is included. The lab plugin packages the written procedures. Run the CLI separately from the reviewed checkout.

## Instalação e uso / Setup and use

Use Python 3.11+ na raiz do repositório. Para mídia, disponibilize FFmpeg e FFprobe atualizados no PATH. Nenhum pacote Python adicional. Use arquivos próprios ou autorizados em ambiente isolado. Preserve o original e não publique o JSON do projeto.

Use Python 3.11+ from the repository root. Media processing needs patched FFmpeg and FFprobe binaries on PATH. No Python packages are required. Use authorized local media in an isolated environment. Keep the shot sheet private. The first command works without media. Replace the paths in the other examples with your files.

```sh
python3 scripts/labs.py search /sakuga
python3 scripts/labs.py search "Anime Motion Director"
python3 scripts/anime_motion.py /sakuga --value 2
python3 scripts/anime_motion.py --techniques
python3 scripts/anime_motion.py /zeroailook --input shot.mp4 --inspect
python3 scripts/anime_motion.py /impactframes --value 8 --input shot.mp4 --preview accent.mp4
python3 scripts/anime_motion.py /cinematicmotion --input panel.png --preview framing.mp4
```

O plano funciona sem binários. Sem FFprobe não há leitura da mídia. Sem FFmpeg, filtro, codificador ou trilha necessária, consulte reason no JSON. Um pedido explícito de render indisponível retorna erro. Use um nome novo no mesmo sistema de arquivos com suporte a hard links. Não há sobrescrita. A prévia usa MPEG-4 Part 2, AAC quando há áudio, até 10 s de entrada e 720p horizontal ou vertical com barras. A câmera em imagem fixa gera 3 s de estudo de enquadramento. Não substitui rig ou animação de personagem. Use MP4, MOV, MKV, WebM, JPG ou PNG de até 512 MiB e 8192 px por eixo. Limite por subprocesso de 120 s. Para arquivo grande, prepare proxy antes. Use fonte SDR de pixels quadrados, orientação normalizada e sem trilhas externas. Não use essa prévia como master HDR.

Preview output uses a new MP4 file, MPEG-4 video and optional AAC. It processes up to ten input seconds, or a three-second still framing study. Use normalized square-pixel SDR sources. Missing dependencies produce a manual plan or an explicit render error. Do not use previews as masters. Inspect samples up to 600 frames for average luma, peak frame difference and framing ratio. Flashes and edits can resemble movement. This is not pose detection.

## Fluxo / Production handoff

1. Confira licença e consentimento por ativo. FFprobe lê quadro, taxa e áudio. Registre referência e revisão.
2. Escolha a técnica da lista e marque a intenção do efeito. A escolha criativa é humana.
3. Use `--inspect` para medir luminância e diferença entre quadros em proxy. Confira o pico com movimento de câmera, corte ou flash. Não infira pose pela luminância.
4. O storyboard sugere pose, ação e repouso. Ajuste os tempos ao contato e desenhe miniaturas.
5. Separe personagem, linha, fundo, objetos e máscaras. Complete regiões descobertas nos extremos.
6. Escolha desenhos, rig ou modelo autorizado. Fixe escala, seed e referência por plano. Inspecione poses antes dos intervalos.
7. Aplique efeitos por passe. Para impacto em prévia, informe quadro começando em zero a 24 fps. Evite flashes repetitivos.
8. Componha em luz linear. Confira alfa, profundidade, recorte e oclusão sobre preto e branco.
9. Marque transientes no tempo da ação. Confira áudio mono e pico verdadeiro após compressão.
10. Faça o balanço por plano com escopos. Compare pele, tinta e referências na transformação de exibição correta.
11. Remova cintilação apenas em tomada contínua. Interpole separadamente, com taxa final superior à original.
12. Volte ao original se aparecer rastro duplo. Restaure antes de ampliar, compare line art e textura a 100% e 200%.
13. Aplique o protocolo abaixo. Guarde o JSON, a versão das ferramentas e a lista de correções em diretório privado.
14. Após aprovação humana, exporte do projeto fonte no formato de entrega. Verifique duração, áudio, primeiro e último quadro e reprodução no dispositivo alvo.

The automatic route inspects available binaries, media and filters, suggests storyboard times and optionally renders one preview. All fourteen review checkpoints stay pending for the operator. Select a single effect per pass, use original source layers for final assembly and verify the master on its target device. Save the JSON outside Git to resume. No approval is inferred from encoding.

## Zero AI Look

Compare referência, prévia e original em velocidade normal e quadro a quadro em cada corte, oclusão e mudança de pose. Marque tempo, defeito, correção e responsável. Bloqueie a entrega se houver troca não intencional de face, silhueta, roupa, número de membros, direção de luz ou estilo. Refaça trajetórias com pés deslizando ou aceleração sem causa. Preserve poros, pinceladas e retículas. Compare um recorte estático para cintilação e cinco quadros de movimento para contorno duplicado. Desligue cada passe que não melhorar a leitura. Refaça só o intervalo reprovado e revise as duas emendas. Um segundo revisor decide a aprovação.

Compare the approved reference and the original at native scale and normal speed. Reject unexplained changes in face, wardrobe, anatomy, texture or style. Check foot contacts, occlusions, flicker and double edges frame by frame. Preserve intentional holds and impact frames. Repair the affected range and review both seams independently. No automated score certifies identity or aesthetic quality.

## Índice de comandos / Internal command index

Use `--value` com inteiro no intervalo indicado. Valor após a seta é o padrão e um exemplo de uso. Parâmetros das rotas manuais são instruções para o operador. A indica CPU em proxy, B estação gráfica com GPU recomendada, C GPU dimensionada pelos pesos. Raios em porcentagem do lado curto, feather em pixels, opacity e strength em porcentagem, stride em quadros. Os nomes de ferramentas indicam compatibilidade de fluxo. O programa sem argumentos lista todas as fichas.

Pass an integer in the given range. The arrow indicates a working default. A means a local CPU proxy, B a graphics workstation, C model-specific GPU memory. Manual parameters guide the operator. Run without arguments for detailed cards.

Comando | Parâmetro | Uso e exemplo | Rota | Conferência
---|---|---|---|---
`/mangaanimation` | px 1…96 → 24 | Deslocar planos recortados para dar profundidade. Deslize de painel | Krita + Blender (B) | Conferir 4 cantos nos extremos sem lacunas
`/sakuga` | hold 1…4 → 2 | Alternar poses mantidas e desenhos únicos para acentuar o golpe. Corrida em dois | Grease Pencil (B) | Contar desenhos por pose e conferir apoio dos pés
`/impactframes` | frame 0…239 → 8 | Reduzir saturação no quadro de contato para pontuar a ação. Contato em 8 | FFmpeg (A) | Comparar quadros vizinhos e verificar um único acento
`/energyvfx` | stops 1…4 → 2 | Somar emissão linear por máscara de energia. Arco elétrico | Blender (B) | Checar histograma e contorno do rosto
`/particlephysics` | steps 1…32 → 8 | Integrar velocidade e gravidade para detritos. Faíscas no piso | Blender (B) | Duplicar passos e medir desvio menor que um raio
`/gravitationalensing` | radius 2…80 → 18 | Curvar UV por distância ao centro para simular lente. Desvio de estrelas | Blender (B) | Comparar grade externa e exigir deslocamento abaixo de 1 px fora da máscara
`/blackholevfx` | radius 2…40 → 15 | Combinar oclusão central com disco emissivo. Disco de acreção | Blender (B) | Inspecionar núcleo sem vazamento de luz
`/spatialdistortion` | px 1…64 → 6 | Deslocar coordenadas por ruído para ondulação. Calor acima do chão | Blender (B) | Inspecionar bordas e ausência de buracos
`/realityshatter` | pieces 2…200 → 32 | Fraturar placas e animar massas por impulso. Vidro suspenso | Blender (B) | Conferir interpenetração no contato e semente fixa
`/shockwave` | frames 2…96 → 12 | Expandir anel de refração a partir do impacto. Onda no ar | Blender (B) | Medir raio crescente quadro a quadro
`/dimensionalportal` | feather 0…32 → 3 | Combinar segunda cena com máscara rastreada. Janela no muro | Resolve Fusion (B) | Medir deriva dos quatro cantos até 2 px
`/energyaura` | px 1…48 → 9 | Dilatar silhueta e subtrair interior para halo. Aura em contraluz | Blender (B) | Alternar passe e verificar olhos sem alteração
`/cinematicmotion` | zoom 1…20 → 6 | Aproximar câmera virtual por recorte central progressivo. Aproximação sobre arte | FFmpeg (A) | Verificar escala final e alvo dentro do corte
`/speedramping` | percent 50…200 → 125 | Aplicar velocidade constante por segmento e ajustar áudio. Acelerar perseguição | FFmpeg (A) | Medir duração original vezes 100 dividida pelo percentual
`/animecompositing` | opacity 1…100 → 90 | Compor desenho sobre fundo com alfa convertido uma vez. Fumaça sobre tinta | Blender (B) | Alternar fundo branco e preto sem borda clara
`/characterconsistency` | stride 1…12 → 3 | Conferir traços e figurino contra folha de modelo. Giro de cabeça | Krita (A) | Marcar toda mudança de acessórios por amostra
`/temporalconsistency` | stride 1…8 → 1 | Inspecionar diferenças entre quadros após compensar câmera. Pan sobre multidão | OpenCV (A) | Separar cortes e revisar saltos superiores a 2 px no fundo
`/motiontransfer` | strength 1…100 → 80 | Aplicar trajetória de pose a esqueleto alvo. Passada lateral | Blender (B) | Comparar contato com guia até 1 quadro de erro
`/rigging` | bones 1…8 → 4 | Ajustar pesos das juntas para deformação articulada. Teste de flexão | Blender (B) | Checar soma dos pesos igual a 1 e poses extremas
`/frameinterpolation` | fps 24…60 → 48 | Estimar movimento para inserir quadros em um plano. Suavizar travelling | FFmpeg (A) | Rever mãos em cinco quadros e medir fps final
`/volumetriclighting` | samples 4…256 → 64 | Integrar espalhamento para desenhar fachos de luz. Feixe na neblina | Blender Cycles (B) | Comparar com dobro de amostras em região escura
`/sounddesign` | lufs -24…-12 → -18 | Normalizar loudness integrado da trilha com limite de pico. Prévia de mix | FFmpeg (A) | Medir LUFS e pico verdadeiro após codificação
`/antiflicker` | window 2…12 → 5 | Filtrar variação temporal de luminância em plano contínuo. Fundo oscilante | FFmpeg (A) | Comparar salto máximo de luminância em região fixa
`/antighosting` | stride 1…5 → 1 | Identificar dupla exposição antes de refazer a interpolação. Mão contra céu | Resolve (B) | Inspecionar a 200% e recusar borda dupla nova
`/identitypreservation` | anchors 2…12 → 5 | Fixar âncoras de identidade por plano. Perfil ao vento | Krita + ComfyUI (C) | Contar âncoras preservadas após oclusão
`/zeroailook` | stride 1…4 → 1 | Revisar anatomia, textura e ritmo contra a intenção artística. Revisão final | Krita + Resolve (B) | Registrar zero trocas indevidas e conferir em tempo real

## Especializações / Skill routes

- [Anime Motion Director](../skills/motion-design/SKILL.md) — `/sakuga`. Check planted feet against the exposure sheet before adding inbetweens.
- [Manga Animation Engine](../skills/canvas-2d-graphics/SKILL.md) — `/mangaanimation`. Rebuild hidden backgrounds and inspect both ends of a layered panel move.
- [Cinematic VFX Supervisor](../skills/shader-development/SKILL.md) — `/energyvfx`. Composite emission in linear light and test opaque holdouts.
- [Particle Physics Designer](../skills/particle-systems/SKILL.md) — `/particlephysics`. Double substeps and compare the first contact to the particle radius.
- [Character Consistency Engine](../skills/image-brief/SKILL.md) — `/characterconsistency`. Check asymmetry and wardrobe against matched turnaround angles.
- [Camera Motion Director](../skills/threejs-engineering/SKILL.md) — `/cinematicmotion`. Pair focal length with camera distance and measure subject size.
- [Generative Video Engineer](../skills/model-routing/SKILL.md) — `/motiontransfer`. Gate batch generation on model rights, memory and foot contact timing.
- [Motion Graphics Designer](../skills/gsap-motion/SKILL.md) — `/animecompositing`. Align title cues to beats and check contrast after compositing.
- [Professional Sound Designer](../skills/game-audio-design/SKILL.md) — `/sounddesign`. Align impacts by sample and check true peak after encoding.
- [Temporal Quality Inspector](../skills/visual-regression/SKILL.md) — `/antiflicker`. Compare peak luma jumps in a static crop, excluding intentional flashes.
- [Video Restoration Engine](../skills/video-transcoding/SKILL.md) — `/antighosting`. Inspect five adjacent frames at double size before upscaling.
- [Zero AI Look Supervisor](../skills/visual-benchmarking/SKILL.md) — `/zeroailook`. Reject identity drift across occlusions and require human playback review.
- [Automated Video Editor](../skills/educational-video/SKILL.md) — `/speedramping`. Map source to output times and check final sync within one frame.
- [Prompt Engineering Director](../skills/prompt-engineering/SKILL.md) — `/identitypreservation`. Hold seed and reference fixed while changing one prompt attribute.

## Técnicas / Technique vocabulary

Vocabulário para seleção humana. Technique names describe planning options, not installed models.

### Generative

Image-to-Video, Text-to-Video, Video-to-Video, Manga Animation, Manga Panel Animation, Sakuga Animation, 2.5D Parallax, 3D Camera Projection, Character Rigging, Pose Estimation, Motion Transfer, Motion Retargeting, Frame Interpolation, Temporal Consistency, Character Consistency, Lip Sync, Facial Animation, Optical Flow.

### VFX

Impact Frames, Energy VFX, Particle Simulation, Particle Physics, Shockwave Distortion, Gravitational Lensing, Black Hole VFX, Spatial Distortion, Reality Shatter, Dimensional Portal, Energy Aura, Lightning Simulation, Fluid Simulation, Smoke Simulation, Volumetric Lighting, Destruction Simulation, Chromatic Aberration, Displacement Mapping, Procedural VFX, Light Trails, Time Freeze, Time Remapping.

### Motion

Cinematic Camera Shake, Speed Ramping, Motion Blur, Radial Blur, Glow & Bloom, Dynamic Camera Movement, Camera Tracking, Dolly Zoom, Anamorphic Cinematography, Cinematic Composition, Match Cut, Seamless Transition, Beat Synchronization, Kinetic Typography, Y2K Motion Design, Multi-layer Compositing, Anime Compositing, Sound Design, Cinematic Color Grading.

### Finishing

Zero AI Look, Identity Preservation, Natural Skin Texture, Anti-Flicker, Anti-Ghosting, Artifact Removal, Anatomical Consistency, Temporal Stabilization, Video Upscaling, Super Resolution, Edge Preservation, Professional Film Grain, Detail Restoration.
