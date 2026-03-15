import re

def process_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    # 1. Fix top header logo link
    target_logo = '''<div class="flex items-center gap-2">
    <img src="imagenes/Wembla_logo%20deep%20blue.png" alt="Wembla" class="h-8 w-auto dark:hidden block">
    <img src="imagenes/Wembla_wembla%20white.png" alt="Wembla" class="h-8 w-auto hidden dark:block">
</div>'''
    
    replacement_logo = '''<a href="index.html" class="flex items-center gap-2 cursor-pointer transition-transform hover:scale-105">
    <img src="imagenes/Wembla_logo%20deep%20blue.png" alt="Wembla" class="h-8 w-auto dark:hidden block">
    <img src="imagenes/Wembla_wembla%20white.png" alt="Wembla" class="h-8 w-auto hidden dark:block">
</a>'''
    
    content = content.replace(target_logo, replacement_logo)
    
    # 2. Fix footer logo link
    target_footer_logo = '''<div class="flex items-center gap-2 mb-6">
    <img src="imagenes/Wembla_logo%20deep%20blue.png" alt="Wembla" class="h-8 w-auto dark:hidden block" loading="lazy">
    <img src="imagenes/Wembla_wembla%20white.png" alt="Wembla" class="h-8 w-auto hidden dark:block" loading="lazy">
</div>'''

    replacement_footer_logo = '''<a href="index.html" class="flex items-center gap-2 mb-6 cursor-pointer transition-transform hover:scale-105 inline-block">
    <img src="imagenes/Wembla_logo%20deep%20blue.png" alt="Wembla" class="h-8 w-auto dark:hidden block" loading="lazy">
    <img src="imagenes/Wembla_wembla%20white.png" alt="Wembla" class="h-8 w-auto hidden dark:block" loading="lazy">
</a>'''
    
    content = content.replace(target_footer_logo, replacement_footer_logo)

    # 3. For noticias.html, replace the entire body content from <header class="relative min-h-screen... to the end of contact form
    if filepath.endswith('noticias.html'):
        pattern = r'<header class="relative min-h-screen.*?</section>\n<footer'
        
        replacement_body = '''<header class="relative pt-32 pb-16 lg:pt-40 lg:pb-24 overflow-hidden mesh-bg">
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
<footer'''
        
        content = re.sub(pattern, replacement_body, content, flags=re.DOTALL)
        
    with open(filepath, 'w') as f:
        f.write(content)

for file in ['index.html', 'como-funciona.html', 'noticias.html']:
    print(f"Processing {file}...")
    process_file(file)

print("Done")
