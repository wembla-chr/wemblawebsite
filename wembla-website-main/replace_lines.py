with open("noticias.html", "r") as f:
    lines = f.readlines()

new_html = """<header class="relative pt-32 pb-16 lg:pt-40 lg:pb-24 overflow-hidden mesh-bg">
<div class="absolute inset-0 glow-spotlight pointer-events-none"></div>
<div class="container mx-auto px-6 relative z-10 text-center">
    <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 border border-primary/20 text-primary text-xs font-bold tracking-[0.2em] uppercase mb-6">
        <span class="relative flex h-2 w-2">
        <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary opacity-75"></span>
        <span class="relative inline-flex rounded-full h-2 w-2 bg-primary"></span>
        </span>
        Centro de Información
    </div>
    <h1 class="text-4xl md:text-6xl font-bold leading-tight tracking-tight mb-6 text-slate-900 dark:text-white">
        Noticias y <span class="text-transparent bg-clip-text bg-gradient-to-r from-primary to-cyan-500">Novedades</span>
    </h1>
    <p class="max-w-2xl mx-auto text-slate-600 dark:text-slate-400 text-lg mb-8 leading-relaxed">
        Descubre las últimas tendencias en IA, automatización y cómo nuestras soluciones están transformando organizaciones.
    </p>
</div>
<div class="absolute -bottom-20 left-1/2 -translate-x-1/2 w-[120%] h-64 bg-primary/5 blur-[120px] rounded-[100%]"></div>
</header>

<section class="py-16 bg-white dark:bg-background-dark/30 min-h-[500px]" id="noticias-feed">
<div class="container mx-auto px-6">
    <div id="news-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <div class="col-span-full py-20 flex flex-col items-center justify-center text-slate-500 animate-pulse">
            <span class="material-icons animate-spin text-4xl mb-4 text-primary">autorenew</span>
            <p>Sincronizando últimas noticias...</p>
        </div>
    </div>
</div>
</section>
"""

# Find exact start and end line indices
start_idx = -1
end_idx = -1
for i, line in enumerate(lines):
    if '<header class="relative min-h-screen flex items-center justify-center pt-20 overflow-hidden mesh-bg">' in line:
        start_idx = i
    elif '<section class="py-24 px-6 relative bg-background-light dark:bg-background-dark" id="contact-form-section">' in line:
        end_idx = i
        break

if start_idx != -1 and end_idx != -1:
    del lines[start_idx:end_idx]
    lines.insert(start_idx, new_html)
    with open("noticias.html", "w") as f:
        f.writelines(lines)
    print("Replacement successful")
else:
    print(f"Could not find markers: start={start_idx}, end={end_idx}")
