# Ferramentas e direitos / Tool and rights matrix

[Comandos internos / Internal commands](anime-motion.md)

Somente FFmpeg e FFprobe são executados pelo módulo. Os outros caminhos são opções para o operador. A indicação de hardware é de planejamento, exceto quando há configuração específica citada. Código, pesos, dados, mídia, codecs e uso comercial têm termos distintos. Fixe a versão, guarde a licença e confira memória livre, espaço de cache e termos de distribuição antes de instalar. Um modelo local não exige API depois de obter todas as dependências e pesos.

Only FFmpeg and FFprobe are invoked. Other rows are operator options, not bundled integrations. Local means offline after provisioning. Software licenses do not grant rights to weights, media, likenesses or patents. Check the exact release and target GPU before buying or downloading. Links lead to primary sources.

## Sem assinatura obrigatória / Free local software

Ferramenta e fonte | Licença e escopo | Caminho e máquina
---|---|---
[FFmpeg](https://ffmpeg.org/legal.html) | LGPL 2.1+ ou GPL conforme compilação, conferir codecs | CLI e FFprobe em CPU, verificar filtros, MPEG-4 e AAC. Motor de prévias
[Blender](https://developer.blender.org/docs/license/) | GPL, aplicação local | [Python e bpy](https://docs.blender.org/api/main/info_advanced_blender_as_bpy.html), Grease Pencil, simulação, Cycles. CPU para render, GPU compatível para viewport
[OpenCV](https://opencv.org/license/) | Apache 2.0 desde 4.5.0 | Python ou C++, fluxo óptico e tracking em CPU. Conferir suporte CUDA no build
[PyTorch](https://pytorch.org/get-started/locally/) | [BSD de três cláusulas](https://github.com/pytorch/pytorch/blob/main/LICENSE), componentes adicionais separados | Python, CPU para testes, CUDA ou ROCm conforme plataforma e modelo
[ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL 3.0, nós externos e checkpoints separados | Python, CPU possível com alto custo de tempo, GPU preferida. [Servidor local](https://docs.comfy.org/development/comfyui-server/comms_routes), revisar nós antes de enfileirar workflows
[RIFE](https://github.com/hzwer/ECCV2022-RIFE) | MIT para código, conferir checkpoint | inferência Python para interpolação, GPU CUDA recomendada. Separar cortes antes
[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD 3-Clause, conferir pesos e dependências | Python ou executável NCNN Vulkan, dividir em blocos conforme memória e revisar emendas
[SAM 2](https://github.com/facebookresearch/sam2) | Apache 2.0 para código e checkpoints oficiais, componentes separados | preditor Python de máscaras por vídeo, PyTorch e GPU CUDA recomendada. Revisar oclusões

## Pesos disponíveis com condições por versão / Local models with version-specific terms

Modelo | Direitos e limites | Caminho e hardware
---|---|---
[Wan 2.2](https://github.com/Wan-Video/Wan2.2) | Apache 2.0 no repositório, verificar variante | geração por texto ou imagem, Python. TI2V-5B documenta 24 GB de VRAM com offload. Não generalizar para A14B
[HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | [Tencent Community](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/LICENSE), restrições territoriais e comerciais | inferência Python, configuração com offload a partir de 14 GB de VRAM, exige RAM de host
[LTX-Video](https://github.com/Lightricks/LTX-Video) | código e pesos separados, algumas versões OpenRAIL-M | Python, GPU e memória dependentes da resolução, número de quadros e variante destilada
[LTX-2 e 2.5](https://github.com/Lightricks/LTX-2) | alternativa mais recente com áudio e vídeo, [termos comerciais por receita](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x) | pipelines Python, configurações de baixa VRAM e offload específicas. Testar um plano antes de escolher
[AnimateDiff](https://github.com/guoyww/AnimateDiff) | código Apache 2.0, módulos e base separados | Python, GPU CUDA, casar versão de Stable Diffusion com módulo temporal
[ControlNet](https://github.com/lllyasviel/ControlNet) | código MIT, termos dos pesos e da base aplicáveis | controle por pose ou bordas, Python, [modo de memória reduzida](https://github.com/lllyasviel/ControlNet/blob/main/docs/low_vram.md) do projeto original em GPUs de 6 a 8 GB
[IP-Adapter](https://github.com/tencent-ailab/IP-Adapter) | Apache 2.0 no código, FaceID tem restrições comerciais | Python e Diffusers, GPU dimensionada pela base, encoder e adaptador. Referência não garante identidade
[LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | código MIT, modelos InsightFace podem restringir uso a pesquisa não comercial | Python e GPU recomendada. Usar apenas rostos autorizados e verificar direitos do detector

## Gratuitos com limites / Limited free tiers

Produto | Condições | Operação
---|---|---
[CapCut](https://www.capcut.com/resource/capcut-desktop-download) | proprietário, recursos Pro e ativos licenciados | edição manual em desktop ou celular, Windows 10 x64 no guia citado. Intercâmbio por arquivo, sem presumir API
[Alight Motion](https://support.alightmotion.com/hc/en-us/articles/10537455340177-Minimum-requirements-to-install-Alight-Motion) | proprietário, marca na edição gratuita e assinatura | composição por camadas no celular, guia Android indica 1,5 GB de RAM no mínimo. Exportação manual
[DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) | edição gratuita e Studio paga, conferir [matriz de scripting](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) | montagem, Fusion e cor em estação com GPU. Confirmar edição antes de planejar Python ou Lua externos

## Pagos ou por créditos / Subscription or metered services

Produto | Contrato | Operação
---|---|---
[After Effects](https://helpx.adobe.com/after-effects/desktop/automate-in-after-effects/automate-animation/scripts.html) | proprietário, assinatura | scripts JSX e render local em estação Windows ou macOS, prever RAM e cache de disco
[Kling AI](https://app.klingai.com/) | serviço proprietário, créditos e contrato de desenvolvedor separados | navegador com rede, computação remota. Verificar acesso à plataforma antes de especificar endpoint
[Hailuo AI](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) | plataforma MiniMax, API comercial com conta e cotas | criação assíncrona de tarefa de vídeo via HTTP e consulta de resultado, rede e autorização para envio
[Runway](https://docs.dev.runwayml.com/guides/using-the-api/) | API por créditos, separada do plano do editor | SDK ou HTTP, tarefa remota e acompanhamento de estado. Exige conexão e gestão segura de credenciais

Para orçamento zero, comece com desenho em camadas, animação manual no Blender e prévia FFmpeg. Compare modelos locais em plano autorizado idêntico, registrando tempo por quadro, pico de VRAM, estabilidade, licença e retrabalho. Não há vencedor universal.
