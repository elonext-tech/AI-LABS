"""ELONEXT ANIME MOTION & VFX ENGINE — ULTRA. Offline shot planner and preview."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

TECHNIQUES = {
    "Generative": [
        "Image-to-Video",
        "Text-to-Video",
        "Video-to-Video",
        "Manga Animation",
        "Manga Panel Animation",
        "Sakuga Animation",
        "2.5D Parallax",
        "3D Camera Projection",
        "Character Rigging",
        "Pose Estimation",
        "Motion Transfer",
        "Motion Retargeting",
        "Frame Interpolation",
        "Temporal Consistency",
        "Character Consistency",
        "Lip Sync",
        "Facial Animation",
        "Optical Flow"
    ],
    "VFX": [
        "Impact Frames",
        "Energy VFX",
        "Particle Simulation",
        "Particle Physics",
        "Shockwave Distortion",
        "Gravitational Lensing",
        "Black Hole VFX",
        "Spatial Distortion",
        "Reality Shatter",
        "Dimensional Portal",
        "Energy Aura",
        "Lightning Simulation",
        "Fluid Simulation",
        "Smoke Simulation",
        "Volumetric Lighting",
        "Destruction Simulation",
        "Chromatic Aberration",
        "Displacement Mapping",
        "Procedural VFX",
        "Light Trails",
        "Time Freeze",
        "Time Remapping"
    ],
    "Motion": [
        "Cinematic Camera Shake",
        "Speed Ramping",
        "Motion Blur",
        "Radial Blur",
        "Glow & Bloom",
        "Dynamic Camera Movement",
        "Camera Tracking",
        "Dolly Zoom",
        "Anamorphic Cinematography",
        "Cinematic Composition",
        "Match Cut",
        "Seamless Transition",
        "Beat Synchronization",
        "Kinetic Typography",
        "Y2K Motion Design",
        "Multi-layer Compositing",
        "Anime Compositing",
        "Sound Design",
        "Cinematic Color Grading"
    ],
    "Finishing": [
        "Zero AI Look",
        "Identity Preservation",
        "Natural Skin Texture",
        "Anti-Flicker",
        "Anti-Ghosting",
        "Artifact Removal",
        "Anatomical Consistency",
        "Temporal Stabilization",
        "Video Upscaling",
        "Super Resolution",
        "Edge Preservation",
        "Professional Film Grain",
        "Detail Restoration"
    ]
}

COMMANDS = {
    "/mangaanimation": {
        "skill": "canvas-2d-graphics",
        "profile": "Manga Animation Engine",
        "purpose": "Deslocar planos recortados para dar profundidade",
        "parameter": "px",
        "min": 1,
        "max": 96,
        "default": 24,
        "tool": "Krita + Blender",
        "hardware": "B",
        "requires": "PNG com alfa",
        "limit": "revela fundo ausente",
        "example": "Deslize de painel",
        "check": "Conferir 4 cantos nos extremos sem lacunas"
    },
    "/sakuga": {
        "skill": "motion-design",
        "profile": "Anime Motion Director",
        "purpose": "Alternar poses mantidas e desenhos únicos para acentuar o golpe",
        "parameter": "hold",
        "min": 1,
        "max": 4,
        "default": 2,
        "tool": "Grease Pencil",
        "hardware": "B",
        "requires": "folha de exposição",
        "limit": "cadência não corrige anatomia",
        "example": "Corrida em dois",
        "check": "Contar desenhos por pose e conferir apoio dos pés"
    },
    "/impactframes": {
        "skill": "motion-design",
        "profile": "Anime Motion Director",
        "purpose": "Reduzir saturação no quadro de contato para pontuar a ação",
        "parameter": "frame",
        "min": 0,
        "max": 239,
        "default": 8,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "hue",
        "limit": "não usar em sequência de flashes",
        "example": "Contato em 8",
        "check": "Comparar quadros vizinhos e verificar um único acento"
    },
    "/energyvfx": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Somar emissão linear por máscara de energia",
        "parameter": "stops",
        "min": 1,
        "max": 4,
        "default": 2,
        "tool": "Blender",
        "hardware": "B",
        "requires": "passe emissivo",
        "limit": "recorte de altas luzes",
        "example": "Arco elétrico",
        "check": "Checar histograma e contorno do rosto"
    },
    "/particlephysics": {
        "skill": "particle-systems",
        "profile": "Particle Physics Designer",
        "purpose": "Integrar velocidade e gravidade para detritos",
        "parameter": "steps",
        "min": 1,
        "max": 32,
        "default": 8,
        "tool": "Blender",
        "hardware": "B",
        "requires": "colisor e escala",
        "limit": "custo por subpasso",
        "example": "Faíscas no piso",
        "check": "Duplicar passos e medir desvio menor que um raio"
    },
    "/gravitationalensing": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Curvar UV por distância ao centro para simular lente",
        "parameter": "radius",
        "min": 2,
        "max": 80,
        "default": 18,
        "tool": "Blender",
        "hardware": "B",
        "requires": "mapa vetorial",
        "limit": "aproximação artística",
        "example": "Desvio de estrelas",
        "check": "Comparar grade externa e exigir deslocamento abaixo de 1 px fora da máscara"
    },
    "/blackholevfx": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Combinar oclusão central com disco emissivo",
        "parameter": "radius",
        "min": 2,
        "max": 40,
        "default": 15,
        "tool": "Blender",
        "hardware": "B",
        "requires": "máscara circular",
        "limit": "sem cálculo relativístico",
        "example": "Disco de acreção",
        "check": "Inspecionar núcleo sem vazamento de luz"
    },
    "/spatialdistortion": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Deslocar coordenadas por ruído para ondulação",
        "parameter": "px",
        "min": 1,
        "max": 64,
        "default": 6,
        "tool": "Blender",
        "hardware": "B",
        "requires": "ruído animado",
        "limit": "requer margem",
        "example": "Calor acima do chão",
        "check": "Inspecionar bordas e ausência de buracos"
    },
    "/realityshatter": {
        "skill": "particle-systems",
        "profile": "Particle Physics Designer",
        "purpose": "Fraturar placas e animar massas por impulso",
        "parameter": "pieces",
        "min": 2,
        "max": 200,
        "default": 32,
        "tool": "Blender",
        "hardware": "B",
        "requires": "malha fechada",
        "limit": "colisões caras",
        "example": "Vidro suspenso",
        "check": "Conferir interpenetração no contato e semente fixa"
    },
    "/shockwave": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Expandir anel de refração a partir do impacto",
        "parameter": "frames",
        "min": 2,
        "max": 96,
        "default": 12,
        "tool": "Blender",
        "hardware": "B",
        "requires": "gradiente radial",
        "limit": "dobra UV",
        "example": "Onda no ar",
        "check": "Medir raio crescente quadro a quadro"
    },
    "/dimensionalportal": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Combinar segunda cena com máscara rastreada",
        "parameter": "feather",
        "min": 0,
        "max": 32,
        "default": 3,
        "tool": "Resolve Fusion",
        "hardware": "B",
        "requires": "duas cenas",
        "limit": "paralaxe incompatível",
        "example": "Janela no muro",
        "check": "Medir deriva dos quatro cantos até 2 px"
    },
    "/energyaura": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Dilatar silhueta e subtrair interior para halo",
        "parameter": "px",
        "min": 1,
        "max": 48,
        "default": 9,
        "tool": "Blender",
        "hardware": "B",
        "requires": "alfa limpo",
        "limit": "vibra com recorte ruim",
        "example": "Aura em contraluz",
        "check": "Alternar passe e verificar olhos sem alteração"
    },
    "/cinematicmotion": {
        "skill": "threejs-engineering",
        "profile": "Camera Motion Director",
        "purpose": "Aproximar câmera virtual por recorte central progressivo",
        "parameter": "zoom",
        "min": 1,
        "max": 20,
        "default": 6,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "zoompan",
        "limit": "prévia 2D sem paralaxe",
        "example": "Aproximação sobre arte",
        "check": "Verificar escala final e alvo dentro do corte"
    },
    "/speedramping": {
        "skill": "educational-video",
        "profile": "Automated Video Editor",
        "purpose": "Aplicar velocidade constante por segmento e ajustar áudio",
        "parameter": "percent",
        "min": 50,
        "max": 200,
        "default": 125,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "setpts e atempo",
        "limit": "rampa contínua exige montagem de segmentos",
        "example": "Acelerar perseguição",
        "check": "Medir duração original vezes 100 dividida pelo percentual"
    },
    "/animecompositing": {
        "skill": "gsap-motion",
        "profile": "Motion Graphics Designer",
        "purpose": "Compor desenho sobre fundo com alfa convertido uma vez",
        "parameter": "opacity",
        "min": 1,
        "max": 100,
        "default": 90,
        "tool": "Blender",
        "hardware": "B",
        "requires": "passes RGBA",
        "limit": "franjas de alfa",
        "example": "Fumaça sobre tinta",
        "check": "Alternar fundo branco e preto sem borda clara"
    },
    "/characterconsistency": {
        "skill": "image-brief",
        "profile": "Character Consistency Engine",
        "purpose": "Conferir traços e figurino contra folha de modelo",
        "parameter": "stride",
        "min": 1,
        "max": 12,
        "default": 3,
        "tool": "Krita",
        "hardware": "A",
        "requires": "poses aprovadas",
        "limit": "oclusões exigem revisão manual",
        "example": "Giro de cabeça",
        "check": "Marcar toda mudança de acessórios por amostra"
    },
    "/temporalconsistency": {
        "skill": "visual-regression",
        "profile": "Temporal Quality Inspector",
        "purpose": "Inspecionar diferenças entre quadros após compensar câmera",
        "parameter": "stride",
        "min": 1,
        "max": 8,
        "default": 1,
        "tool": "OpenCV",
        "hardware": "A",
        "requires": "pontos rastreáveis",
        "limit": "cortes invalidam fluxo",
        "example": "Pan sobre multidão",
        "check": "Separar cortes e revisar saltos superiores a 2 px no fundo"
    },
    "/motiontransfer": {
        "skill": "model-routing",
        "profile": "Generative Video Engineer",
        "purpose": "Aplicar trajetória de pose a esqueleto alvo",
        "parameter": "strength",
        "min": 1,
        "max": 100,
        "default": 80,
        "tool": "Blender",
        "hardware": "B",
        "requires": "juntas mapeadas",
        "limit": "proporções diferentes",
        "example": "Passada lateral",
        "check": "Comparar contato com guia até 1 quadro de erro"
    },
    "/rigging": {
        "skill": "image-brief",
        "profile": "Character Consistency Engine",
        "purpose": "Ajustar pesos das juntas para deformação articulada",
        "parameter": "bones",
        "min": 1,
        "max": 8,
        "default": 4,
        "tool": "Blender",
        "hardware": "B",
        "requires": "malha e armadura",
        "limit": "dobras no cotovelo",
        "example": "Teste de flexão",
        "check": "Checar soma dos pesos igual a 1 e poses extremas"
    },
    "/frameinterpolation": {
        "skill": "visual-regression",
        "profile": "Temporal Quality Inspector",
        "purpose": "Estimar movimento para inserir quadros em um plano",
        "parameter": "fps",
        "min": 24,
        "max": 60,
        "default": 48,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "minterpolate",
        "limit": "falha em cortes e oclusões",
        "example": "Suavizar travelling",
        "check": "Rever mãos em cinco quadros e medir fps final"
    },
    "/volumetriclighting": {
        "skill": "shader-development",
        "profile": "Cinematic VFX Supervisor",
        "purpose": "Integrar espalhamento para desenhar fachos de luz",
        "parameter": "samples",
        "min": 4,
        "max": 256,
        "default": 64,
        "tool": "Blender Cycles",
        "hardware": "B",
        "requires": "volume e luz",
        "limit": "ruído de amostragem",
        "example": "Feixe na neblina",
        "check": "Comparar com dobro de amostras em região escura"
    },
    "/sounddesign": {
        "skill": "game-audio-design",
        "profile": "Professional Sound Designer",
        "purpose": "Normalizar loudness integrado da trilha com limite de pico",
        "parameter": "lufs",
        "min": -24,
        "max": -12,
        "default": -18,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "áudio e loudnorm",
        "limit": "um passe não garante alvo",
        "example": "Prévia de mix",
        "check": "Medir LUFS e pico verdadeiro após codificação"
    },
    "/antiflicker": {
        "skill": "visual-regression",
        "profile": "Temporal Quality Inspector",
        "purpose": "Filtrar variação temporal de luminância em plano contínuo",
        "parameter": "window",
        "min": 2,
        "max": 12,
        "default": 5,
        "tool": "FFmpeg",
        "hardware": "A",
        "requires": "deflicker",
        "limit": "pode suavizar pulsos desejados",
        "example": "Fundo oscilante",
        "check": "Comparar salto máximo de luminância em região fixa"
    },
    "/antighosting": {
        "skill": "video-transcoding",
        "profile": "Video Restoration Engine",
        "purpose": "Identificar dupla exposição antes de refazer a interpolação",
        "parameter": "stride",
        "min": 1,
        "max": 5,
        "default": 1,
        "tool": "Resolve",
        "hardware": "B",
        "requires": "originais",
        "limit": "sem recuperação garantida",
        "example": "Mão contra céu",
        "check": "Inspecionar a 200% e recusar borda dupla nova"
    },
    "/identitypreservation": {
        "skill": "prompt-engineering",
        "profile": "Prompt Engineering Director",
        "purpose": "Fixar âncoras de identidade por plano",
        "parameter": "anchors",
        "min": 2,
        "max": 12,
        "default": 5,
        "tool": "Krita + ComfyUI",
        "hardware": "C",
        "requires": "referências autorizadas",
        "limit": "condicionamento pode desviar",
        "example": "Perfil ao vento",
        "check": "Contar âncoras preservadas após oclusão"
    },
    "/zeroailook": {
        "skill": "visual-benchmarking",
        "profile": "Zero AI Look Supervisor",
        "purpose": "Revisar anatomia, textura e ritmo contra a intenção artística",
        "parameter": "stride",
        "min": 1,
        "max": 4,
        "default": 1,
        "tool": "Krita + Resolve",
        "hardware": "B",
        "requires": "referência e montagem",
        "limit": "requer julgamento humano",
        "example": "Revisão final",
        "check": "Registrar zero trocas indevidas e conferir em tempo real"
    }
}

STAGES = (
    "Referência e direitos", "Técnica e intenção", "Movimento e enquadramento",
    "Storyboard com tempos", "Máscaras e fundo", "Animação do plano",
    "Efeitos", "Composição e oclusão", "Sincronização sonora",
    "Cor e espaço de exibição", "Estabilidade temporal", "Reparo de artefatos",
    "Zero AI Look e aprovação humana", "Exportação do master",
)
HARDWARE = {"A": "CPU local, 720p proxy", "B": "Estação gráfica, GPU recomendada",
            "C": "GPU conforme pesos e resolução, verificar VRAM antes da geração"}
FILTERS = {"/impactframes": "hue", "/cinematicmotion": "zoompan",
           "/speedramping": "setpts", "/frameinterpolation": "minterpolate",
           "/antiflicker": "deflicker", "/sounddesign": "loudnorm"}


def run(args):
    result = subprocess.run(args, capture_output=True, timeout=120, check=False)
    if result.returncode:
        raise ValueError(f"{Path(args[0]).name} failed ({result.returncode})")
    return result.stdout.decode("utf-8")


def probe(path):
    # Force a known demuxer. Do not follow playlists, URLs or external tracks.
    fmt = {".png": "png_pipe", ".jpg": "jpeg_pipe", ".jpeg": "jpeg_pipe",
           ".mp4": "mov", ".mov": "mov", ".webm": "matroska", ".mkv": "matroska"}
    kind = fmt.get(path.suffix.lower())
    if not kind or not path.is_file() or path.stat().st_size > 512 * 1024**2:
        raise ValueError("Expected a local image or clip up to 512 MiB")
    source = ["-protocol_whitelist", "file", "-f", kind, "-i", str(path.resolve())]
    data = json.loads(run(["ffprobe", "-v", "error", "-show_entries",
                           "stream=codec_type,width,height,avg_frame_rate,duration:format=duration",
                           "-of", "json", *source]))
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), {})
    if not (0 < video.get("width", 0) <= 8192 and 0 < video.get("height", 0) <= 8192):
        raise ValueError("Invalid or oversized frame")
    still = kind.endswith("_pipe")
    duration = 3.0 if still else float(data["format"].get("duration", 0))
    if not 0 < duration < 86400:
        raise ValueError("Missing or invalid duration")
    return source, dict(video, still=still, video_seconds=float(video.get("duration", duration)), duration=duration, seconds=min(duration, 10),
                        audio=any(s["codec_type"] == "audio" for s in data["streams"]))


def plan(command, value=None, path=None):
    spec = COMMANDS[command]
    n = spec["default"] if value is None else value
    if type(n) is not int or not spec["min"] <= n <= spec["max"]:
        raise ValueError(f'{spec["parameter"]}: {spec["min"]}..{spec["max"]}')
    report = dict(command=command, instructions=spec, value=n, hardware=HARDWARE[spec["hardware"]],
                  stages=[dict(step=i, task=t, status="pending") for i, t in enumerate(STAGES, 1)],
                  preview="manual", tools={t: bool(shutil.which(t)) for t in ("ffprobe", "ffmpeg", "blender")})
    if not path or not report["tools"]["ffprobe"]:
        report["reason"] = "Input and ffprobe required for inspection"
        return report
    _, info = probe(path)
    report["source"] = info
    if command == "/frameinterpolation":
        from fractions import Fraction
        rate = info.get("avg_frame_rate", "0/0")
        if rate != "0/0" and Fraction(rate) >= n:
            report["reason"] = "Target fps must exceed source fps"
            return report
    report["stages"][0]["metadata"] = "inspected, rights pending"
    report["storyboard"] = [{"at": round(info["seconds"] * r, 3), "cue": cue}
                            for r, cue in [(0, "pose"), (.5, "action"), (.9, "settle")]]
    if not report["tools"]["ffmpeg"] or command not in FILTERS:
        report["reason"] = "Use the documented manual workflow"
    elif info["still"] and command != "/cinematicmotion":
        report["reason"] = "Animate layers first or use /cinematicmotion for framing"
    elif command == "/sounddesign" and not info["audio"]:
        report["reason"] = "No audio track"
    elif command == "/frameinterpolation" and info["seconds"] < .25:
        report["reason"] = "Clip too short for interpolation"
    else:
        filters = run(["ffmpeg", "-hide_banner", "-filters"])
        names = {line.split()[1] for line in filters.splitlines() if len(line.split()) >= 2}
        required = {FILTERS[command], "scale", "setsar", "fps", "format", "pad"}
        if command == "/frameinterpolation":
            required.add("tpad")
        if command == "/speedramping" and info["audio"]:
            required.add("atempo")
        codecs = run(["ffmpeg", "-hide_banner", "-encoders"])
        encoders = {line.split()[1] for line in codecs.splitlines() if len(line.split()) >= 2}
        needed = {"mpeg4", "aac"} if info["audio"] else {"mpeg4"}
        if not needed <= encoders:
            report["reason"] = "Missing encoders: " + ", ".join(sorted(needed - encoders))
        elif required <= names:
            report["preview"] = "ready"
        else:
            report["reason"] = "Missing filters: " + ", ".join(sorted(required - names))
    return report


def inspect_motion(report, path):
    """Measure changes, not semantics. A cut or flash can resemble motion."""
    if not path or "source" not in report or not report["tools"]["ffmpeg"]:
        raise ValueError("Inspection requires local media, ffmpeg and ffprobe")
    source, info = probe(path)
    vf = ("scale=160:90:force_original_aspect_ratio=decrease:force_divisible_by=2,"
          "format=yuv420p,signalstats,metadata=mode=print:file=-")
    raw = run(["ffmpeg", "-nostdin", "-v", "error", "-t", str(info["seconds"]),
               *source, "-an", "-vf", vf, "-frames:v", "600", "-f", "null", "-"])
    samples = []
    for line in raw.splitlines():
        if line.startswith("frame:"):
            samples.append({"time": float(line.split("pts_time:")[1].strip())})
        elif line.startswith(("lavfi.signalstats.YAVG=", "lavfi.signalstats.YDIF=")):
            key, value = line.split("=")
            samples[-1][key.split(".")[-1]] = float(value)
    if not samples:
        raise ValueError("No decoded frames")
    peak = max(samples, key=lambda sample: sample["YDIF"])
    report["analysis"] = dict(frames=len(samples), peak_change=peak,
                              luma_range=[fn(s["YAVG"] for s in samples) for fn in (min, max)],
                              aspect=round(info["width"] / info["height"], 3))
    if 0 < peak["time"] < report["storyboard"][-1]["at"]:
        report["storyboard"][1].update(at=peak["time"], cue="review change")
    report["stages"][2]["measurement"] = "luma differences only"


def render(report, path, output):
    if report["preview"] != "ready":
        raise ValueError(report["reason"])
    if output.suffix.lower() != ".mp4" or output.exists():
        raise ValueError("Use a new .mp4 file")
    source, info = probe(path)
    command, n = report["command"], report["value"]
    seconds = info["seconds"]
    fps = n if command == "/frameinterpolation" else 24
    w, h = (1280, 720) if info["width"] >= info["height"] else (720, 1280)
    vf = [f"scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2",
          f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2", "setsar=1", "format=yuv420p"]
    af = []
    if command == "/frameinterpolation":
        # Supply lookahead at EOF, then cap the output at the original duration.
        vf += ["tpad=stop_mode=clone:stop=3", f"minterpolate=fps={fps}"]
    else:
        vf += ["fps=24"]
    if command == "/speedramping":
        seconds *= 100 / n
        vf += [f"setpts=(PTS-STARTPTS)*100/{n}", "fps=24"]
        if info["audio"]:
            af.append(f"atempo={n/100}")
    elif command == "/impactframes":
        if n >= int(seconds * fps):
            raise ValueError("Impact outside preview")
        vf.append(f"hue=s=0:enable='eq(n,{n})'")
    elif command == "/cinematicmotion":
        vf.append(f"zoompan=z='1+{n/100}*on/{max(1,round(seconds*fps)-1)}':"
                  f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={w}x{h}:fps=24")
    elif command == "/antiflicker":
        vf.append(f"deflicker=size={n}")
    elif command == "/sounddesign":
        af.append(f"loudnorm=I={n}:TP=-1.5:LRA=11")
    args = ["ffmpeg", "-nostdin", "-v", "error", "-n"]
    if info["still"]:
        args += ["-stream_loop", "-1"]
    args += ["-t", str(info["seconds"]), *source, "-map", "0:v:0", "-map", "0:a:0?",
             "-map_metadata", "-1", "-map_chapters", "-1", "-vf", ",".join(vf),
             "-c:v", "mpeg4", "-q:v", "3", "-c:a", "aac", "-ar", "48000", "-t", str(seconds)]
    if af:
        args += ["-af", ",".join(af)]
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        tmp = Path(folder) / "preview.mp4"
        run([*args, str(tmp)])
        _, result = probe(tmp)
        if ((result["width"], result["height"]) != (w, h) or result["audio"] != info["audio"]
                or abs(result["duration"] - seconds) > .25
                or abs(result["video_seconds"] - seconds) > 1.1 / fps):
            raise ValueError("Preview failed stream or duration checks")
        os.link(tmp, output)
    report.update(preview="rendered", output=result, approval="pending human review")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs="?", choices=sorted(COMMANDS))
    parser.add_argument("--value", type=int)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--preview", type=Path)
    parser.add_argument("--inspect", action="store_true")
    parser.add_argument("--techniques", action="store_true")
    args = parser.parse_args()
    try:
        if args.command:
            result = plan(args.command, args.value, args.input)
            if args.inspect:
                inspect_motion(result, args.input)
            if args.preview:
                render(result, args.input, args.preview)
        elif args.inspect or args.preview or args.input or args.value is not None:
            parser.error("Select a command")
        else:
            result = TECHNIQUES if args.techniques else COMMANDS
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
